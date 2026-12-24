import re,os,json,html,shutil,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import datetime
from pages import S,G
R=(os.environ.get('SITE') or '/home/claude/whetora-website').rstrip('/')+'/';U='https://whetora.com';D='2026-12-23'
G.sort(key=lambda p:p.get('date',D),reverse=True)
day=lambda p:p.get('date',D)
def nice(p): d=datetime.date.fromisoformat(day(p));return f'{d.day} {d:%B %Y}'
src=open(R+'index.html').read()
def css(marker):
    i=src.index(marker);a=src.rindex('<style>',0,i);return src[a+7:src.index('</style>',a)]
base=css('@font-face').replace('url(fonts/','url(/fonts/')
wa=re.search(r'<a class="wa" .*?</a>',src,re.S).group(0)
vp=re.search(r"<script>\(\(\)=>\{const m=document.*?</script>",src,re.S).group(0)
flt=re.search(r'<a class="float" .*?</a>',src,re.S).group(0)
fcss='.float{position:fixed;right:max(22px,env(safe-area-inset-right));bottom:max(22px,env(safe-area-inset-bottom));z-index:30;display:grid;place-items:center;width:60px;height:60px;border-radius:50%;background:#25D366;box-shadow:0 10px 26px -6px rgba(23,19,43,.5)}.float svg{width:34px;height:34px;fill:#fff}@media(max-width:700px){.float{right:16px;bottom:16px;width:56px;height:56px}.fb{padding-bottom:64px}}';wcss='.wa{display:inline-flex;align-items:center;min-height:44px;gap:9px;padding:0 16px 0 7px;border-radius:12px;background:#fff;color:var(--ink);font-weight:600}.wa svg{width:30px;height:30px;padding:5px;border-radius:9px;background:#25D366;fill:#fff}'
hcss='''header{position:sticky;top:0;z-index:20;background:rgba(245,242,254,.97)}.nav{display:flex;align-items:center;justify-content:space-between;gap:20px;min-height:64px;padding-top:8px;padding-bottom:8px}.logo{display:flex;align-items:center;gap:10px;font:600 22px "Space Grotesk",sans-serif;letter-spacing:-.03em}.logo img{width:42px}.nav nav{display:flex;gap:22px;font-weight:600}.nav nav a{display:flex;align-items:center;min-height:44px}.nav nav a:hover{color:var(--deep)}.nav .btn{min-height:44px;padding:0 18px;font-size:15px;white-space:nowrap}@media(max-width:700px){.nav{flex-wrap:wrap}.nav nav{order:3;width:100%;justify-content:space-between;gap:8px;margin-top:-6px}header{position:static}}
.crumb{padding-top:22px;font-size:15px;color:var(--body)}.crumb a{text-decoration:underline;text-underline-offset:3px}
.top{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:40px;align-items:center;padding:20px 0 44px}.top h1{font-size:clamp(2.1rem,4vw,3rem);font-weight:700}.top .lead{margin-top:16px;font-size:18px;color:var(--body);max-width:620px}.top .btns{display:flex;flex-wrap:wrap;gap:10px;margin-top:22px}.top img{max-width:360px;justify-self:center;width:100%}.by{margin-top:14px;font-size:15px;color:var(--body)}@media(max-width:800px){.top{grid-template-columns:minmax(0,1fr);gap:10px}.top img{max-width:280px}}
.cols{display:grid;grid-template-columns:minmax(0,1fr) 320px;gap:32px;align-items:start}@media(max-width:1000px){.cols{grid-template-columns:minmax(0,1fr)}}
article{background:#fff;border-radius:26px;padding:36px 44px 44px;font-size:17px;line-height:1.65}article>*{max-width:680px}article h2{font-size:clamp(1.4rem,2.4vw,1.75rem);margin:36px 0 12px}article h2:first-child{margin-top:0}article p{margin:0 0 14px;color:#332D4B}article ul,article ol{margin:0 0 16px;padding-left:24px;color:#332D4B}article li{margin:8px 0;padding-left:4px}article li::marker{color:var(--purple);font-weight:600}article b{color:var(--ink)}article a{color:var(--deep);font-weight:600;text-decoration:underline;text-underline-offset:3px}
blockquote{margin:0 0 16px;padding:16px 20px;border-radius:16px;background:var(--bg);color:var(--ink)}.sum{margin:0 0 18px;border-radius:18px;background:var(--bg);padding:8px 20px}.sum div{display:flex;justify-content:space-between;gap:20px;padding:11px 0;border-bottom:1px solid var(--line)}.sum div:last-child{border:0;font-weight:600;color:var(--deep)}.sum dd{font-weight:600;white-space:nowrap}
article details{border-radius:16px;background:var(--bg);margin:0 0 9px;max-width:680px}article summary{cursor:pointer;padding:14px 18px;font:600 17px/1.35 "Space Grotesk",sans-serif}article details p{padding:0 18px 14px;margin:0}
.rail{display:grid;gap:16px;position:sticky;top:88px}@media(max-width:1000px){.rail{position:static}}.box{border-radius:22px;background:#fff;padding:22px 24px}.box.cta{background:var(--purple);color:#fff}.box h2{font-size:21px}.box p{margin:8px 0 16px}.box .ghost{width:100%}.box ul{list-style:none;margin-top:8px}.box li a{display:flex;align-items:center;min-height:44px;padding:6px 0;font-weight:600;color:var(--deep);line-height:1.3}.box li a:hover{text-decoration:underline}
.cards{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;padding-bottom:24px}@media(max-width:700px){.cards{grid-template-columns:minmax(0,1fr)}article{padding:26px 22px 30px}}.cards a{background:#fff;border-radius:22px;padding:24px;display:block;transition:background .2s}.cards a:hover{background:var(--soft)}.cards img{width:190px;height:auto}.cards small{display:block;margin:6px 0 4px;font-size:15px;color:var(--body)}.cards h2{font-size:21px;line-height:1.2}.cards p{margin-top:8px;color:var(--body)}
.end2{height:56px}footer{background:var(--ink);color:#C5BDE4;padding:38px 0;font-size:15px}.fl{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px;padding-bottom:26px}.fl b{display:block;color:#fff;margin-bottom:4px}.fl a{display:flex;align-items:center;min-height:36px}.fl a:hover{color:#fff;text-decoration:underline}@media(max-width:700px){.fl{grid-template-columns:minmax(0,1fr)}.fl a{min-height:44px}}.fc{display:flex;flex-wrap:wrap;align-items:center;gap:6px 18px;padding-right:70px}.fb{display:flex;flex-wrap:wrap;gap:12px;align-items:center;justify-content:space-between;padding-top:20px;border-top:1px solid #3A3358}
'''
CSS=(base+hcss+wcss+fcss).strip()
open(R+'pages.css','w').write(CSS)
cols=lambda:f'''<div class="fl"><nav aria-label="Services"><b>What I build</b>{"".join(f'<a href="/{p["slug"]}/">{p["nav"]}</a>' for p in S if p["slug"] not in("systems-for-refurbishment-companies","ai-consultant-kent"))}</nav><nav aria-label="Who it's for"><b>Who I work with</b><a href="/lead-finding-for-subcontractors/">Subcontractors</a><a href="/systems-for-refurbishment-companies/">Refurbishment companies</a><a href="/ai-consultant-kent/">Businesses in Kent</a><a href="/demos/subcontractors/">Full subcontractor demo</a><a href="/demos/refurbishment/">Full refurbishment demo</a></nav><nav aria-label="Blog"><b>Blog</b>{"".join(f'<a href="/guides/{p["slug"]}/">{p["nav"]}</a>' for p in G[:5])}<a href="/guides/">Every article</a></nav></div>'''
def ld(o): return '<script type="application/ld+json">'+json.dumps(o,ensure_ascii=False).replace('<','\\u003c')+'</script>'
BIZ={"@type":"ProfessionalService","@id":U+"/#business","name":"Whetora AI Systems","alternateName":"Whetora","url":U+"/","logo":U+"/img/logo.png","image":U+"/img/share.png","email":"aj@whetora.com","description":"Systems that find work, chase quotes and answer calls for subcontractors, refurbishment companies and other growing businesses.","address":{"@type":"PostalAddress","addressLocality":"Canterbury","addressRegion":"Kent","addressCountry":"GB"},"areaServed":{"@type":"Country","name":"United Kingdom"}}
def head(title,desc,path,img='/img/share.png',typ='website',extra=''):
    e=html.escape
    return f'''<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{vp}
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{U}{path}">
<meta property="og:type" content="{typ}"><meta property="og:site_name" content="Whetora AI Systems"><meta property="og:locale" content="en_GB">
<meta property="og:url" content="{U}{path}"><meta property="og:title" content="{e(title.split(' | ')[0])}"><meta property="og:description" content="{e(desc)}"><meta property="og:image" content="{U}{img}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/img/icon.png">
<link rel="preload" href="/fonts/space-grotesk.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/pages.css">
{extra}</head>
<body>
<header><div class="wrap nav"><a href="/" class="logo"><img src="/img/logo.png" alt="" width="250" height="150">Whetora</a><nav aria-label="Main"><a href="/">Home</a><a href="/#demos">Demos</a><a href="/#services">What I build</a><a href="/guides/">Blog</a></nav><a class="btn main" href="https://calendly.com/aj-whetora" target="_blank" rel="noopener">Book a free call</a></div></header>
<main>'''
def foot(): return f'''<div class="end2"></div></main>
<footer><div class="wrap">{cols()}<div class="fb"><span>© 2026 Whetora AI Systems, Canterbury, UK</span><span class="fc">{wa}<a href="mailto:aj@whetora.com">aj@whetora.com</a></span></div></div></footer>
{flt}
</body>
</html>
'''
def block(b):
    k,v=b
    if k=='h': return f'<h2>{v}</h2>'
    if k=='p': return f'<p>{v}</p>'
    if k in('ul','ol'): return f'<{k}>'+''.join(f'<li>{x}</li>' for x in v)+f'</{k}>'
    if k=='q': return f'<blockquote>{v}</blockquote>'
    if k=='sum': return '<dl class="sum">'+''.join(f'<div><dt>{a}</dt><dd>{c}</dd></div>' for a,c in v)+'</dl>'
