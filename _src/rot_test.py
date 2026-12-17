import pathlib
from playwright.sync_api import sync_playwright
u=pathlib.Path('/home/claude/nehorai-abayev-site/index.html').as_uri()
JS="""()=>{const b=document.querySelector('.btn').getBoundingClientRect(),h=document.querySelector('h1').getBoundingClientRect(),
 cs=[...document.querySelectorAll('.card')].map(c=>c.getBoundingClientRect()),me=document.querySelector('.me img').getBoundingClientRect(),on=document.querySelector('.card.on');
 return {btnBottom:Math.round(b.bottom),cardTop:Math.round(Math.min(...cs.map(r=>r.top))),cardsOut:cs.filter(r=>r.left<-2||r.right>innerWidth+2).length,
 meTop:Math.round(me.top),meW:Math.round(me.width),btnH:Math.round(b.height),h1:Math.round(h.bottom),on:on.dataset.i,playing:!on.querySelector('video').paused,hs:document.documentElement.scrollWidth>innerWidth,vs:document.documentElement.scrollHeight>innerHeight+1}}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
    for W,H in [(360,740),(390,844),(412,915),(1280,720),(1366,768),(1920,1080)]:
        pg=b.new_page(viewport={'width':W,'height':H});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto(u);pg.wait_for_timeout(2600);r1=pg.evaluate(JS);pg.screenshot(path=f'/home/claude/n/r_{W}.png')
        pg.wait_for_timeout(3000);r2=pg.evaluate(JS)
        print(W,H,r1,'| after 3s on',r2['on'],'playing',r2['playing'],'errs',errs);pg.close()
    b.close()
