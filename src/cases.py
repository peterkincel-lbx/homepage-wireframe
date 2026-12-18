import base64, logos
SK=base64.b64encode(open('/home/claude/work/vel/skoda.webp','rb').read()).decode()
TS=base64.b64encode(open('/home/claude/work/vel/teamsports.webp','rb').read()).decode()
DM=base64.b64encode(open('/home/claude/work/vel/drmax.webp','rb').read()).decode()
KK=base64.b64encode(open('/home/claude/work/vel/kik.webp','rb').read()).decode()
O2=base64.b64encode(open('/home/claude/work/vel/o2.webp','rb').read()).decode()
NT=base64.b64encode(open('/home/claude/work/vel/notino.webp','rb').read()).decode()
NS=base64.b64encode(open('/home/claude/work/vel/nespresso.webp','rb').read()).decode()
CHEV='<svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg>'
PH='<span class="lbx-case-ph"><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="4" width="18" height="16" rx="2"/><circle cx="9" cy="9.5" r="1.8"/><path d="M21 16l-5.5-5.5L5 20"/></svg>Asset · client photo</span>'
C=[('skoda','Škoda','+19%','Search conversion rate',True),
   ('o2','O2','49%','Autocomplete click-through rate',True),
   ('teamsports','11teamsports','+38%','Average cart value from search',True),
   ('kik','KiK','+27%','Direct conversion rate from search',True),
   ('nespresso','Nespresso','+6%','Search conversion rate',True),
   ('notino','Notino','+2%','Conversion over Google’s search',True),
   ('drmax','Dr. Max','30%','Search conversion rate',True)]
def logo(k,name):
    if not k: return '<p class="lbx-case-logo lbx-case-logo--text">%s</p>'%name
    return '<img class="lbx-case-logo" draggable="false" src="data:image/svg+xml;base64,%s" alt="%s">'%(base64.b64encode(logos.svg(k).encode()).decode(),name)
def card(k,name,num,txt,photo):
    cls='lbx-case'+(' lbx-case--photo lbx-case--%s'%k if photo else '')
    return ('<article class="%s">%s%s<p class="lbx-case-num">%s</p><p class="lbx-case-txt">%s</p><a class="lbx-case-link" href="#">Read case study %s</a></article>'
            %(cls,logo(k,name),'' if photo else PH,num,txt,CHEV))
def apply(h):
    a='<div class="csx csz" data-reveal>'; i=h.find(a); assert i>0
    j=h.find('\n      <div class="csx-more',i); assert j>0
    new='<div class="lbx-cases-wrap" data-reveal><div class="lbx-cases">'+''.join(card(*c) for c in C)+'</div>'
    return h[:i]+new+h[j:]
