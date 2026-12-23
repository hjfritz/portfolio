"""Builds docs/ from content/. Usage: python build.py
To edit a page, change content/<page>.html. To add one, add it to PROJECTS,
fill in its details, write content/<slug>.html and put a square cover at docs/assets/cover-<slug>.webp.
Set the CONTACT_EMAIL environment variable to include an Email link on the Contact page."""
import os,shutil
from html import escape
os.chdir(os.path.dirname(os.path.abspath(__file__)))
URL='https://hansfritz.com'
PROJECTS=[ # slug, title, tier (featured/work/earlier), role on the homepage, description, facts, (button text, link)
 ('ready-hero-fit','Ready Hero Fit','featured','Cofounder and VR developer','A sci-fi rowing adventure that makes exercise fun. In early access on Meta Quest.',
  [('Role','Cofounder, VR developer'),('Platform','Meta Quest'),('Year','2022 to now')],
  ('Get it on Meta Quest','https://www.meta.com/experiences/ready-hero-fit-rowing-fitness-adventure/7034595616641815/')),
 ('sword-reverie','Sword Reverie','featured','VR developer and prototyper','An anime-style action game by Isekai Entertainment. I designed 16 player skills and contributed to a 9x increase in sales.',
  [('Role','VR developer, prototyper'),('Studio','Isekai Entertainment'),('Platform','Meta Quest, Steam'),('Year','2025')],
  ('View on Steam','https://store.steampowered.com/app/1377430/')),
 ('flappin','Flappin','work','VR developer','Flappy Bird, played with your arms.',
  [('Role','VR developer'),('Platform','Meta Quest'),('Year','2025')],
  ('Get it on Meta Quest','https://www.meta.com/experiences/flappin/24515722991453223/')),
 ('gorilla-vs-100','Gorilla vs 100','work','Lead developer','You are a giant gorilla. They are not.',
  [('Role','Lead developer, technical designer'),('Platform','Meta Quest 2 and 3'),('Year','2025'),('Time','2 weeks'),('Built with','Unity')],
  ('Get it on Meta Quest','https://www.meta.com/experiences/gorilla-vs-100/24190801483865205/')),
 ('window-180','Window 180','work','VR180 video creator','Real places in stereoscopic 3D, made for a headset.',
  [('Role','Filming, writing, narration, editing'),('Format','VR180 stereoscopic 3D'),('Camera','Modified Kandao 360'),('Year','2025 to now'),('Videos','15 so far')],
  ('Watch on YouTube','https://www.youtube.com/@Window180')),
 ('cloudreach','Cloudreach','work','Co-creator and VR developer','A block-stacking game made in four days.',
  [('Role','Co-creator, VR developer'),('Platform','SideQuest'),('Year','2024'),('Time','4 days'),('Team','2 people')],
  ('Get it on SideQuest','https://sidequestvr.com/app/20190/cloudreach')),
 ('fantasy-fit','Fantasy Fit','earlier','Environments, training and music','A fitness RPG where exercises are your attacks.',
  [('Role','Environments, abilities, training, music'),('Platform','VR'),('Year','2022'),('Time','4 weeks'),('Team','3 people')],None),
 ('market-mania','Market Mania','earlier','Design, 3D modeling and music','A supermarket dash that teaches you a language.',
  [('Role','Design, 3D modeling, music'),('Platform','VR'),('Year','2022'),('Time','1 week'),('Team','2 people')],None)]
LINKS=[('LinkedIn','https://www.linkedin.com/in/hans-fritz-xr'),
 ('YouTube','https://www.youtube.com/@hansthefritz'),('GitHub','https://github.com/hjfritz')]
