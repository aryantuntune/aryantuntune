<!-- Game-style profile README. Art lives in assets/; the snake and high-score board are redrawn daily by .github/workflows/arcade.yml -->

<p align="center">
  <img src="assets/hero.svg" alt="Aryan Tuntune. Player 1. Class: Systems Engineer. Press start." width="100%"/>
</p>

<p align="center">
  <img src="assets/dialogue.svg" alt="A wild developer appeared! I build systems that real businesses run on. Two of them are live in production right now." width="100%"/>
</p>

<p align="center">
  <a href="mailto:aryantuntune42@gmail.com"><img src="assets/btn-email.svg" alt="Say hi by email" width="31%"/></a>
  <a href="https://aryantuntune.tech"><img src="assets/btn-portfolio.svg" alt="Portfolio: aryantuntune.tech" width="31%"/></a>
  <a href="https://github.com/aryantuntune?tab=repositories"><img src="assets/btn-resume.svg" alt="All public repositories" width="31%"/></a>
</p>

<p align="center">
  <b>LEVEL SELECT</b>&nbsp;&nbsp;
  <a href="#user-content-story">Story</a> ·
  <a href="#user-content-character">Character</a> ·
  <a href="#user-content-main-quests">Main quests</a> ·
  <a href="#user-content-side-quests">Side quests</a> ·
  <a href="#user-content-inventory">Inventory</a> ·
  <a href="#user-content-achievements">Achievements</a> ·
  <a href="#user-content-manual">Manual</a> ·
  <a href="#user-content-arcade">Arcade</a>
</p>

<a name="story"></a>
<img src="assets/banner-story.svg" alt="Stage 1: Story mode" width="100%"/>

<p align="center">
  <img src="assets/worldmap.svg" alt="World map: RAIT, Cnergee internship, SSMSPL ferry platform, GasPro Plus SaaS, and Kalvi Education where I am now" width="100%"/>
</p>

| Level | World | What happened there |
|:---:|---|---|
| 1 | **RAIT, Navi Mumbai** | B.Tech in Computer Engineering with a Data Science specialisation. Where the ML side started: computer vision, model training, on-device inference. |
| 2 | **Cnergee Technologies** | Internship below the application layer: OpenWrt SD-WAN routers, 5G modems, mesh Wi-Fi and the Bash tooling around them. |
| 3 | **SSMSPL** | Designed, built and now run the full ticketing platform for a ferry and marine services company. |
| 4 | **GasPro Plus** | Built a multi-tenant SaaS that runs the books and operations of LPG gas agencies. |
| 5 | **Kalvi Education** | ▶ You are here. Currently building. |

<a name="character"></a>
<img src="assets/banner-character.svg" alt="Stage 2: Character select" width="100%"/>

<p align="center">
  <img src="assets/character.svg" alt="Character sheet for Aryan Tuntune, Systems Engineer, with eight skill levels" width="100%"/>
</p>

I build software end to end: the data model, the backend, the web, mobile and desktop apps, the servers they run on,
and the unglamorous work that keeps them up after launch (backups, monitors, rollbacks, on-call fixes).
I'm happiest where a real business depends on the system working tomorrow morning.

<a name="main-quests"></a>
<img src="assets/banner-main.svg" alt="Stage 3: Main quests, cleared and running in production" width="100%"/>

> 🔒 Both bosses are client systems, so their code lives in private repositories. I'm happy to walk through the architecture on a call.

<p align="center">
  <img src="assets/quest-ssmspl.svg" alt="Boss 1: SSMSPL Ferry Ticketing, live" width="100%"/>
</p>

**The mission:** replace paper and legacy software at a ferry and marine services company with one platform that cashiers, passengers, ticket checkers and managers all use every day.

- **🎫 Counter ticketing:** fast multi-ticket billing for cashiers, QR tickets and thermal receipt printing straight from the browser
- **🌐 Passenger portal:** online booking with email OTP sign-in and a hosted payment gateway, verified server-side before a ticket is issued
- **📱 Two mobile apps:** one for passengers to book, one for staff to scan and check tickets at the jetty (React Native and Expo)
- **📊 Reporting engine:** 9 report types (date-wise, branch-wise, payment-mode, item-wise, vehicle traffic and more), exported to PDF and Excel and emailed every day
- **🛡️ Admin portal:** a separate deployment for management with role-based access, rate controls, audit logs and data sync checks
- **🔁 Operations:** two production servers, Dockerised services behind Nginx, CI/CD with one-click deploy and rollback, nightly backups, database replication with monitors that auto-heal, certificate expiry alerts, and a live dashboard over WebSockets

<details>
<summary><b>🗺️ Boss map (architecture)</b></summary>