CSS='''/* case studies as photo cards, like the LBX homepage */
html[lang] body .lbx-cases-wrap{--cw:min(1176px,calc(100vw - 48px));margin-top:48px}
html[lang] body .lbx-cases{display:flex;gap:24px;padding-block:14px;margin-inline:calc((100vw - 100%) / -2);overflow-x:auto;scrollbar-width:none}
html[lang] body .lbx-cases::-webkit-scrollbar{display:none}
html[lang] body .lbx-case{position:relative;isolation:isolate;flex:0 0 calc((var(--cw) - 48px) / 3);display:flex;flex-direction:column;align-items:flex-start;aspect-ratio:1/1;padding:36px 36px 34px;border-radius:16px;overflow:hidden;background-color:#06141A;transition:transform .45s cubic-bezier(.2,.8,.3,1)}
html[lang] body .lbx-case::before,html[lang] body .lbx-case::after{content:"";position:absolute;inset:0;z-index:-1;pointer-events:none}
html[lang] body .lbx-case::before{background:radial-gradient(600px 320px at 50% 0%,rgba(53,194,214,.16),rgba(53,194,214,0) 70%),radial-gradient(rgba(124,218,231,.14) .75px,transparent 1.05px) 0 0/auto,12px 12px;background-size:auto,12px 12px;transition:transform .6s cubic-bezier(.2,.8,.3,1)}
html[lang] body .lbx-case--photo::before{background:var(--photo) center/cover no-repeat}
html[lang] body .lbx-case--skoda{--photo:url(data:image/webp;base64,'''+SK+''')}
html[lang] body .lbx-case--teamsports{--photo:url(data:image/webp;base64,'''+TS+''')}
html[lang] body .lbx-case--drmax{--photo:url(data:image/webp;base64,'''+DM+''')}
html[lang] body .lbx-case--kik{--photo:url(data:image/webp;base64,'''+KK+''')}
html[lang] body .lbx-case--nespresso{--photo:url(data:image/webp;base64,'''+NS+''')}
html[lang] body .lbx-case--o2{--photo:url(data:image/webp;base64,'''+O2+''')}
html[lang] body .lbx-case--notino{--photo:url(data:image/webp;base64,'''+NT+''')}
html[lang] body .lbx-case::after{background:linear-gradient(180deg,rgba(6,20,26,.62) 0%,rgba(6,20,26,.3) 28%,rgba(6,20,26,.5) 50%,rgba(6,20,26,.86) 74%,rgba(6,20,26,.94) 100%)}
html[lang] body .lbx-case:not(.lbx-case--photo)::after{background:none;box-shadow:inset 0 0 0 1px rgba(124,218,231,.10);border-radius:inherit}
html[lang] body .lbx-case:hover{transform:scale(1.03)}
html[lang] body .lbx-case--photo{background-color:transparent;clip-path:inset(0 round 16px);-webkit-mask-image:-webkit-radial-gradient(white,black);backface-visibility:hidden;will-change:transform}
html[lang] body .lbx-case--photo::before,html[lang] body .lbx-case--photo::after{inset:-2px}
html[lang] body .lbx-case:hover::before{transform:scale(1.08)}
html[lang] body .lbx-case-logo{display:block;height:32px;width:auto;max-width:140px;margin:0;object-fit:contain;object-position:left center}
html[lang] body .lbx-case-logo--text{display:flex;align-items:center;font-size:20px;font-weight:700;color:#FFFFFF;letter-spacing:-.01em}
html[lang] body .lbx-case-ph{position:absolute;left:50%;top:30%;transform:translate(-50%,-50%);display:flex;flex-direction:column;align-items:center;gap:10px;font-size:12px;font-weight:500;color:#7F98A3;white-space:nowrap}
html[lang] body .lbx-case-num{margin:auto 0 0;padding-top:40px;font-size:64px;line-height:1;font-weight:700;letter-spacing:-.03em;color:#FFFFFF}
html[lang] body .lbx-case-txt{margin:12px 0 0;font-size:16px;line-height:1.5;color:#C3CED6}
html[lang] body .lbx-case-link{display:inline-flex;align-items:center;gap:4px;margin-top:24px;font-size:15px;font-weight:600;color:#4FD0E2;transition:color .15s,gap .15s}
html[lang] body .lbx-case-link:hover{color:#7FE3EE;gap:7px}
@media (max-width:1024px){html[lang] body .lbx-case{flex-basis:calc((var(--cw) - 24px) / 2)}}
@media (max-width:760px){html[lang] body .lbx-cases-wrap{margin-top:28px}html[lang] body .lbx-cases{gap:16px}html[lang] body .lbx-case{flex-basis:calc(var(--cw) - 48px);padding:28px}html[lang] body .lbx-case-num{font-size:52px}html[lang] body .lbx-case-ph{display:none}}
'''
CSS+="""html[lang] body .lbx-cases{cursor:grab;-webkit-user-select:none;user-select:none}
html[lang] body .lbx-cases.is-drag{cursor:grabbing}
html[lang] body .lbx-cases.is-drag .lbx-case-link{pointer-events:none}
html[lang] body .lbx-cases-wrap .csx-pg{display:flex !important;justify-content:center;align-items:center;gap:8px;margin-top:28px}
html[lang] body .lbx-cases-wrap .csx-pg button{all:unset;cursor:pointer;width:8px;height:8px;border-radius:4px;background:rgba(124,218,231,0.22);transition:width .3s,background .3s}
html[lang] body .lbx-cases-wrap .csx-pg button:hover{background:rgba(229,239,242,.45)}
html[lang] body .lbx-cases-wrap .csx-pg button.on{width:32px;background:#FFFFFF}
html[lang] body .lbx-cases-wrap .csx-pg button:focus-visible{outline:2px solid #4FD0E2;outline-offset:3px}
"""
JS='''<script>
(function(){var t=document.querySelector('.lbx-cases');if(!t)return;var cards=[].slice.call(t.children),N=cards.length;if(!N)return;
for(var c=0;c<2;c++)cards.forEach(function(x){var k=x.cloneNode(true);k.setAttribute('aria-hidden','true');[].forEach.call(k.querySelectorAll('a'),function(a){a.tabIndex=-1});t.appendChild(k)});
var pg=document.createElement('div');pg.className='csx-pg';pg.setAttribute('role','group');pg.setAttribute('aria-label','Case studies');t.parentNode.insertBefore(pg,t.nextSibling);
cards.forEach(function(x,i){var l=x.querySelector('.lbx-case-logo'),b=document.createElement('button');b.type='button';b.setAttribute('aria-label','Show case study: '+(l?(l.alt||l.textContent):i+1));b.addEventListener('click',function(){go(i)});pg.appendChild(b)});
var dots=[].slice.call(pg.children);
function gap(){return parseFloat(getComputedStyle(t).columnGap)||24}
function step(){return cards[0].getBoundingClientRect().width+gap()}
function L(){return step()*N}
var speed=30,cur=speed,pos=0,last=0,vis=false,hov=false,focus=false,drag=null,moved=false,jump=null,
    still=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
function wrap(){var l=L(),d=0;if(pos>=l)d=-l;else if(pos<0)d=l;if(d){pos+=d;if(jump!==null)jump+=d;if(drag)drag.p+=d}}
function go(i){var s=step(),l=L(),p=((pos%l)+l)%l,tg=pos-p+i*s;if(tg-pos<-l/2)tg+=l;if(tg-pos>l/2)tg-=l;jump=tg}
function draw(){var k=((Math.round(pos/step())%N)+N)%N;dots.forEach(function(d,i){d.classList.toggle('on',i===k)})}
function tick(n){var dt=last?Math.min(.064,(n-last)/1000):0;last=n;
  if(!drag){if(jump===null&&Math.abs(t.scrollLeft-pos)>2)pos=t.scrollLeft;
    if(jump!==null){var d=jump-pos;pos+=d*Math.min(1,dt*6);if(Math.abs(d)<1){pos=jump;jump=null}}
    else if(vis&&!still&&!focus){var tg=hov?speed*.6:speed;cur+=(tg-cur)*Math.min(1,dt*1.6);pos+=cur*dt}
    wrap();t.scrollLeft=pos}
  draw();requestAnimationFrame(tick)}
t.addEventListener('mouseenter',function(){hov=true});t.addEventListener('mouseleave',function(){hov=false});
t.addEventListener('focusin',function(){focus=true});t.addEventListener('focusout',function(){focus=false});
t.addEventListener('pointerdown',function(e){if(e.pointerType==='touch'||e.button!==0)return;drag={x:e.clientX,p:pos,id:e.pointerId};moved=false;jump=null});
window.addEventListener('pointermove',function(e){if(!drag)return;var dx=e.clientX-drag.x;
  if(!moved&&Math.abs(dx)>4){moved=true;t.classList.add('is-drag');try{t.setPointerCapture(drag.id)}catch(x){}}
  if(moved){pos=drag.p-dx;wrap();t.scrollLeft=pos;e.preventDefault()}});
function end(){if(!drag)return;drag=null;t.classList.remove('is-drag')}
window.addEventListener('pointerup',end);window.addEventListener('pointercancel',end);
t.addEventListener('click',function(e){if(moved){e.preventDefault();e.stopPropagation();moved=false}},true);
t.addEventListener('dragstart',function(e){e.preventDefault()});
if(window.IntersectionObserver)new IntersectionObserver(function(e){vis=e[0].isIntersecting}).observe(t);else vis=true;
requestAnimationFrame(tick)})();
</script>
'''
