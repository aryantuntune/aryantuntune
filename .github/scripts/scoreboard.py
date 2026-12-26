"""Draws the arcade scoreboard SVG from public GitHub data.

Runs inside GitHub Actions with the built-in GITHUB_TOKEN. Uses only the
standard library. If the API can't be reached, it still writes a valid SVG
that says the data is loading, so the README never shows a broken image.

Usage: python3 scoreboard.py <github-login> <output.svg> [mock.json]
"""
import datetime as dt
import json
import os
import sys
import urllib.request

QUERY = """
query($login: String!) {
  user(login: $login) {
    followers { totalCount }
    repositories(ownerAffiliations: OWNER, privacy: PUBLIC, isFork: false, first: 100,
                 orderBy: {field: STARGAZERS, direction: DESC}) {
      totalCount
      nodes {
        stargazerCount
        forkCount
        languages(first: 8, orderBy: {field: SIZE, direction: DESC}) {
          edges { size node { name color } }
        }
      }
    }
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      restrictedContributionsCount
      contributionCalendar {
        totalContributions
        weeks { contributionDays { contributionCount date } }
      }
    }
  }
}
"""

# Markup, styling and config languages are left out so the chart shows code.
SKIP_LANGS = {"HTML", "CSS", "SCSS", "Sass", "Less", "Blade", "Handlebars", "EJS", "Jupyter Notebook",
              "Dockerfile", "Makefile", "Procfile", "Batchfile", "PowerShell", "Smarty", "Twig"}

FONT = "font-family:'Courier New',Courier,'Liberation Mono',monospace;font-weight:700;"


