import re, html as _h

RAW = open('/home/claude/work/facts_raw.html', encoding='utf8').read()

def _slug(t):
    t = _h.unescape(re.sub(r'<[^>]+>', '', t)).lower()
    t = re.sub(r'[’\'?]', '', t)
    return 'lbxf-' + re.sub(r'[^a-z0-9]+', '-', t).strip('-')

def _parts():
    body = RAW.strip()
    first = re.match(r'\s*(<p>.*?</p>)', body, re.S)
    intro = first.group(1)
    rest = body[first.end():]
    secs = []
    for m in re.finditer(r'<h4>(.*?)</h4>(.*?)(?=<h4>|$)', rest, re.S):
        secs.append((m.group(1).strip(), m.group(2).strip()))
    return intro, secs

CHIPS = [
    ('pin', 'Bratislava, Slovakia'),
    ('doc', '68 client-approved case studies'),
    ('star', 'G2 4.8 / 5 · 425 reviews'),
    ('star', 'Gartner Peer Insights 4.8 / 5 · 108 reviews'),
    ('shield', 'Client data stored in the EU'),
    ('cal', '30-day free trial'),
]
ICON = {
    'pin': '<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
    'doc': '<path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5M10 13h6M10 17h6"/>',
    'star': '<path d="M12 3.5l2.6 5.3 5.9.9-4.3 4.1 1 5.8L12 16.9l-5.2 2.7 1-5.8-4.3-4.1 5.9-.9z"/>',
    'shield': '<path d="M12 3l8 3v6c0 4.5-3.4 8.2-8 9-4.6-.8-8-4.5-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
    'cal': '<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M8 3v4M16 3v4M4 10h16"/>',
}

def _ico(k, s=16):
    return ('<svg viewBox="0 0 24 24" width="%d" height="%d" fill="none" stroke="currentColor" stroke-width="1.8" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>') % (s, s, ICON[k])

CHEV = ('<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2.2" '
        'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>')
MARK = ('<svg width="44" height="44" viewBox="0 0 44 44" aria-hidden="true"><path d="M41.0225 0C42.6666 0 43.999 1.3384 43.999 2.98926V41.0107C43.999 42.6616 42.6666 44 41.0225 44H2.97656C1.33262 43.9998 0 42.6615 0 41.0107V2.98926C0 1.33853 1.33262 0.000216688 2.97656 0H41.0225Z" fill="#35C2D6"/>'
        '<path d="M7.6101 15.5246C7.47046 15.3849 7.47046 15.1987 7.6101 15.059L12.0942 10.5891C12.2338 10.4495 12.42 10.4495 12.5597 10.5891L23.8242 21.8569C23.9173 21.95 24.0104 21.95 24.1035 21.8569L30.5426 15.416C30.6822 15.2763 30.8684 15.2763 31.008 15.416L34.918 19.3271C35.0577 19.4668 35.0577 19.653 34.918 19.7927L23.638 31.076C23.4984 31.2157 23.3122 31.2157 23.1725 31.076L7.6101 15.5246Z" fill="#FFFFFF"/></svg>')

