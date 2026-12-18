CSS='''
/* ===== presentation mode (as in the Shortlist prototype) ===== */
.pbtn{display:none;position:fixed;right:18px;bottom:18px;z-index:12;width:48px;height:48px;border:0;border-radius:50%;padding:0;cursor:pointer;place-items:center;background:linear-gradient(115deg,#96F1FE 0%,#5DD3E3 45%,#35C2D6 100%);color:#06141A;box-shadow:0 10px 28px -6px rgba(6,20,26,.55);opacity:1;transition:transform .2s,box-shadow .2s,filter .2s}
.pbtn:hover,.pbtn:focus-visible{transform:scale(1.06);filter:brightness(1.06)}
.pbtn:focus-visible{outline:2px solid #96F1FE;outline-offset:2px}
.pbtn svg{width:20px;height:20px;display:block}
.pbtn .i-x{display:none}
html.pres .pbtn{display:grid}
html.pres.dock-open .pbtn{opacity:1;background:#06141A;color:#96F1FE;box-shadow:inset 0 0 0 1.5px rgba(150,241,254,.55),0 10px 28px -6px rgba(6,20,26,.55)}
html.pres.dock-open .pbtn .i-x{display:block}
html.pres.dock-open .pbtn .i-s{display:none}
html.pres .stage{inset:0 !important;padding:0 !important;gap:0}
html.pres .desk{border-radius:0 !important;box-shadow:none !important}
html.pres .dock{opacity:0;pointer-events:none;transform:translate(-50%,8px);transition:opacity .2s,transform .2s;bottom:14px}
html.pres.dock-open .dock{opacity:1;pointer-events:auto;transform:translateX(-50%)}
html.pres.small .stage{inset:0 !important;padding:0 !important}
html.pres.small .desk,html.pres.small .phone,html.pres.small .phone .screen{border-radius:0 !important}
html.pres #vwGrp,html.pres #vwGrp + .sep{display:none !important}
html.pres[data-view="mobile"]:not(.small) .stage{padding:20px !important}
'''
BTN='<button class="pbtn" id="pbtn" type="button" aria-label="Show controls" aria-expanded="false" aria-controls="dock"><svg class="i-s" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M4 7h10M18 7h2M4 17h4M12 17h8"/><circle cx="16" cy="7" r="2"/><circle cx="10" cy="17" r="2"/></svg><svg class="i-x" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg></button>\n'
GRP='<div class="grp" id="bgGrp"><span>gradients</span><div class="seg"><button type="button" data-hbg="fluted" aria-pressed="true">Fluted</button><button type="button" data-hbg="velaris" aria-pressed="false">Velaris</button></div></div>\n  <span class="sep" aria-hidden="true"></span>\n  '
JS='''<script>
(function(){var d=document.documentElement,b=document.getElementById('pbtn');if(!b)return;
function open(o){d.classList.toggle('dock-open',o);b.setAttribute('aria-expanded',String(o));b.setAttribute('aria-label',o?'Hide controls':'Show controls')}
function setPres(on){d.classList.toggle('pres',on);try{localStorage.setItem('lbx-wf-pres',on?'1':'0')}catch(e){}document.querySelectorAll('button[data-pres]').forEach(function(x){x.setAttribute('aria-pressed',String((x.dataset.pres==='on')===on))});open(true);window.dispatchEvent(new Event('resize'))}
document.querySelectorAll('button[data-pres]').forEach(function(x){x.addEventListener('click',function(){setPres(x.dataset.pres==='on')})});
b.addEventListener('click',function(){open(!d.classList.contains('dock-open'))});
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&d.classList.contains('dock-open'))open(false)});
document.addEventListener('fullscreenchange',function(){window.dispatchEvent(new Event('resize'))});
if(window.ResizeObserver){var t;new ResizeObserver(function(){clearTimeout(t);t=setTimeout(function(){window.dispatchEvent(new Event('resize'))},16)}).observe(d)}
var on=true;setPres(on);
function frames(){return [].slice.call(document.querySelectorAll('iframe'))}
function setBg(v){v=v==='velaris'?'velaris':'fluted';try{localStorage.setItem('lbx-wf-bg',v)}catch(e){}document.querySelectorAll('button[data-hbg]').forEach(function(x){x.setAttribute('aria-pressed',String(x.dataset.hbg===v))});frames().forEach(function(f){try{f.contentWindow.postMessage({bg:v},'*')}catch(e){}})}
document.querySelectorAll('button[data-hbg]').forEach(function(x){x.addEventListener('click',function(){setBg(x.dataset.hbg)})});
var bg='fluted';try{bg=localStorage.getItem('lbx-wf-bg')||'fluted'}catch(e){}setBg(bg);frames().forEach(function(f){f.addEventListener('load',function(){setBg(bg=(function(){try{return localStorage.getItem('lbx-wf-bg')||'fluted'}catch(e){return 'fluted'}})())})})})();
</script>
'''
def patch(sh):
    def rep(a,b,n=1):
        nonlocal sh
        assert sh.count(a)>=1,a[:60]
        sh=sh.replace(a,b,n)
    rep('</style>\n</head>',CSS+'</style>\n</head>')
    import re as _re
    _m=_re.search(r'<div class="grp" id="modeGrp">.*?</div></div>\n  <span class="sep" aria-hidden="true"></span>\n  ',sh,_re.S)
    if _m: sh=sh.replace(_m.group(0),'',1)
    rep('<div class="dock" role="toolbar" aria-label="Preview controls">',BTN+'<div class="dock" role="toolbar" aria-label="Preview controls" id="dock">\n  '+GRP)
    # layout: full width when presenting; no frame margins on phones when presenting
    rep("var W=document.documentElement.clientWidth-16,H=window.innerHeight-16-78;","var P=document.documentElement.classList.contains('pres'),W=document.documentElement.clientWidth-(P?0:16),H=window.innerHeight-(P?0:16+78);")
    rep("var full=document.documentElement.getAttribute('data-vw')==='full',","var full=document.documentElement.getAttribute('data-vw')==='full'||document.documentElement.classList.contains('pres'),")
    i=sh.rindex('</body>'); sh=sh[:i]+JS+sh[i:]
    return sh