```mermaid
flowchart LR
    C[Cashier web app<br/>Next.js] --> API
    P[Passenger portal<br/>Next.js] --> API
    M1[Passenger app<br/>React Native] --> API
    M2[Checker app<br/>React Native] --> API
    API[FastAPI async API<br/>JWT + role-based access] --> DB[(PostgreSQL)]
    API --> R[(Redis)]
    API --> PG[Payment gateway]
    API --> RPT[Report engine<br/>PDF / Excel / email]
    DB -. replication .-> ADB[(Admin replica)]
    ADB --> ADM[Admin portal<br/>separate server]
```

</details>

**Loot:** `Python` `FastAPI` `async SQLAlchemy` `Alembic` `PostgreSQL` `Redis` `Next.js` `TypeScript` `React Native` `Expo` `Docker` `Nginx` `GitHub Actions`

<p align="center">
  <img src="assets/quest-gaspro.svg" alt="Boss 2: GasPro Plus, a live multi-tenant SaaS for LPG gas agencies" width="100%"/>
</p>

**The mission:** give LPG gas agencies one system for their money and their cylinders, built so many agencies can share one platform without ever seeing each other's data.

- **🏢 Real multi-tenancy:** every agency gets its own PostgreSQL schema, with a distributor → agency → branch → staff access hierarchy checked on every request
- **📒 Accounting core:** double-entry journals, ledgers, vouchers, financial-year locks, bank reconciliation, outstanding balances and GST reporting
- **🚚 Operations:** consumer records, cylinder deliveries, truck loads, purchases and returns, counter sales, daily delivery settlements and closing stock per branch and godown
- **🧾 Paperwork:** printable templates, PDF exports, service tickets and notifications
- **🤖 Automation:** a bot that keeps consumer records in step with the oil company's dealer portal
- **✅ Safety nets:** idempotency keys on money-moving endpoints, optimistic locking, audit trails, pytest, Vitest and Playwright suites, and a CI gate that runs migrations, tests, type checks and a production build

<details>
<summary><b>🗺️ Boss map (architecture)</b></summary>

```mermaid
flowchart LR
    U[Agency staff<br/>Next.js app] --> API[FastAPI API]
    API --> AUTH{Tenant router<br/>verifies access,<br/>picks the schema}
    AUTH --> CTRL[(control schema<br/>users, distributors, agencies)]
    AUTH --> T1[(tenant_agency_a<br/>books + operations)]
    AUTH --> T2[(tenant_agency_b<br/>books + operations)]
    API --> JOBS[Background jobs<br/>reports, PDFs, bot]
```

</details>

**Loot:** `Python` `FastAPI` `SQLAlchemy` `Alembic` `PostgreSQL` `Next.js` `TypeScript` `React Query` `pytest` `Vitest` `Playwright` `Docker` `GitHub Actions`

<a name="side-quests"></a>
<img src="assets/banner-side.svg" alt="Stage 4: Side quests, open source and experiments" width="100%"/>