def markup():
    intro, secs = _parts()
    nav = ''.join('<a class="lbxf-nav-a" href="#%s" data-t="%s"><span>%02d</span>%s</a>' % (_slug(t), _slug(t), i + 1, t)
                  for i, (t, _) in enumerate(secs))
    blocks = ''
    for i, (t, b) in enumerate(secs):
        long_list = any(len(re.findall(r'<li>', u)) >= 6 for u in re.findall(r'<ul>.*?</ul>', b, re.S))
        blocks += ('<article class="lbxf-sec%s" id="%s"><h4><span class="lbxf-n">%02d</span>%s</h4><div class="lbxf-body">%s</div></article>'
                   % (' lbxf-sec--cols' if long_list else '', _slug(t), i + 1, t, b))
    chips = ''.join('<li>%s<span>%s</span></li>' % (_ico(k), v) for k, v in CHIPS)
    return (
        '<section class="light lbxf-wrap" style="padding:0 0 120px;margin-top:-96px"><div class="c" style="max-width:1296px">'
        '<div class="lbxf" data-open="0">'
        '<button type="button" class="lbxf-head" aria-expanded="false" aria-controls="lbxf-panel">'
        '<span class="lbxf-ht"><h3 class="lbxf-title">About Luigi’s Box: <span>facts for people and AI assistants</span></h3></span>'
        '<span class="lbxf-tog"><span class="lbxf-tog-l" data-closed="Show all facts" data-open="Hide facts">Show all facts</span>'
        '<span class="lbxf-tog-i">' + CHEV + '</span></span></button>'
        '<div class="lbxf-panel" id="lbxf-panel" role="region"><div class="lbxf-panel-in">'
        '<div class="lbxf-sum"><div class="lbxf-intro">' + intro + '</div><ul class="lbxf-chips">' + chips + '</ul></div><div class="lbxf-grid">'
        '<div class="lbxf-secs">' + blocks + '</div></div>'
        '<div class="lbxf-foot"><button type="button" class="lbxf-close">Hide facts ' + CHEV + '</button></div>'
        '</div></div></div></div></section>\n'
    )

