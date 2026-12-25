"""Kit visual do João e Maria: cubos, confete, textos e render.
Uso: from kit import *; render("saida.jpg", 1080, 1350, svg)"""
import os,base64,random,math,sys
from playwright.sync_api import sync_playwright
def f(p): return base64.b64encode(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'fonts',os.path.basename(p)),'rb').read()).decode()
FONT=''.join(f"@font-face{{font-family:'{n}';font-weight:{w};src:url(data:font/woff2;base64,{f(p%s)}) format('woff2');unicode-range:{r}}}"
 for n,w,p in [('Baloo',800,'baloo-2/files/baloo-2-%s-800-normal.woff2'),('Nunito',700,'nunito/files/nunito-%s-700-normal.woff2'),('Nunito',900,'nunito/files/nunito-%s-900-normal.woff2')]
 for s,r in [('latin','U+0000-00FF,U+2000-206F')])
C=dict(blue=('#2E6BFF','#1C47B8','#7BA2FF'),yellow=('#FFC629','#D99A00','#FFE08A'),green=('#17A86B','#0D7348','#6AD6A6'),purple=('#8457F0','#5A34B8','#B79CFF'),orange=('#FF8B1F','#C96300','#FFBC7D'))
INK='#1B2350';BG='#FFF6DF'
def cube(x,y,s,c,inner,rot=0):
    m,d,l=C[c];r=s*.16;D=s*.2
    o=f'<g transform="translate({x} {y}) rotate({rot} {s/2} {s/2})">'
    n=int(D)
    for i in range(n,0,-1): o+=f'<rect x="{i}" y="{-i*.8}" width="{s}" height="{s}" rx="{r}" fill="{d}"/>'
    o+=f'<path d="M{r*.6} 2 L{D+r*.6} {-D*.8+2} Q{D+r*.6} {-D*.8} {D+r} {-D*.8} L{D+s-r} {-D*.8} L{s-r*.5} 3 Z" fill="{l}"/>'
    o+=f'<rect width="{s}" height="{s}" rx="{r}" fill="{m}"/><rect x="{s*.08}" y="{s*.08}" width="{s*.84}" height="{s*.84}" rx="{r*.7}" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="{s*.025}"/>'
    return o+f'<g transform="scale({s/100})">{inner}</g></g>'
def L(t): return f'<text x="50" y="76" text-anchor="middle" font-family="Baloo" font-weight="800" font-size="78" fill="#fff">{t}</text>'
W='fill="#fff"'
STAR='<path '+W+' stroke="#fff" stroke-width="5" stroke-linejoin="round" d="M50 20 L59 40 L81 42 L64 57 L69 79 L50 67 L31 79 L36 57 L19 42 L41 40Z"/>'
GIFT=f'<g {W}><rect x="21" y="38" width="58" height="13" rx="3"/><path d="M25 55H46V80H29Q25 80 25 76ZM54 55H75V76Q75 80 71 80H54Z"/></g><path d="M50 36C40 16 25 22 32 32Q36 36 50 36C60 16 75 22 68 32Q64 36 50 36" fill="none" stroke="#fff" stroke-width="5.5" stroke-linejoin="round"/>'
BULB=f'<path {W} d="M50 18A23 23 0 0 0 37 60Q40 63 40 67H60Q60 63 63 60A23 23 0 0 0 50 18Z"/><rect {W} x="41" y="71" width="18" height="5" rx="2.5"/><rect {W} x="44" y="79" width="12" height="5" rx="2.5"/>'
LINK='<g fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round" transform="rotate(-45 50 50)"><path d="M45 39H31A11 11 0 0 0 31 61H45M55 39H69A11 11 0 0 1 69 61H55M39 50H61"/></g>'
def conf(w,h,n,seed,ok):
    R=random.Random(seed);o='';k=list(C);pts=[];t=0
    while len(pts)<n and t<9000:
        t+=1;x=R.uniform(25,w-25);y=R.uniform(25,h-25)
        if ok(x,y) and all(math.hypot(x-a,y-b)>85 for a,b in pts):
            pts.append((x,y));c=C[R.choice(k)][0];q=R.uniform(16,25);a=R.uniform(0,180)
            o+=[f'<circle cx="{x}" cy="{y}" r="{q*.5}" fill="{c}"/>',f'<rect x="{x-q}" y="{y-q*.3}" width="{q*2}" height="{q*.65}" rx="{q*.3}" fill="{c}" transform="rotate({a} {x} {y})"/>',f'<rect x="{x-q*.5}" y="{y-q*.5}" width="{q}" height="{q}" rx="4" fill="{c}" transform="rotate({a} {x} {y})"/>'][R.randrange(3)]
    return o
def T(x,y,t,s,fam='Baloo',w=800,c=INK,a='start'): return f'<text x="{x}" y="{y}" font-family="{fam}" font-weight="{w}" font-size="{s}" fill="{c}" text-anchor="{a}">{t}</text>'
def sh(cx,cy,rx): return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{rx*.07}" fill="{INK}" opacity=".12"/>'
def bg(c,w,h): return f'<rect width="{w}" height="{h}" fill="{c}"/>'
def brand(y): return cube(80,y-52,54,'blue',L('J'))+cube(150,y-52,54,'purple',L('M'))+T(232,y-8,'João e Maria Diversões',38,'Nunito',900)
def dump(x,y,k): return f'<g transform="translate({x} {y}) scale({k})"><ellipse cx="0" cy="92" rx="150" ry="14" fill="{INK}" opacity=".12"/><path d="M-150 40C-150 -40 -70 -65 -28 -92Q0 -122 28 -92C70 -65 150 -40 150 40C150 85 90 95 0 95S-150 85 -150 40Z" fill="#FFE9C4"/><path d="M-150 40C-150 85 -90 95 0 95S150 85 150 40C130 72 70 76 0 76S-130 72 -150 40Z" fill="#F3CF95"/><path d="M-22 -80Q-30 -50 -62 -32M0 -86V-46M22 -80Q30 -50 62 -32" fill="none" stroke="#E8BE7E" stroke-width="7" stroke-linecap="round"/><circle cx="-42" cy="18" r="9" fill="{INK}"/><circle cx="42" cy="18" r="9" fill="{INK}"/><path d="M-15 24Q0 42 15 24" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round"/><ellipse cx="-70" cy="36" rx="15" ry="9" fill="#FFB37A"/><ellipse cx="70" cy="36" rx="15" ry="9" fill="#FFB37A"/></g>'

def render(path,w,h,svg):
    with sync_playwright() as p:
        b=p.chromium.launch();g=b.new_page(viewport=dict(width=w,height=h))
        g.set_content(f'<style>{FONT}body{{margin:0}}svg{{display:block}}</style><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{svg}</svg>')
        g.evaluate('document.fonts.ready');g.wait_for_timeout(200)
        g.screenshot(path=path,**({'type':'jpeg','quality':92} if path.endswith('.jpg') else {}));b.close()