def ctalink(p):
    if p['demo']: return '/?demo='+p['demo'].replace(' ','%20')+'#services','Ask for a free demo',''
    return 'https://calendly.com/aj-whetora','Book a free call',' target="_blank" rel="noopener"'
by={p['slug']:p for p in S}
made=[]
def write(path,t):
    d=R+path.strip('/');os.makedirs(d,exist_ok=True);open(d+'/index.html','w').write(t);made.append(path)
def crumbs(items): return ld({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":U+u} for i,(n,u) in enumerate(items)]})
def page(p,guide):
    path=('/guides/' if guide else '/')+p['slug']+'/';h,t,x=ctalink(p)
    cr=[('Home','/')]+([('Blog','/guides/')] if guide else [])+[(p['nav'],path)]
    main=ld({"@context":"https://schema.org","@type":"Article","headline":p['h1'],"description":p['desc'],"image":U+"/img/share.png","datePublished":day(p),"dateModified":day(p),"author":{"@type":"Person","name":"AJ","jobTitle":"Founder, Whetora AI Systems","url":U+"/ai-consultant-kent/"},"publisher":BIZ,"mainEntityOfPage":U+path}) if guide else ld({"@context":"https://schema.org","@type":"Service","name":p['nav'],"description":p['desc'],"url":U+path,"provider":BIZ,"areaServed":{"@type":"Country","name":"United Kingdom"}})
    body='\n'.join(block(b) for b in p['body'])
    if p.get('faq'): body+='\n<h2>Common questions</h2>\n'+'\n'.join(f'<details><summary>{a}</summary><p>{c}</p></details>' for a,c in p['faq'])
    if guide:
        r=by[p['rel']];body+=f'\n<h2>Want it done for you?</h2>\n<p>I build systems that take care of this in the background. See <a href="/{r["slug"]}/">{r["nav"][0].lower()+r["nav"][1:] if not r["nav"].startswith(("CRM","AI")) else r["nav"]}</a>, or ask for a free demo made for your business.</p>'
    others=[q for q in G if q is not p][:4] if guide else [q for q in S if q is not p][:5]
    pre='/guides/' if guide else '/'
    bc=' / '.join(f'<a href="{u}">{n}</a>' for n,u in cr[:-1])
    alt={'leads':'Map with three projects marked on it','voice':'A telephone ringing','crm':'A board with cards moving between columns','refurbishment':'An office block with scaffolding','reviews':'A star with review stars around it','content':'Social posts being made','custom':'A website with a gear in front of it','other':'A shop with an awning','subcontractors':'A tradesperson\'s van'}[p['img']]
    extra=(f'<a class="btn ghost" href="https://calendly.com/aj-whetora" target="_blank" rel="noopener">Book a free call</a>' if p['demo'] and not guide else '')
    s=head(p['title'],p['desc'],path,typ='article' if guide else 'website',extra=crumbs(cr)+'\n'+main+'\n')+f'''<div class="wrap">
<nav class="crumb" aria-label="Breadcrumb">{bc} / <span aria-current="page">{p['nav']}</span></nav>
<div class="top"><div><h1>{p['h1']}</h1><p class="lead">{p['intro']}</p>{'<p class="by">By AJ, founder of Whetora. <time datetime="'+day(p)+'">'+nice(p)+'</time></p>' if guide else f'<div class="btns"><a class="btn main" href="{h}"{x}>{t}</a>{extra}</div>'}</div><img src="/img/{p['img']}.svg" width="400" height="280" alt="{html.escape(alt)}"></div>
<div class="cols"><article>
{body}
</article>
<aside class="rail"><div class="box cta"><h2>See it for your business</h2><p>{'I build you a free demo, then show you on a free 30-minute call.' if p['demo'] else 'A free 30-minute call and a written plan to keep.'}</p><a class="btn ghost" href="{h}"{x}>{t}</a></div>
<div class="box"><h2>{'More from the blog' if guide else 'Also worth a look'}</h2><ul>{''.join(f'<li><a href="{pre}{q["slug"]}/">{q["nav"]}</a></li>' for q in others)}</ul></div></aside></div>
</div>'''+foot()
    write(path,s)
for p in S: page(p,False)
for p in G: page(p,True)
write('/guides/',head('Blog for Subcontractors and Refurbishment Companies | Whetora','Short, practical articles on finding work earlier, following up quotes, answering calls and getting paid for extras. Free to read, with messages to copy.','/guides/',extra=crumbs([('Home','/'),('Blog','/guides/')])+'\n')+f'''<div class="wrap"><nav class="crumb" aria-label="Breadcrumb"><a href="/">Home</a> / <span aria-current="page">Blog</span></nav><div class="top" style="padding-bottom:28px"><div><h1>The Whetora blog</h1><p class="lead">Practical help with finding work, winning it and getting paid for all of it. Free to read, with messages to copy.</p></div></div>
<div class="cards">{''.join(f'<a href="/guides/{p["slug"]}/"><img src="/img/{p["img"]}.svg" width="400" height="280" alt=""><small>{nice(p)}</small><h2>{p["h1"]}</h2><p>{p["desc"]}</p></a>' for p in G)}</div></div>'''+foot())
# full demo pages: the apps live in demos/*.js and demos/demo.css
def demo(slug,title,desc,h1,lead,js,firm,mark,keep,addh,other):
    path=f'/demos/{slug}/'
    write(path,head(title,desc,path,extra=crumbs([('Home','/'),(h1,path)])+'\n<link rel="stylesheet" href="/demos/demo.css?v=1">\n')+f"""<section class="dhead"><div class="dwrap"><div class="in"><div><h1>{h1}</h1><p>{lead}</p></div><a class="btn ghost" href="{other[0]}">{other[1]}</a></div>
<p class="fake"><b>Demo</b><span>Every company, person, phone number and price in here is made up. Press anything you like, nothing gets sent.</span></p></div></section>
<div class="dwrap"><div class="fx" id="fx"><div class="fxs"><div class="in"><div class="firm"><i>{mark}</i>{firm}</div><nav class="nv" id="fxn" aria-label="Demo screens"></nav></div></div><div class="fxm" id="fxm"><div id="fxv"></div>{keep}</div></div></div>
<section class="adds" id="add-ons"><div class="dwrap"><h2>{addh}</h2><p>This is a starting point. Pick what you'd want and I'll build your free demo around it.</p><div><div class="addg" id="addg"></div><div class="yours" id="yours" aria-live="polite"></div></div></div></section>
<dialog class="dlg2" id="dlg"></dialog><dialog class="scan" id="scan"></dialog><div class="toast" id="toast" role="status" hidden></div>
<script src="/demos/core.js?v=1"></script><script src="/demos/{js}.js?v=1"></script>"""+foot())
demo('subcontractors','Subcontractor Lead Finding Demo, Try It Yourself | Whetora','Click around a full lead finding system for a subcontractor: projects on a map, who to ring, follow-ups, quotes and paperwork. Made-up data, free to try.','The full subcontractor demo','A whole system for an electrical firm in Canterbury. It finds the work, tells you who to ring, writes the follow-ups and drafts the quote.','sub','Northgate','N','','What else could yours do?',('/demos/contractors/','Try it for your own trade'))
demo('refurbishment','Refurbishment Company Software Demo, Try It Yourself | Whetora','Click around a full system for a refurbishment company: price a job, run it week by week, get extras agreed and get paid. Made-up data, free to try.','The full refurbishment demo','A whole system for a refurbishment company. Price a job in minutes, run it week by week and get every extra agreed in writing.','ref','Fernhill','F','<div id="keep-price" hidden><div class="vh"><div><h2 tabindex="-1">Price a job</h2><p>Tick what the building needs. The room, the price, the weeks and the proposal all change together.</p></div></div><div id="refurbishment"><div class="screen plan-app" style="margin:0;box-shadow:none;background:#fff;border-radius:20px;overflow:clip"><div class="pl"><div class="room"><div id="room"></div><p id="roomcap" class="mute" aria-live="polite"></p></div><div class="set" id="set"></div></div><div class="res" id="res"></div></div></div></div>','What else could yours do?',('/demos/subcontractors/','See the subcontractor demo'))
open(R+'404.html','w').write(head('Page not found | Whetora','That page has moved or never existed.','/').replace(f'<link rel="canonical" href="{U}/">','<meta name="robots" content="noindex">')+'<div class="wrap"><div class="top"><div><h1>That page isn\'t here</h1><p class="lead">It may have moved. Try the home page, or pick something below.</p><div class="btns"><a class="btn main" href="/">Go to the home page</a></div></div></div></div>'+foot())
urls=['/']+made+['/demos/contractors/']
LM={'/guides/'+p['slug']+'/':day(p) for p in G};LM['/guides/']=LM['/']=max(LM.values())
open(R+'sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{U}{u}</loc><lastmod>{LM.get(u,D)}</lastmod></url>\n' for u in urls)+'</urlset>\n')
open(R+'robots.txt','w').write(f'User-agent: *\nAllow: /\nDisallow: /api/\n\nSitemap: {U}/sitemap.xml\n')
# home page: title, description, canonical, structured data, footer links, ?demo= opens the box
s=src
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
if 'rel="canonical"' not in s:
    r('<title>Whetora AI Systems | Systems for subcontractors and refurbishment companies</title>','<title>AI Systems for Subcontractors and Refurbishment Companies | Whetora</title>\n<link rel="canonical" href="https://whetora.com/">')
    r('Whetora builds systems that find projects early, chase quotes and answer calls for subcontractors, refurbishment companies and other growing businesses. Book a free system audit.','Systems that find you projects early, chase your quotes and answer your calls. Built for subcontractors, refurbishment companies and growing UK businesses. Free demo.')
    qa=[(re.sub('<[^>]+>','',a),re.sub('<[^>]+>','',c)) for a,c in re.findall(r'<details(?: open)?><summary>(.*?)</summary><p>(.*?)</p></details>',s[s.index('class="faq"'):s.index('class="end"')],re.S)]
    data=[dict({"@context":"https://schema.org"},**BIZ),{"@context":"https://schema.org","@type":"WebSite","name":"Whetora","url":U+"/"},{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":a,"acceptedAnswer":{"@type":"Answer","text":c}} for a,c in qa]}]
    r('<link rel="icon" href="img/icon.png">','<link rel="icon" href="img/icon.png">\n'+'\n'.join(ld(o) for o in data));print('faqs',len(qa))
    m=re.search(r'\.fl\{.*?(?=\.fb\{)',hcss,re.S).group(0)
    r('footer .wrap{display:flex;',m+'\nfooter .wrap{display:flex;')
    r('.fl{display:grid;','.fl{width:100%;display:grid;')
    r('<footer><div class="wrap"><span>',f'<footer><div class="wrap">{cols()}<span>')
    r('\nfromHash();\n}','''\nfromHash();
/* links from the service pages, such as /?demo=lead%20finding, open the box straight away */
{const d=new URLSearchParams(location.search).get('demo');if(['lead finding','call answering','CRM','reviews','content','website','proposal','job tracking'].includes(d)){const b=document.createElement('button');b.type='button';b.dataset.demo=d;b.hidden=true;document.body.append(b);b.click();b.remove();history.replaceState(null,'',location.pathname+location.hash)}}
}''')
    open(R+'index.html','w').write(s)
s=open(R+'index.html').read()
cards=''.join(f'<a href="/guides/{p["slug"]}/"><img src="img/{p["img"]}.svg" width="400" height="280" alt="" loading="lazy"><small>{nice(p)}</small><h3>{p["h1"]}</h3></a>' for p in G[:3])
s,n=re.subn(r'(<div class="posts">).*?(</div></div></section>)',lambda m:m[1]+cards+m[2],s,flags=re.S);assert n==1
s,n=re.subn(r'<div class="fl"><nav aria-label="Services">.*?</nav></div>',lambda m:cols(),s,flags=re.S);assert n==1
open(R+'index.html','w').write(s)
X=os.path.join(os.path.dirname(os.path.abspath(__file__)),'extras')
if os.path.isdir(X): shutil.copytree(X,R,dirs_exist_ok=True)
print(made)