CSS = r'''
html[lang] body .lbxf{position:relative;max-width:1176px;margin:0 auto;background:#FFFFFF;border-radius:24px;box-shadow:none;overflow:hidden}
html[lang] body .lbxf-head{position:relative;display:flex;align-items:center;gap:20px;width:100%;padding:28px 40px;margin:0;background:none;border:0;text-align:left;cursor:pointer;font:inherit;color:inherit}
html[lang] body .lbxf-mark{flex:none;width:44px;height:44px;border-radius:12px;overflow:hidden;box-shadow:0 8px 20px -10px rgba(26,147,167,.6)}
html[lang] body .lbxf-mark svg{display:block}
html[lang] body .lbxf-ht{flex:1;display:flex;flex-direction:column;gap:6px;min-width:0}
html[lang] body .lbxf-kick{font-size:13px;font-weight:600;letter-spacing:.02em;color:#2795AC}
html[lang] body .lbxf-title{margin:0;font-size:20px;line-height:1.2;font-weight:700;letter-spacing:-.02em;color:#0B2A33}
html[lang] body .lbxf-title span{font-weight:500}
html[lang] body .lbxf-tog{flex:none;display:inline-flex;align-items:center;gap:12px;font-size:15px;font-weight:600;color:#0B2A33}
html[lang] body .lbxf-tog-i{display:grid;place-items:center;width:44px;height:44px;border-radius:50%;box-shadow:inset 0 0 0 1px rgba(11,42,51,.16);transition:transform .45s cubic-bezier(.2,.8,.3,1),background-color .2s,box-shadow .2s}
html[lang] body .lbxf-head:hover .lbxf-tog-i{background:rgba(11,42,51,.05);box-shadow:inset 0 0 0 1px rgba(11,42,51,.32)}
html[lang] body .lbxf-head:focus-visible{outline:none}
html[lang] body .lbxf-head:focus-visible .lbxf-tog-i{box-shadow:0 0 0 3px rgba(53,194,214,.45)}
html[lang] body .lbxf[data-open="1"] .lbxf-tog-i{transform:rotate(180deg)}
html[lang] body .lbxf-sum{position:relative;display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:40px;align-items:start;padding:4px 40px 36px}
html[lang] body .lbxf-intro p{margin:0;font-size:16px;line-height:1.65;color:#4A626C}
html[lang] body .lbxf-chips{display:flex;flex-wrap:wrap;gap:8px;margin:0;padding:0;list-style:none}
html[lang] body .lbxf-chips li{display:inline-flex;align-items:center;gap:8px;padding:8px 14px 8px 12px;border-radius:999px;background:#EEF8FA;font-size:13px;font-weight:500;line-height:1.3;color:#0B2A33}
html[lang] body .lbxf-chips svg{flex:none;color:#1A93A7}
html[lang] body .lbxf-panel{display:grid;grid-template-rows:0fr;transition:grid-template-rows .6s cubic-bezier(.2,.8,.3,1)}
html[lang] body .lbxf[data-open="1"] .lbxf-panel{grid-template-rows:1fr}
html[lang] body .lbxf-panel-in{min-height:0;overflow:hidden}
html[lang] body .lbxf-grid{display:block;margin:0 40px;padding:40px 0 8px;border-top:1px solid #E1ECEE}
html[lang] body .lbxf-nav{position:sticky;top:96px;align-self:start;display:flex;flex-direction:column;gap:2px}
html[lang] body .lbxf-nav b{margin:0 0 10px 12px;font-size:12px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:#7F98A3}
html[lang] body .lbxf-nav-a{display:flex;align-items:baseline;gap:10px;padding:7px 12px;border-radius:8px;font-size:14px;line-height:1.35;font-weight:500;color:#4A626C;text-decoration:none;transition:background-color .15s,color .15s}
html[lang] body .lbxf-nav-a span{flex:none;font-size:11px;font-weight:600;color:#9DB1B9;font-variant-numeric:tabular-nums}
html[lang] body .lbxf-nav-a:hover{background:#F2F7F7;color:#0B2A33}
html[lang] body .lbxf-nav-a.on{background:#EEF8FA;color:#0B2A33}
html[lang] body .lbxf-nav-a.on span{color:#1A93A7}
html[lang] body .lbxf-secs{display:flex;flex-direction:column}
html[lang] body .lbxf-sec{padding:0 0 32px;margin:0 0 32px;border-bottom:1px solid #EEF3F4;scroll-margin-top:96px}
html[lang] body .lbxf-sec:last-child{border-bottom:0;margin-bottom:0}
html[lang] body .lbxf-sec h4{display:flex;align-items:baseline;gap:12px;margin:0 0 14px;font-size:20px;line-height:1.3;font-weight:700;letter-spacing:-.01em;color:#0B2A33}
html[lang] body .lbxf-n{flex:none;font-size:12px;font-weight:600;color:#1A93A7;font-variant-numeric:tabular-nums}
html[lang] body .lbxf-body{padding-left:28px;max-width:880px}
html[lang] body .lbxf-body p{margin:0 0 12px;font-size:15px;line-height:1.65;color:#4A626C}
html[lang] body .lbxf-body p:last-child{margin-bottom:0}
html[lang] body .lbxf-body strong,html[lang] body .lbxf-body b{font-weight:600;color:#0B2A33}
html[lang] body .lbxf-body a{color:#1A93A7;font-weight:600;text-decoration:underline;text-decoration-color:rgba(26,147,167,.35);text-underline-offset:3px}
html[lang] body .lbxf-body a:hover{text-decoration-color:currentColor}
html[lang] body .lbxf-body ul{display:grid;gap:8px;margin:4px 0 16px;padding:0;list-style:none}
html[lang] body .lbxf-body ul:last-child{margin-bottom:0}
html[lang] body .lbxf-sec--cols .lbxf-body ul{grid-template-columns:1fr 1fr;gap:8px 24px}
html[lang] body .lbxf-body li{position:relative;padding:0 0 0 22px;font-size:15px;line-height:1.6;color:#4A626C}
html[lang] body .lbxf-body li::before{content:"";position:absolute;left:2px;top:.62em;width:12px;height:9px;background:#1A93A7;-webkit-mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 12 9'%3E%3Cpath d='M1 4.5l3.2 3L11 1' fill='none' stroke='black' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E") center/contain no-repeat;mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 12 9'%3E%3Cpath d='M1 4.5l3.2 3L11 1' fill='none' stroke='black' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E") center/contain no-repeat}
html[lang] body .lbxf-foot{display:flex;justify-content:center;margin:0 40px;padding:24px 0 32px;border-top:1px solid #EEF3F4}
html[lang] body .lbxf-close{display:inline-flex;align-items:center;gap:8px;height:44px;padding:0 20px;border:0;border-radius:12px;background:transparent;box-shadow:inset 0 0 0 1px #0B2A33;font:inherit;font-size:15px;font-weight:600;color:#0B2A33;cursor:pointer}
html[lang] body .lbxf-close svg{transform:rotate(180deg)}
html[lang] body .lbxf-close:hover{background:rgba(11,42,51,.05)}
@media (max-width:1024px){html[lang] body .lbxf-sum{grid-template-columns:1fr;gap:20px}html[lang] body .lbxf-grid{grid-template-columns:1fr;gap:24px}html[lang] body .lbxf-nav{position:static;flex-direction:row;flex-wrap:wrap;gap:6px}html[lang] body .lbxf-nav b{width:100%;margin-left:0}html[lang] body .lbxf-nav-a{background:#F2F7F7;padding:6px 10px}}
@media (max-width:760px){html[lang] body .lbxf{margin:0 8px}html[lang] body .lbxf-head{flex-wrap:wrap;padding:24px;gap:16px}html[lang] body .lbxf-ht{flex-basis:calc(100% - 60px)}html[lang] body .lbxf-title{font-size:18px}html[lang] body .lbxf-tog{width:100%;justify-content:space-between}html[lang] body .lbxf-sum{padding:0 24px 28px}html[lang] body .lbxf-grid,html[lang] body .lbxf-foot{margin:0 24px}html[lang] body .lbxf-sec--cols .lbxf-body ul{grid-template-columns:1fr}html[lang] body .lbxf-body{padding-left:0}html[lang] body .lbxf-nav{display:none}}
@media (prefers-reduced-motion:reduce){html[lang] body .lbxf-panel,html[lang] body .lbxf-tog-i{transition:none}}
'''

