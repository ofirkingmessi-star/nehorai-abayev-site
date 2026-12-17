# python3 -I build.py  → index.html (התמונות והגופנים מוטמעים, הסרטונים נשארים ב-v/)
import re, base64, pathlib
d = pathlib.Path(__file__).resolve().parent
F = d / 'fonts'
fonts = {'secular': F/'secular-one-hebrew-400-normal.woff2',
         'heebo400': F/'heebo-hebrew-400-normal.woff2',
         'heebo700': F/'heebo-hebrew-700-normal.woff2'}
s = (d/'src.html').read_text(encoding='utf-8')
b64 = lambda p: base64.b64encode(p.read_bytes()).decode()
s = re.sub(r'\{\{IMG:(\w+)\}\}', lambda m: 'data:image/webp;base64,' + b64(d/'img'/(m.group(1)+'.webp')), s)
s = re.sub(r'\{\{FONT:(\w+)\}\}', lambda m: 'data:font/woff2;base64,' + b64(fonts[m.group(1)]), s)
assert '{{' not in s
(d.parent/'index.html').write_text(s, encoding='utf-8')
print('index.html', round(len(s.encode())/1024), 'KB')
