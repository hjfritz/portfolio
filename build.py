"""Builds docs/ from content/. Usage: python build.py
To edit a page, change content/<page>.html. To add one, add it to PROJECTS,
write content/<slug>.html and put a square cover at docs/assets/cover-<slug>.webp.
Set the CONTACT_EMAIL environment variable to include an Email link on the Contact page."""
import os,shutil
from html import escape
os.chdir(os.path.dirname(os.path.abspath(__file__)))
URL='https://hansfritz.com'
PROJECTS=[ # slug, title, year, description
 ('ready-hero-fit','Ready Hero Fit','2024','A VR fitness adventure.'),
 ('flappin','Flappin','2025','A VR take on Flappy Bird for Meta Quest.'),
 ('gorilla-vs-100','Gorilla vs 100','2025','A single-player VR prototype where you play as a massive gorilla.'),
 ('sword-reverie','Sword Reverie','2025','VR development and prototyping at Isekai Entertainment.'),
 ('cloudreach','Cloudreach','2024','A complete VR game created within four days.'),
 ('fantasy-fit','Fantasy Fit','2022','A VR fitness RPG inspired by Ring Fit.'),
 ('market-mania','Market Mania','2022','A language learning game in VR.')]
LINKS=[('LinkedIn','https://www.linkedin.com/in/hans-fritz-087203108/'),
 ('YouTube','https://www.youtube.com/@hansthefritz'),('GitHub','https://github.com/hjfritz')]
if os.environ.get('CONTACT_EMAIL'): LINKS.append(('Email','mailto:'+os.environ['CONTACT_EMAIL']))
SOCIAL='<ul class="social">\n'+''.join(f'<li><a href="{escape(u)}">{n}</a></li>\n' for n,u in LINKS)+'</ul>'
def page(slug,title,desc,body,image,root='',index=True):
    cur=lambda s:' aria-current="page"' if s==slug else ''
    nav=''.join(f'<a href="{root}{s}"{cur(s)}>{escape(t)}</a>\n' for s,t,_,_ in PROJECTS)
    path='' if slug=='index' else slug
    home=root or './'
    robots=f'<link rel="canonical" href="{URL}/{path}">' if index else '<meta name="robots" content="noindex">'
    html=f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
{robots}
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:image" content="{URL}/assets/{image}">
<link rel="icon" href="{root}favicon.svg">
<link rel="stylesheet" href="{root}style.css">
</head>
<body id="top">
<div class="site">
<header>
<a class="logo" href="{home}">Hans Fritz</a>
<input type="checkbox" id="menu" aria-label="Show menu"><label class="burger" for="menu" aria-hidden="true">&#9776;</label>
<nav>
<a class="work" href="{home}"{cur('index')}>Work</a>
{nav}<a class="contact" href="{root}contact"{cur('contact')}>Contact</a>
</nav>
</header>
<main>
{body}
</main>
</div>
</body>
</html>
'''
    open(f'docs/{slug}.html','w',encoding='utf8',newline='\n').write(html)
read=lambda s:open(f'content/{s}.html',encoding='utf8').read()
top='<a class="top" href="#top">&uarr; Back to Top</a>'
intro=read('intro')
covers=intro+'<div class="covers">\n'+''.join(f'<a class="cover" href="{s}"><img src="assets/cover-{s}.webp" alt="{escape(t)}" width="1200" height="1200"><span><small>{y}</small>{escape(t)}</span></a>\n' for s,t,y,_ in PROJECTS)+'</div>\n'+top
page('index','Hans Fritz','Hans Fritz builds VR that helps people learn, move and get organized.',covers,'cover-flappin.webp')
for s,t,y,d in PROJECTS:
    page(s,f'Hans Fritz - {t}',d,f'<h1>{escape(t)}</h1>\n'+read(s)+top,f'cover-{s}.webp')
page('contact','Hans Fritz - Contact','Get in touch with Hans Fritz.','<h1>Contact</h1>\n'+read('contact')+SOCIAL,'contact-1.webp')
page('404','Hans Fritz - Not found','Page not found.','<h1>Page not found</h1><p class="center"><a href="/">See my work</a></p>','cover-flappin.webp','/',False)
open('docs/work.html','w').write('<!DOCTYPE html><title>Hans Fritz</title><link rel="canonical" href="https://hansfritz.com/"><meta http-equiv="refresh" content="0;url=./"><a href="./">Hans Fritz</a>\n')
open('docs/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{URL}/{p}</loc></url>' for p in ['']+[x[0] for x in PROJECTS]+['contact'])+'</urlset>\n')
open('docs/favicon.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="7" fill="#222"/><path d="M6 7v18M14 7v18M6 16h8M19 25V7h8M19 16h7" stroke="#eee" stroke-width="3" fill="none"/></svg>')
shutil.copy('style.css','docs/style.css')
print('built docs/')
