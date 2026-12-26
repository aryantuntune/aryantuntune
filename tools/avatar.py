# Procedural pixel-art avatar -> returns list of (x,y,color) cells and metadata
W,H=36,46
P={
 'K':'#140c24','H':'#2a170d','h':'#4b2c19','S':'#f0bf94','s':'#cf9168','W':'#ffffff','E':'#1b1030',
 'R':'#ff5c8a','r':'#c23a63','J':'#4a3fd8','j':'#3328a6','l':'#6f66ff','Y':'#ffd166',
 'A':'#3b4160','a':'#272c45','X':'#7cffcb','P':'#262640','p':'#1a1a2e','B':'#f2f2f7','b':'#b9bccc','M':'#b5543a','N':'#e89a7a'
}
g=[['.']*W for _ in range(H)]
def put(x,y,c):
    if 0<=x<W and 0<=y<H: g[y][x]=c
def rect(x0,y0,x1,y1,c):
    for y in range(y0,y1+1):
        for x in range(x0,x1+1): put(x,y,c)
def ell(cx,cy,rx,ry,c,cond=lambda x,y:True):
    for y in range(H):
        for x in range(W):
            if ((x-cx)/rx)**2+((y-cy)/ry)**2<=1 and cond(x,y): put(x,y,c)
# legs + shoes
rect(13,37,16,41,'P'); rect(19,37,22,41,'P'); rect(16,37,16,41,'p'); rect(22,37,22,41,'p')
rect(12,42,16,43,'B'); rect(19,42,23,43,'B'); rect(12,43,16,43,'b'); rect(19,43,23,43,'b')
# hoodie body (trapezoid)
for y in range(23,38):
    w=7+min((y-23)//3,3)
    rect(17-w,y,18+w,y,'J')
for y in range(23,38): put(17-(7+min((y-23)//3,3)),y,'l')
for y in range(23,38):
    w=7+min((y-23)//3,3); rect(18+w-2,y,18+w,y,'j')
rect(9,36,26,37,'j')  # hem
# hood collar
rect(13,22,22,23,'j'); rect(14,23,21,24,'J')
# strings
rect(15,25,15,29,'Y'); rect(20,25,20,29,'Y'); put(15,30,'Y'); put(20,30,'Y')
# zipper line
rect(17,31,18,36,'j')
# neck
rect(16,21,19,22,'s')
# head
ell(17.5,13,9.2,9.6,'S')
# face shading right side
# hair: top cap + fringe
ell(17.5,11,10.0,8.6,'H',lambda x,y: y<=8)
fringe={9:range(8,28),10:[8,9,10,11,12,13,15,16,17,19,20,21,22,24,25,26,27],11:[8,9,12,16,20,21,25,26,27],12:[8,26,27]}
for y,xs in fringe.items():
    for x in xs:
        if g[y][x]!='.' or y<=10: put(x,y,'H')
for x,y in [(12,2),(13,2),(16,1),(17,1),(18,2),(22,2),(23,3),(10,4)]: put(x,y,'H')
for x,y in [(13,4),(14,4),(15,3),(16,3),(17,3),(14,5),(19,4),(20,4),(11,7),(12,6),(21,5),(22,6),(15,9),(19,9),(23,9)]: put(x,y,'h')
# face side shading: last two skin pixels on each face row
for y in range(10,22):
    xs=[x for x in range(W) if g[y][x]=='S']
    for x in xs[-2:]: put(x,y,'s')
# headphones band
for x in range(8,28):
    import math
for t in range(0,181,3):
    import math
    a=math.radians(t); x=round(17.5+10.2*math.cos(a)); y=round(11.5-9.6*math.sin(a))
    if y<=11: put(x,y,'R')
# ear cups
rect(6,11,8,17,'R'); rect(27,11,29,17,'R'); rect(6,11,6,17,'r'); rect(29,11,29,17,'r')
# eyes
rect(12,13,13,15,'E'); rect(21,13,22,15,'E'); put(12,13,'W'); put(21,13,'W')
# brows
rect(11,11,13,11,'H'); rect(21,11,23,11,'H')
# blush + mouth
put(11,17,'N'); put(24,17,'N'); rect(16,18,19,18,'M'); put(15,17,'M'); put(20,17,'M')
# arms/hands holding laptop
rect(8,28,10,33,'J'); rect(25,28,27,33,'j')
# laptop (back facing viewer, lid open toward character)
rect(10,28,25,35,'A'); rect(10,35,25,35,'a'); rect(25,28,25,35,'a')
[put(x,y,'X') for x,y in [(14,30),(13,31),(12,32),(13,33),(14,34),(18,30),(18,31),(17,32),(17,33),(16,34),(21,30),(22,31),(23,32),(22,33),(21,34)]]
rect(8,33,10,34,'S'); rect(25,33,27,34,'s')
# auto outline
out=[row[:] for row in g]
for y in range(H):
    for x in range(W):
        if g[y][x]=='.':
            for dx,dy in((1,0),(-1,0),(0,1),(0,-1)):
                xx,yy=x+dx,y+dy
                if 0<=xx<W and 0<=yy<H and g[yy][xx] not in '.':
                    out[y][x]='K';break
g=out
def cells(): return [(x,y,P[c]) for y,row in enumerate(g) for x,c in enumerate(row) if c!='.']
if __name__=='__main__':
    print("\n".join("".join(r) for r in g))