if os.environ.get('CONTACT_EMAIL'): LINKS.append(('Email','mailto:'+os.environ['CONTACT_EMAIL']))
else: print('WARNING: CONTACT_EMAIL is not set, so the Contact page has no Email link')
SOCIAL='<ul class="social">\n'+''.join(f'<li><a href="{escape(u)}">{n}</a></li>\n' for n,u in LINKS)+'</ul>'
def page(slug,title,desc,body,image,root='',index=True):
    cur=lambda s:' aria-current="page"' if s==slug else ''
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
<header>
<a class="logo" href="{home}">Hans Fritz</a>
<nav>
<a href="{home}#work"{cur('index')}>Work</a>
<a href="{root}resume"{cur('resume')}>Resume</a>
<a href="{root}contact"{cur('contact')}>Contact</a>
</nav>
</header>
<main>
{body}
</main>
</body>
</html>
'''
    open(f'docs/{slug}.html','w',encoding='utf8',newline='\n').write(html)
read=lambda s:open(f'content/{s}.html',encoding='utf8').read()
def following(slug):
    order=[p for p in PROJECTS]; i=[p[0] for p in order].index(slug); s,t,_,role,desc=order[(i+1)%len(order)][:5]
    return f'''<a class="next" href="{s}">
<img src="assets/cover-{s}.webp" alt="" width="600" height="600" loading="lazy">
<span><small>Next project</small><b>{escape(t)}</b>{escape(desc)}</span>
</a>'''
intro=read('intro')
def card(p):
    s,t,tier,role,desc=p[:5]
    return f'''<a class="card" href="{s}">
<img src="assets/cover-{s}.webp" alt="" width="600" height="600">
<div><h3>{escape(t)}</h3>
<p class="role">{escape(role)}</p>
<p>{escape(desc)}</p></div>
</a>
'''
def group(tier): return f'<div class="cards {tier}">\n'+''.join(card(p) for p in PROJECTS if p[2]==tier)+'</div>\n'
home=intro+'<h2 class="sr" id="work">Featured work</h2>\n'+group('featured')+'<h2 class="label">More projects</h2>\n'+group('work')+'<h2 class="label">Earlier work</h2>\n'+group('earlier')+read('skills')
page('index','Hans Fritz - XR Unity Developer','Hans Fritz is an XR Unity developer who builds VR that helps people learn, move and get organized.',home,'cover-ready-hero-fit.webp')
for s,t,tier,role,desc,facts,button in PROJECTS:
    head=f'<h1>{escape(t)}</h1>\n<p class="lede">{escape(desc)}</p>\n<dl class="facts">\n'+''.join(f'<div><dt>{k}</dt><dd>{escape(v)}</dd></div>\n' for k,v in facts)+'</dl>\n'
    if button: head+=f'<p><a class="button" href="{escape(button[1])}" target="_blank" rel="noopener">{escape(button[0])}</a></p>\n'
    page(s,f'Hans Fritz - {t}',desc,f'<article class="project">\n{head}{read(s)}{following(s)}\n</article>',f'cover-{s}.webp')
# The resume page and the PDF both come from resume/resume.html. After editing it, run resume/make_resume.py too.
cv=open('resume/resume.html',encoding='utf8').read().split('<body>')[1].split('</body>')[0]
email=os.environ.get('CONTACT_EMAIL')
cv=cv.replace('{{EMAIL}}',email) if email else cv.replace('<a href="mailto:{{EMAIL}}">{{EMAIL}}</a> | ','')
cv=cv.replace('\n\n<h2>','\n<p class="actions"><a class="button" href="Hans-Fritz-Resume.pdf" download>Download PDF</a></p>\n\n<h2>',1)
page('resume','Hans Fritz - Resume','Resume of Hans Fritz, XR Unity developer.',f'<article class="project cv">{cv}</article>','contact-1.webp')
page('contact','Hans Fritz - Contact','Get in touch with Hans Fritz.',read('contact').replace('{{LINKS}}',SOCIAL),'contact-1.webp')
page('404','Hans Fritz - Not found','Page not found.','<article class="project"><h1>Page not found</h1><p><a class="button" href="/">See my work</a></p></article>','cover-flappin.webp','/',False)
open('docs/work.html','w').write('<!DOCTYPE html><title>Hans Fritz</title><link rel="canonical" href="https://hansfritz.com/"><meta http-equiv="refresh" content="0;url=./"><a href="./">Hans Fritz</a>\n')
open('docs/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{URL}/{p}</loc></url>' for p in ['']+[x[0] for x in PROJECTS]+['resume','contact'])+'</urlset>\n')
open('docs/favicon.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="7" fill="#13232f"/><path d="M6 7v18M14 7v18M6 16h8M19 25V7h8M19 16h7" stroke="#d6eb45" stroke-width="3" fill="none"/></svg>')
shutil.copy('style.css','docs/style.css')
print('built docs/')
