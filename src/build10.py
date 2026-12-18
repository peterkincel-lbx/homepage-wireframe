import re,base64,sys,os
V2=os.environ.get('LBX_V2')=='1'
def _v2js():
    j=open('/home/claude/work/vel/velaris.js').read();i=j.index("V(document.querySelector('.aurora.au-cta')");k=j.index('})();',i)+5
    return open('/home/claude/work/vel/stripes_core.js').read()+j[k:]
sys.path.insert(0,'/home/claude/work'); import darkmap, logos, pres, badges, cases, facts
import cases2
s=open('/home/claude/work/wf_orig.html',encoding='utf8').read()
INT=[('shopify','Shopify'),('shopware','Shopware'),('magento','Magento'),('woocommerce','WooCommerce'),('prestashop','PrestaShop'),('bigcommerce','BigCommerce'),('opencart','OpenCart'),('shoptet','Shoptet'),('squarespace','Squarespace'),('commercetools','commercetools'),('gambio','Gambio'),('oxid','OXID'),('custom','Custom stores')]
INT2=[('vtex','VTEX'),('wix','Wix Stores'),('wordpress','WordPress'),('sitecore','Sitecore'),('mirakl','Mirakl'),('oracle','Oracle Commerce'),('drupal','Drupal'),('webflow','Webflow'),('ecwid','Ecwid'),('sylius','Sylius'),('idosell','IdoSell'),('shoper','Shoper')]
def _iu(k):
    import base64 as b
    f='/home/claude/work/int/'+k+('.svg' if k=='custom' else '.webp')
    return 'data:'+('image/svg+xml' if k=='custom' else 'image/webp')+';base64,'+b.b64encode(open(f,'rb').read()).decode()
INTCSS='html[lang] body .gs-int .itile .ilogo[class*="ilogo--"]{width:36px !important;height:36px !important;border-radius:10px !important;animation:none !important;background-color:transparent !important;background-position:center !important;background-size:contain !important;background-repeat:no-repeat !important}'+''.join('html[lang] body .gs-int .itile .ilogo.ilogo--'+k+'{background-image:url('+_iu(k)+') !important}' for k,_ in INT+INT2)
TXT=[('Install a ready-made connector for Shopify, Shopware, Magento and more. Your catalog syncs on its own.','Connect your store through a ready-made platform connector.'),('The Luigi’s Box tech team sets everything up. AI agents do the groundwork, and a specialist approves each step before launch.','The Luigi’s Box tech team sets it up for you.'),('Build on Luigi’s Box JavaScript libraries and the open API, and keep your product IDs as they are.','Your team builds on Luigi’s Box JavaScript libraries and the API.')]
def _txt(h):
    for a,b in TXT: h=h.replace(a,b)
    return h