| Quest | Difficulty | What it is | Highlights | Gear |
|---|:---:|---|---|---|
| 🏢 **[PixelOffice](https://github.com/aryantuntune/pixeloffice)** | ★★★★☆ | A multiplayer virtual office for remote teams, in pixel art. See who's free, in a meeting or on a break, with zero tracking or productivity scoring. | 3 floors with elevators, live presence, Google Calendar meetings, lounge mini-games (pool, ping-pong, Connect Four), wandering NPCs, HR sign-in, CI | TypeScript · Node.js · real-time multiplayer |
| 🛡️ **[TITAN Gateway](https://github.com/SharvikS/LLM-Firewall)** | ★★★★★ | A zero-trust security gateway that sits between apps and every LLM provider. Co-built. | OpenAI-compatible proxy, PII and secret masking, prompt-injection blocking, policy and cost controls, audit stream | Go · Python · Kafka · Next.js |
| 📈 **[CogniTrade](https://github.com/aryantuntune/crypto)** | ★★★★☆ | A local-first desktop app that reads crypto charts with Claude vision. It advises, it never trades. | RAG over your own PDFs with local embeddings, structured buy/sell/hold cards with probabilities, runs on 8 GB RAM | Tauri 2 · Rust · SvelteKit · Claude |
| ✉️ **[Cold Outreach](https://github.com/aryantuntune/cold-outreach)** | ★★★☆☆ | Human-in-the-loop job outreach on a local LLM. Not a spam cannon. | Every send needs a human yes, 15 to 20 sends a day max, one follow-up, email verification first | Python · Ollama · Gmail API · Streamlit |
| 🌿 **[LeafLens](https://github.com/aryantuntune/LeafLens)** | ★★★☆☆ | An AI plant doctor in your pocket. | Leaf disease detection from a photo, care advice and a chatbot in English, Hindi and Marathi | Flutter · TFLite · ResNet-50 · EfficientNet |
| 🧠 **[Project Alive](https://github.com/aryantuntune/alive)** | ★★★★★ | An experiment: an AI built around a continuous "always thinking" loop instead of request and response. | Research project, still in the lab | Python |

<a name="inventory"></a>
<img src="assets/banner-inventory.svg" alt="Stage 5: Inventory, tools I actually use" width="100%"/>

<p align="center">
  <img src="assets/inventory.svg" alt="Inventory of tools: Python, FastAPI, SQLAlchemy, PostgreSQL, Redis, Node.js, TypeScript, pytest, Next.js, React, Expo, Flutter, Tauri, Rust, Svelte, Vitest, Docker, Kubernetes, Nginx, GitHub Actions, Grafana, Linux, Bash, OpenWrt, Claude, Ollama, Hugging Face, TensorFlow Lite, OpenCV, Go, Kafka, Git" width="100%"/>
</p>

<details>
<summary><b>📜 Item descriptions</b></summary>

| Slot | Items | Where I've used them |
|---|---|---|
| **Backend & data** | Python, FastAPI, SQLAlchemy (async), Alembic, PostgreSQL, Redis, Node.js, TypeScript | Both production systems, PixelOffice's real-time server |
| **Apps & clients** | Next.js, React, React Native + Expo, Flutter, Tauri + Rust, SvelteKit | Web portals, two mobile apps, LeafLens, CogniTrade's desktop app |
| **Infra & ops** | Docker, Nginx, GitHub Actions, Linux, Bash, Kubernetes, Grafana | Two-server deploys, CI/CD with rollback, monitoring, backups |
| **Embedded** | OpenWrt, PPPoE / DHCP / dnsmasq, 5G modem AT commands, MediaTek mesh Wi-Fi | SD-WAN router work at Cnergee |
| **AI** | Claude (vision + tools), Ollama, RAG with local embeddings, TensorFlow Lite, OpenCV, Hugging Face | CogniTrade, Cold Outreach, LeafLens, TITAN Gateway |
| **Testing** | pytest, Vitest, Playwright | GasPro Plus test suites and its CI gate |

</details>

<a name="achievements"></a>
<img src="assets/banner-achievements.svg" alt="Stage 6: Achievements" width="100%"/>

<p align="center">
  <img src="assets/achievements.svg" alt="Twelve achievements unlocked: Port Captain, Tenant Tamer, Ledger Lord, Pocket Deploy, Router Whisperer, Zero Trust, Local Hero, AI-Native, Report Forge, Backup Keeper, Test Pilot, Polyglot" width="100%"/>
</p>

<a name="manual"></a>
<img src="assets/banner-manual.svg" alt="Stage 7: Game manual, how I work" width="100%"/>

<p align="center">
  <img src="assets/controller.svg" alt="Controls: design the data model first, ship small, pick proven tools, build with AI agents, test, review every diff, operate with backups and monitors" width="100%"/>
</p>

- **AI-native, not AI-dependent.** I build with coding agents every day. My own time goes to the parts that decide whether a system survives: the data model, the edge cases, the review and production.
- **Data model first.** Money is stored as decimals, every tenant is isolated, every edit has an audit trail.
- **Boring tech, sharp execution.** PostgreSQL, FastAPI and Docker, set up properly, beat a trendy stack set up badly.
- **Production is part of the job.** If I built it, I back it up, monitor it and know how to roll it back.

<a name="arcade"></a>
<img src="assets/banner-arcade.svg" alt="Bonus stage: Contribution arcade, updated every day" width="100%"/>

<p align="center">
  <img src="https://raw.githubusercontent.com/aryantuntune/aryantuntune/output/scoreboard.svg" alt="High scores: contributions, streaks, public repos, stars and most used languages, redrawn every day" width="100%"/>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/aryantuntune/aryantuntune/output/snake-dark.svg"/>
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/aryantuntune/aryantuntune/output/snake.svg"/>
    <img alt="A snake eating my contribution graph" src="https://raw.githubusercontent.com/aryantuntune/aryantuntune/output/snake.svg" width="100%"/>
  </picture>
</p>

<p align="center">
  <a href="mailto:aryantuntune42@gmail.com"><img src="assets/continue.svg" alt="Continue? Insert coin: click to send an email. Thanks for playing." width="100%"/></a>
</p>

<p align="center"><sub>Open to interesting full-time and freelance work · All art on this page is hand-built SVG, redrawn by GitHub Actions where it shows live data</sub></p>
