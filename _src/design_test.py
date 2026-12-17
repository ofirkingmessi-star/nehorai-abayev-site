import sys, pathlib
from playwright.sync_api import sync_playwright
JS = r"""() => {
 const H = innerHeight, px = e => parseFloat(getComputedStyle(e).fontSize), out = {};
 const h1 = document.querySelector('h1'); out.h1 = h1 ? px(h1) : 0;
 const h2s=[...document.querySelectorAll('h2')]; out.h2 = h2s.length? Math.min(...h2s.map(px)) : 99;
 out.body = px(document.body);
 const first = [...document.querySelectorAll('h1,p,a.btn,button,img,video,figure,blockquote')]
   .filter(e => { const r = e.getBoundingClientRect(); return r.top < H && r.bottom > 0 && r.top > 60 && r.height > 0 && !e.closest('.fl') && !e.closest('.lb'); });
 out.first = new Set(first.map(e => Math.round(e.getBoundingClientRect().top / 8))).size;
 const secs=[...document.querySelectorAll('section')].filter(s => s.getBoundingClientRect().top + scrollY > 300);
 out.secpad = secs.length? Math.min(...secs.map(s=>parseFloat(getComputedStyle(s).paddingTop) || 999)) : 999;
 out.small = 0; out.overflow = document.documentElement.scrollWidth > innerWidth;
 return out;
}"""
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 390, 'height': 844})
    pg.goto(pathlib.Path(sys.argv[1]).resolve().as_uri()); pg.wait_for_timeout(3000)
    r = pg.evaluate(JS); b.close()
rules = [('כותרת ראשית ≥ 40px', r['h1'] >= 40, r['h1']),('יחס כותרת לטקסט ≥ 2.3', r['h1']/r['body'] >= 2.3, round(r['h1']/r['body'],2)),
 ('עד 5 שורות במסך הראשון', r['first'] <= 5, r['first']),('בלי גלילה לצדדים', not r['overflow'], r['overflow'])]
bad=0
for n,ok,v in rules: bad+=not ok; print(('   ' if ok else '⚠️ ')+f'{n}: {v}')
print('נכשלו:',bad)
