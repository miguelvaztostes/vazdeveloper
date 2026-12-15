# Gera os SVGs da marca V2 a partir da fonte Arial Rounded MT Bold.
# Uso: pip install fonttools && python3 site/tools/gerar-marca.py arialroundedmtbold.ttf site/assets/brand
import sys, os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
font=TTFont(sys.argv[1]); out=sys.argv[2]; os.makedirs(out,exist_ok=True)
gs=font.getGlyphSet(); cmap=font.getBestCmap()
G,N,L='#30C77C','#18243D','#F4F4F4'
def text(s,x,y,size):
    sc=size/2048; parts=[]
    for ch in s:
        g=cmap[ord(ch)]; pen=SVGPathPen(gs)
        gs[g].draw(TransformPen(pen,(sc,0,0,-sc,x,y)))
        parts.append(pen.getCommands()); x+=gs[g].width*sc
    return ''.join(parts), x
def symbol(green,navy,ox=0,oy=0,two=True):
    r=lambda x,y,w,h,c:f'<rect x="{x+ox}" y="{y+oy}" width="{w}" height="{h}" fill="{c}"/>'
    s=[r(142,80,160,57,green),r(142,80,70,491,green),r(142,514,160,57,green),r(80,297,62,57,green),
       r(581,80,156,57,green),r(667,80,70,491,green),r(581,514,156,57,green),r(737,297,60,57,green),
       f'<polygon points="{296+ox},{236+oy} {584+ox},{236+oy} {487+ox},{573+oy} {391+ox},{573+oy}" fill="{navy}"/>',
       r(301,620,278,46,navy),r(301,702,278,46,navy),r(390,748,100,40,navy)]
    if two:
        d,_=text('2',815+ox,238+oy,190); s.append(f'<path d="{d}" fill="{green}"/>')
    return ''.join(s)
def svg(vb,body,title):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img" aria-label="{title}"><title>{title}</title>{body}</svg>\n'
T='V² Vaz Venture'
for name,navy in (('simbolo-v2.svg',N),('simbolo-v2-negativo.svg',L)):
    open(f'{out}/{name}','w').write(svg('60 20 920 790',symbol(G,navy),T))
def horiz(navy):
    b=symbol(G,navy,0,0)
    d1,_=text('</ Vaz',1060,390,300); d2,x2=text('Venture ',1060,720,300); d3,x3=text('>',x2,720,300)
    b+=f'<path d="{d1}" fill="{G}"/><path d="{d2}" fill="{navy}"/><path d="{d3}" fill="{G}"/>'
    return b,x3
for name,navy in (('logo-v2-horizontal.svg',N),('logo-v2-horizontal-negativo.svg',L)):
    b,w=horiz(navy); open(f'{out}/{name}','w').write(svg(f'60 20 {w+40:.0f} 790',b,T))
# favicon: symbol on navy rounded square
fav=f'<rect x="20" y="-30" width="1000" height="890" rx="160" fill="{N}"/>'+symbol(G,L)
open(f'{out}/favicon.svg','w').write(svg('20 -30 1000 890',fav,T))