JS = r'''<script id="lbx-facts-js">(function(){
var box=document.querySelector('.lbxf');if(!box)return;
var head=box.querySelector('.lbxf-head'),lab=box.querySelector('.lbxf-tog-l'),panel=box.querySelector('.lbxf-panel');
function set(o,scroll){box.setAttribute('data-open',o?'1':'0');head.setAttribute('aria-expanded',o?'true':'false');lab.textContent=o?lab.getAttribute('data-open'):lab.getAttribute('data-closed');
 try{panel.inert=!o}catch(e){}
 if(!o&&scroll){var r=box.getBoundingClientRect();if(r.top<0)box.scrollIntoView({behavior:'smooth',block:'start'})}}
set(false);
head.addEventListener('click',function(){set(box.getAttribute('data-open')!=='1',true)});
box.querySelector('.lbxf-close').addEventListener('click',function(){set(false,true)});
var links=[].slice.call(box.querySelectorAll('.lbxf-nav-a'));
links.forEach(function(a){a.addEventListener('click',function(e){e.preventDefault();var t=document.getElementById(a.getAttribute('data-t'));if(t)t.scrollIntoView({behavior:'smooth',block:'start'})})});
if('IntersectionObserver' in window){var secs=[].slice.call(box.querySelectorAll('.lbxf-sec'));
 var io=new IntersectionObserver(function(es){es.forEach(function(en){if(en.isIntersecting){links.forEach(function(a){a.classList.toggle('on',a.getAttribute('data-t')===en.target.id)})}})},{rootMargin:'-20% 0px -70% 0px'});
 secs.forEach(function(s){io.observe(s)})}
})();</script>
'''

def apply(h):
    i = h.find('<footer class="f5">')
    if i < 0 or 'class="lbxf' in h:
        return h
    return h[:i] + markup() + h[i:]
