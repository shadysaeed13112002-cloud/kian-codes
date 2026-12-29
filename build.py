"""Builds index.html (the student's copy page) from src/<page>/*.  Run after every edit: python3 build.py"""
import hashlib, html, json, os, time
os.chdir(os.path.dirname(os.path.abspath(__file__)))
PAGES = [('index','Home · الرئيسية')]
F = [('Page Title','title.txt',1),('Page Slug','slug.txt',1),('Meta Description','description.txt',3),
     ('Header code','header.html',10),('Body code','body.html',10),('Footer code','footer.html',10)]
old = json.load(open('version.json')) if os.path.exists('version.json') else {'fields': {}}
new, out, nav = {}, '', ''
for pid, pname in PAGES:
    nav += f'<a href="#p-{pid}">{pname}<i></i></a>'
    out += f'<section id="p-{pid}"><h2>{pname}</h2>'
    for title, fn, rows in F:
        key = f'{pid}/{fn}'
        v = open('src/'+key, newline='', encoding='utf-8').read()
        h = hashlib.sha256(v.encode()).hexdigest()[:12]
        p = old['fields'].get(key)
        at = 0 if p is None else p['at'] if p['h'] == h else int(time.time())   # 0 = never edited
        new[key] = {'h': h, 'at': at}
        size = f'{round(len(v.encode())/1024)} KB' if fn.endswith('.html') else f'{len(v)} chars'
        out += (f'<div class="f" data-k="{key}" data-h="{h}" data-at="{at}"><div class="h"><b>{title}</b><span>{size}</span><em></em>'
                f'<button type="button">Copy</button></div><textarea readonly rows="{rows}" dir="auto">{html.escape(v)}</textarea></div>')
    out += '</section>'
page = open('template.html', encoding='utf-8').read().replace('{{NAV}}', nav).replace('{{FIELDS}}', out)
ver = hashlib.sha256(page.encode()).hexdigest()[:12]
open('index.html', 'w', encoding='utf-8').write(page.replace('{{VERSION}}', ver))
json.dump({'version': ver, 'fields': new}, open('version.json', 'w'), indent=1)
print(ver, [k for k in new if new[k] != old['fields'].get(k)])