GSINT=('<p class="t">Price and stock updates reach your storefront in seconds, and adding a new country needs no new integration.</p><a class="btn btn-sec gs-int-btn" href="#">See All Integrations</a></div>','<p class="t">AI agents handle most of the setup, and a Luigi’s Box specialist checks every step before launch. Price and stock updates reach your storefront in seconds.</p><div class="gs-int-btns"><a class="btn btn-d" href="#">Start Your Free Trial</a><a class="btn btn-sec gs-int-btn" href="#">See All Integrations</a></div></div>')
GSCSS='@media (min-width:1025px){html[lang] body .gs-int{grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr)}}html[lang] body .gs-int .gs-int-btns{display:flex;flex-wrap:wrap;gap:12px;margin-top:12px}html[lang] body .gs-int .gs-int-btns .btn{margin-top:0;align-self:auto}@media (max-width:760px){html[lang] body .gs-int .gs-int-btns{flex-direction:column}html[lang] body .gs-int .gs-int-btns .btn{width:100%;justify-content:center}}'
LEAD=('<p class="lead" style="max-width:600px">One engine for search, recommendations, category pages and more. Relevant from day one and self-tuning after that.</p>','<p class="lead lbx-lead2">Luigi’s Box AI runs search, recommendations, category pages, and AI visibility from one engine.<br class="lbx-br"> It’s relevant from day one and keeps tuning itself.</p>')
HTR=('10 years of <span>client results</span></h2>','10 years of <span>client results to build on</span></h2>')
HEROB=('self-tuning after that.</p>\n    <div style="display:flex;gap:12px;flex-wrap:wrap;justify-content:center"><a class="btn btn-d" href="#">Book a Demo</a><a class="btn btn-l" href="#">Get Free Preview</a></div>','self-tuning after that.</p>\n    <div style="display:flex;gap:12px;flex-wrap:wrap;justify-content:center"><a class="btn btn-d" href="#">Try It Free</a><a class="btn btn-l" href="#">Book a Demo</a></div>')
RVS=('<h2 class="h2">Real teams, <span>real results</span></h2></div>','<h2 class="h2">Real teams, <span>real results</span></h2><p class="lead" style="margin-top:16px">Hundreds of online stores have reviewed Luigi’s Box. Here’s an idea of what they say.</p></div>')
AV=[('jz','Jakub Žilinčan'),('jn','Jiří Navrátil'),('lz','Luka Zivko')]
AVCSS=''.join('html[lang] body section .trv-track .rv2 .av2.av2--'+k+'{background:url(data:image/webp;base64,'+__import__('base64').b64encode(open('/home/claude/work/vel/'+k+'.webp','rb').read()).decode()+') center/cover no-repeat !important}' for k,_ in AV)
blk='<style id="lbx-buttons">'+open('/home/claude/work/btn.css').read()+'</style>\n<style id="lbx-dark">'+open('/home/claude/work/dark.css').read()+'</style>\n<style id="lbx-velaris">'+(open('/home/claude/work/vel/stripes.css').read() if V2 else open('/home/claude/work/vel/velaris.css').read())+open('/home/claude/work/vel/flute.css').read()+'</style>\n<style id="lbx-hero-shot">'+open('/home/claude/work/vel/heroshot.css').read()+'</style>\n<style id="lbx-logos">'+logos.CSS+badges.CSS+cases.CSS+cases2.CSS+AVCSS+INTCSS+GSCSS+facts.CSS+'</style>\n'+cases.JS+facts.JS+open('/home/claude/work/vel/flute.js').read()+'<script id="lbx-velaris-js">'+(_v2js() if V2 else open('/home/claude/work/vel/velaris.js').read())+'</script>\n'
def inj(h):
    h=logos.apply(h) if 'class="oc8-marq"' in h else h
    h=badges.apply(h) if 'class="trv-bds"' in h else h
    h=cases2.apply(h) if 'class="csx csz"' in h else h
    h=facts.apply(h)
    h=h.replace(*GSINT).replace(*RVS).replace(*HEROB).replace(*HTR)
    h=h.replace('font-size:clamp(48px,3.8vw,56px) !important','font-size:60px !important')
    import re as _re
    h=_re.sub(r'(<div class="irow r">).*?(</div>)',lambda m:m.group(1)+''.join('<span class="itile"><span class="ilogo ilogo--'+k+'"></span><span>'+n+'</span></span>' for k,n in INT2*2)+m.group(2),h,count=1,flags=_re.S)
    h=h.replace('<span class="ilogo"></span><span>Salesforce Commerce Cloud</span>','<span class="ilogo"></span><span>Gambio</span>').replace('<span class="ilogo"></span><span>SAP Commerce Cloud</span>','<span class="ilogo"></span><span>OXID</span>')
    for k,n in INT: h=h.replace('<span class="ilogo"></span><span>'+n+'</span>','<span class="ilogo ilogo--'+k+'"></span><span>'+n+'</span>')
    for k,n in AV: h=h.replace('<span class="av2"></span><span><b>'+n+'</b>','<span class="av2 av2--'+k+'"></span><span><b>'+n+'</b>')
    h=darkmap.html(h); i=h.rindex('</body>'); return h[:i]+blk+h[i:]