def esc(t):
    return str(t).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def fetch(login):
    token = os.environ.get("GITHUB_TOKEN", "")
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": login}}).encode(),
        headers={"Authorization": f"bearer {token}", "Content-Type": "application/json",
                 "User-Agent": "profile-scoreboard"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.load(r)
    if data.get("errors") or not data.get("data", {}).get("user"):
        raise RuntimeError(f"GraphQL error: {data.get('errors')}")
    return data["data"]["user"]


def summarize(u):
    repos = u["repositories"]["nodes"]
    stars = sum(r["stargazerCount"] for r in repos)
    langs = {}
    for r in repos:
        for e in r["languages"]["edges"]:
            n = e["node"]["name"]
            if n in SKIP_LANGS:
                continue
            langs.setdefault(n, [0, e["node"]["color"] or "#8f97c9"])
            langs[n][0] += e["size"]
    total = sum(v[0] for v in langs.values()) or 1
    top = sorted(langs.items(), key=lambda kv: -kv[1][0])[:6]
    cc = u["contributionsCollection"]
    days = [d for w in cc["contributionCalendar"]["weeks"] for d in w["contributionDays"]]
    days.sort(key=lambda d: d["date"])
    longest = cur = 0
    for d in days:
        cur = cur + 1 if d["contributionCount"] > 0 else 0
        longest = max(longest, cur)
    # current streak: walk back from today; today with 0 doesn't break it yet
    streak = 0
    for i, d in enumerate(reversed(days)):
        if d["contributionCount"] > 0:
            streak += 1
        elif i == 0:
            continue
        else:
            break
    best_day = max(days, key=lambda d: d["contributionCount"]) if days else {"contributionCount": 0, "date": "-"}
    return {
        "contrib": cc["contributionCalendar"]["totalContributions"],
        "commits": cc["totalCommitContributions"] + cc["restrictedContributionsCount"],
        "prs": cc["totalPullRequestContributions"],
        "repos": u["repositories"]["totalCount"],
        "stars": stars,
        "followers": u["followers"]["totalCount"],
        "streak": streak,
        "longest": longest,
        "best": best_day["contributionCount"],
        "langs": [(n, v[0] / total, v[1]) for n, (v) in top],
        "recent": [d["contributionCount"] for d in days[-56:]],
    }


def text(x, y, t, size, fill, anchor="start"):
    return f'<text x="{x}" y="{y}" class="m" font-size="{size}" fill="{fill}" text-anchor="{anchor}">{esc(t)}</text>'


def render(s, updated):
    W, H = 1000, 420
    out = [f'<rect width="{W}" height="{H}" rx="10" fill="#0e0b24"/>',
           f'<rect x="5" y="5" width="{W-10}" height="{H-10}" rx="8" fill="none" stroke="#ff9f5c" stroke-width="4"/>',
           text(44, 52, "HIGH SCORES", 20, "#ffd166"),
           text(956, 52, f"UPDATED {updated}", 12, "#8f97c9", "end")]
    if s is None:
        out.append(text(500, 220, "INSERT COIN · SCORES LOADING", 24, "#7cffcb", "middle"))
    else:
        rows = [("CONTRIBUTIONS (LAST YEAR)", s["contrib"], "#7cffcb"), ("COMMITS", s["commits"], "#5fd3ff"),
                ("CURRENT STREAK (DAYS)", s["streak"], "#ff5c8a"), ("LONGEST STREAK (DAYS)", s["longest"], "#ffd166"),
                ("BEST SINGLE DAY", s["best"], "#c38bff"), ("PUBLIC REPOS", s["repos"], "#ff9f5c"),
                ("PULL REQUESTS (LAST YEAR)", s["prs"], "#7cffcb")]
        for i, (k, v, c) in enumerate(rows):
            y = 96 + i * 40
            out.append(text(44, y, f"{i+1}.", 16, "#8f97c9"))
            out.append(text(80, y, k, 16, "#e6e9ff"))
            out.append(text(470, y, f"{v:06d}", 20, c, "end"))
            out.append(f'<rect x="80" y="{y+10}" width="390" height="2" fill="#2c2466"/>')
        out.append('<line x1="510" y1="74" x2="510" y2="384" stroke="#2c2466" stroke-width="2"/>')
        out.append(text(540, 96, "TOP LANGUAGES (PUBLIC CODE)", 14, "#ffd166"))
        for i, (n, frac, color) in enumerate(s["langs"]):
            y = 124 + i * 30
            w = max(4, int(300 * frac))
            out.append(text(540, y + 12, n.upper()[:14], 13, "#e6e9ff"))
            out.append(f'<rect x="680" y="{y}" width="{w}" height="14" fill="{color}">'
                       f'<animate attributeName="width" from="0" to="{w}" dur="1.2s" begin="{0.2+i*0.15:.2f}s" fill="freeze"/></rect>')
            out.append(text(956, y + 12, f"{frac*100:.0f}%", 12, "#8f97c9", "end"))
        out.append(text(540, 320, "LAST 8 WEEKS", 14, "#ffd166"))
        rec = s["recent"]
        mx = max(rec + [1])
        for i, v in enumerate(rec):
            col, row = i // 7, i % 7
            lvl = 0 if v == 0 else 1 + min(3, int(3 * v / mx))
            color = ["#1d1840", "#2f6b4f", "#3fa36b", "#5fd38a", "#7cffcb"][lvl]
            out.append(f'<rect x="{540+col*16}" y="{332+row*7}" width="14" height="6" fill="{color}"/>')
    body = "".join(out)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
            f'aria-label="GitHub high scores"><title>GitHub high scores</title><defs><style>.m{{{FONT}}}</style></defs>{body}</svg>\n')


def main():
    login, out = sys.argv[1], sys.argv[2]
    updated = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")
    try:
        if len(sys.argv) > 3:
            with open(sys.argv[3]) as f:
                user = json.load(f)
        else:
            user = fetch(login)
        s = summarize(user)
    except Exception as e:  # keep the README image valid even if the API fails
        print(f"scoreboard: falling back, {e}", file=sys.stderr)
        s = None
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    with open(out, "w") as f:
        f.write(render(s, updated))
    print("scoreboard written to", out)


if __name__ == "__main__":
    main()