m=re.search(r'window\.__SHELL_B64="([^"]*)"',s)
shell=base64.b64decode(m.group(1)).decode('utf8')
m2=re.search(r'window\.__PAGE_B64="([^"]*)"',shell)
page=base64.b64decode(m2.group(1)).decode('utf8')
page2=inj(page); open(('/home/claude/work/page_v2.html' if V2 else '/home/claude/work/page10.html'),'w',encoding='utf8').write(page2)
shell2=pres.patch(shell.replace(m2.group(1),base64.b64encode(page2.encode()).decode(),1))
assert shell2.count('},3500);})();')==1
shell2=shell2.replace('},3500);})();','},20000);})();')
open('/home/claude/work/shell8.html','w',encoding='utf8').write(shell2)
out=s.replace(m.group(1),base64.b64encode(shell2.encode()).decode(),1)
i=out.index('<script>window.__SHELL_B64')
pre=darkmap.html(out[:i]).replace(*GSINT).replace(*RVS).replace(*HEROB).replace(*HTR)
out=pre+blk+out[i:]
out=out.replace('setTimeout(fail,2000)','setTimeout(fail,20000)',1)
_d="try{f.srcdoc="
_direct='if(/\\.github\\.io$/.test(location.hostname)){done=true;peek();return}\n  '
_M='<div class="g"><span>mode</span><div class="s"><button type="button" aria-pressed="true">Wireframe</button><button type="button" disabled title="Structure first, visuals next">Design</button></div></div>'
_G='<div class="g"><span>gradients</span><div class="s"><button type="button" data-hbg="fluted">Fluted</button><button type="button" data-hbg="velaris">Velaris</button></div></div>'
_S='setB(bar);\ndocument.documentElement.style.visibility="";})();}'
_H='setB(bar);\nfunction setG(v){v=v==="velaris"?"velaris":"fluted";d.querySelectorAll("[data-hbg]").forEach(function(b){b.setAttribute("aria-pressed",String(b.dataset.hbg===v))});try{localStorage.setItem("lbx-wf-bg",v)}catch(e){}window.postMessage({bg:v},"*")}d.querySelectorAll("[data-hbg]").forEach(function(b){b.addEventListener("click",function(){setG(b.dataset.hbg)})});var g0="fluted";try{g0=localStorage.getItem("lbx-wf-bg")||"fluted"}catch(e){}setG(g0);\ndocument.documentElement.style.visibility="";})();}'
print('peek anchors',out.count(_M),out.count(_S))
assert out.count(_M)==1 and out.count(_S)==1
out=out.replace(_M,_G,1).replace(_S,_H,1)
assert out.count(_d)==1
out=out.replace(_d,_direct+_d,1)
open(('/home/claude/work/wf_v2.html' if V2 else '/home/claude/work/wf_cases.html'),'w',encoding='utf8').write(out)
import difflib
print(len(s),len(out))
a=re.findall(r'<style[^>]*>.*?</style>',page,flags=re.S); b=re.findall(r'<style[^>]*>.*?</style>',page2,flags=re.S)
ch=sum(1 for x,y in zip(''.join(a).split('}'),''.join(b).split('}')) if x!=y); print('changed rules',ch)

# commentable copy: the page on its own (no dock/preview shell), so artifact comments can attach to its elements
_pg=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'page10.html')).read()
_meta=('<title>LBX Homepage Wireframe - Comments</title>\n'
       '<meta name="claude:search" content="A dark homepage wireframe for an AI search and discovery product, shown on its own so people can leave comments on any part of it. It has a hero with animated fluted gradients, a client logo strip, product suite cards, case studies, integrations, reviews, and a Book a demo section. Also known as a landing page mockup or website design review.">\n')
_i=_pg.find('<meta name="viewport"'); _j=_pg.find('>',_i)+1
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'wf_comments.html'),'w').write(_pg[:_j]+'\n'+_meta+_pg[_j:])

# GitHub Pages copy: the page loads directly (no preview shell), so the 4 MB shell payload is dropped
_g=open('/home/claude/work/wf_cases.html',encoding='utf8').read()
_m=re.search(r'window\.__SHELL_B64="[^"]*"',_g)
assert _m
open('/home/claude/work/wf_github.html','w',encoding='utf8').write(_g.replace(_m.group(0),'window.__SHELL_B64=""',1))
