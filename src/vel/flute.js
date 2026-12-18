<script id="lbx-flute-js">/* LBX-FLUTE: fluted-glass header gradient (ported 1:1 from the "Website Rebuild – Hero Section" prototype) */
(function(){
function flute(cv){var ctx=cv.getContext('2d'),off=document.createElement('canvas'),o=off.getContext('2d'),dpr=Math.min(2,window.devicePixelRatio||1),W,H,S=Math.round(8*dpr),Q=2*dpr,pat,last=0,card=null;
  function size(){var r=cv.getBoundingClientRect();if(!r.width)return;W=cv.width=Math.round(r.width*dpr);H=cv.height=Math.round(r.height*dpr);off.width=Math.ceil(W/Q);off.height=Math.ceil(H/Q);
    var p=document.createElement('canvas');p.width=S;p.height=1;var pc=p.getContext('2d'),g=pc.createLinearGradient(0,0,S,0);
    g.addColorStop(0,'rgba(2,8,11,.97)');g.addColorStop(.05,'rgba(2,8,11,.25)');g.addColorStop(.09,'rgba(240,254,255,.6)');g.addColorStop(.14,'rgba(2,8,11,0)');g.addColorStop(.72,'rgba(2,8,11,.08)');g.addColorStop(.88,'rgba(2,8,11,.72)');g.addColorStop(1,'rgba(2,8,11,.97)');
    pc.fillStyle=g;pc.fillRect(0,0,S,1);pat=ctx.createPattern(p,'repeat');
    var a=cv.closest('section').querySelector('.hero-asset');if(a){var q=a.getBoundingClientRect();card={x0:(q.left-r.left)*dpr,x1:(q.right-r.left)*dpr,y0:(q.top-r.top)*dpr}}}
  function blob(x,y,r,c,a){var g=o.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,'rgba('+c+','+a+')');g.addColorStop(.35,'rgba('+c+','+(a*.55)+')');g.addColorStop(.75,'rgba('+c+','+(a*.12)+')');g.addColorStop(1,'rgba('+c+',0)');o.fillStyle=g;o.fillRect(x-r,y-r,r*2,r*2);}
  function rib(sx,sw,dx,dw,wv){var h=off.height,sy=Math.max(0,wv),sh=h-sy,dh=H*sh/h;ctx.drawImage(off,sx,sy,sw,sh,dx,0,dw,dh);if(dh<H)ctx.drawImage(off,sx,h-1,sw,1,dx,dh-1,dw,H-dh+1)}
  function draw(t){if(!W)return;var AMP=W/dpr<700?.12:.36;var w=off.width,h=off.height,k=t/1000,EXT=Math.max(0,cv.getBoundingClientRect().height-cv.parentElement.getBoundingClientRect().height),hh=h*(1-EXT/Math.max(1,cv.getBoundingClientRect().height));o.clearRect(0,0,w,h);o.globalCompositeOperation='lighter';
    var cx=w/2,u=Math.max(w,hh),br=.82+.18*Math.sin(k*1.4);
    blob(cx-w*.44+Math.sin(k*.6)*w*.06, hh*.78+Math.sin(k*.9)*hh*.06, u*.36,'53,194,214',.95*br);blob(cx-w*.43+Math.sin(k*.45)*w*.05, hh*.8+Math.sin(k*.7)*hh*.05, u*.13,'215,250,255',.7*br);
    blob(cx+w*.44+Math.cos(k*.5)*w*.06, hh*.76+Math.cos(k*.8)*hh*.06, u*.35,'40,190,210',.92*br);blob(cx+w*.43+Math.cos(k*.4)*w*.05, hh*.79+Math.cos(k*.65)*hh*.05, u*.12,'215,250,255',.65*br);
    blob(cx+Math.sin(k*.35)*w*.5, hh*.9+Math.sin(k*1.2+2)*hh*.04, u*.22,'150,241,254',.22);
    blob(cx-Math.cos(k*.42+1)*w*.46, hh*.92+Math.cos(k*1.05)*hh*.04, u*.26,'0,126,144',.42);
    o.globalCompositeOperation='source-over';
    ctx.clearRect(0,0,W,H);
    for(var x=0;x<W;x+=S){var c=(x+S/2)/Q,sw=S/Q*1.35,
      wav=(.5+.5*(Math.sin(x/W*5.2+k*.5)*.7+Math.sin(x/W*2.1-k*.32+1)*.3))*hh*AMP-hh*.05,
      a=.5+.5*(.5+.5*Math.sin(x/dpr*.012-k*2.4))*(.6+.4*Math.sin(x/dpr*.004+k*.9));
      ctx.globalAlpha=a;rib(c-sw/2,sw,x,S,wav);}
    ctx.globalAlpha=1;
    ctx.globalCompositeOperation='source-atop';ctx.fillStyle=pat;ctx.fillRect(0,0,W,H);
    // crisp bright hairline on each rib, following the light underneath
    ctx.globalCompositeOperation='lighter';
    for(x=0;x<W;x+=S){c=(x+S/2)/Q;wav=(.5+.5*(Math.sin(x/W*5.2+k*.5)*.7+Math.sin(x/W*2.1-k*.32+1)*.3))*hh*AMP-hh*.05;
      ctx.globalAlpha=.75;rib(c-.3,.6,x+Math.round(S*.12),Math.max(1,Math.round(dpr)),wav);}
    ctx.globalAlpha=.36;ctx.filter='blur('+(10*dpr)+'px)';ctx.drawImage(off,0,0,w,h,0,0,W,H);ctx.filter='none';ctx.globalAlpha=1;
    var ha=cv.closest('section').querySelector('.hero-asset');if(ha){var rr0=cv.getBoundingClientRect(),qq=ha.getBoundingClientRect();card={x0:(qq.left-rr0.left)*dpr,x1:(qq.right-rr0.left)*dpr,y0:(qq.top-rr0.top)*dpr,y1:(qq.bottom-rr0.top)*dpr}}
    if(cv.classList.contains('vx-sec')){var sc0=cv.closest('section'),els=sc0?[].slice.call(sc0.querySelectorAll('.csx-pane')):[];if(els.length){var r00=cv.getBoundingClientRect();ctx.globalCompositeOperation='destination-out';ctx.globalAlpha=1;ctx.fillStyle='#000';els.forEach(function(e){var q=e.getBoundingClientRect();if(!q.width)return;var rr=(parseFloat(getComputedStyle(e).borderTopLeftRadius)||0)*dpr,x=(q.left-r00.left)*dpr,y=(q.top-r00.top)*dpr,w=q.width*dpr,h=q.height*dpr;ctx.beginPath();if(ctx.roundRect)ctx.roundRect(x,y,w,h,rr);else ctx.rect(x,y,w,h);ctx.fill()});ctx.globalCompositeOperation='source-over'}}
    if(card&&cv.classList.contains('vx-sec')){ctx.globalCompositeOperation='destination-out';ctx.globalAlpha=1;ctx.fillStyle='#000';var rad=(parseFloat(getComputedStyle(ha).borderTopLeftRadius)||0)*dpr,cw=card.x1-card.x0;ctx.beginPath();if(ctx.roundRect)ctx.roundRect(card.x0,card.y0,cw,H-card.y0+2,[rad,rad,0,0]);else ctx.rect(card.x0,card.y0,cw,H-card.y0+2);ctx.fill();card=null}
    if(card&&card.x1-card.x0>120*dpr){ctx.globalCompositeOperation='destination-out';var f=48*dpr,X0=card.x0+1*dpr,X1=card.x1-1*dpr,L=X1-X0,g=ctx.createLinearGradient(X0,0,X1,0);
      g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(f/L,'#000');g.addColorStop(1-f/L,'#000');g.addColorStop(1,'rgba(0,0,0,0)');
      var CY=card.y0+(cv.classList.contains('vx-sec')?0:Math.min(60*dpr,(card.y1-card.y0)*.2)),SY=Math.max(CY,card.y1-Math.min(200*dpr,(card.y1-card.y0)*.45)),FH=Math.round(Math.min(520*dpr,(card.y1-card.y0)*1.2+120*dpr));ctx.fillStyle=g;ctx.fillRect(X0,CY,L,SY-CY);var oc=document.createElement('canvas');oc.width=Math.max(1,Math.round(L));oc.height=Math.max(1,FH);var ox=oc.getContext('2d');ox.fillStyle=g;ox.translate(-X0,0);ox.fillRect(X0,0,L,oc.height);ox.setTransform(1,0,0,1,0,0);ox.globalCompositeOperation='destination-in';var g2=ox.createLinearGradient(0,0,0,oc.height);g2.addColorStop(0,'#000');g2.addColorStop(1,'rgba(0,0,0,0)');ox.fillStyle=g2;ox.fillRect(0,0,oc.width,oc.height);ctx.globalCompositeOperation='destination-out';ctx.drawImage(oc,X0,SY);}
    ctx.globalCompositeOperation='source-over';}
  var inView=true;if(window.IntersectionObserver)new IntersectionObserver(function(es){inView=es[es.length-1].isIntersecting}).observe(cv.parentElement);
  function loop(t){if(inView&&cv.offsetParent!==null&&!document.hidden&&t-last>33){if(!W)size();draw(t);last=t}requestAnimationFrame(loop)}
  cv._size=function(){size();draw(performance.now())};
  size();draw(0);addEventListener('resize',cv._size);if(window.ResizeObserver){var rq=0,ro=new ResizeObserver(function(){if(rq)return;rq=requestAnimationFrame(function(){rq=0;cv._size()})});ro.observe(cv);var sec=cv.closest('section');if(sec){ro.observe(sec);var ha0=sec.querySelector('.hero-asset');if(ha0)ro.observe(ha0)}}addEventListener('load',cv._size);
  if(!matchMedia('(prefers-reduced-motion: reduce)').matches)requestAnimationFrame(loop)
}
function setBg(v){v=(v==='velaris')?'velaris':'fluted';document.documentElement.setAttribute('data-bg',v);try{localStorage.setItem('lbx-wf-bg',v)}catch(e){}document.querySelectorAll('.vx-c').forEach(function(c){c._size&&c._size()})}
function init(){var a=document.querySelector('.aurora.au-hero');if(!a||a.querySelector('.ds-bglayer'))return;
  var v='fluted';try{v=localStorage.getItem('lbx-wf-bg')||'fluted'}catch(e){}document.documentElement.setAttribute('data-bg',v==='velaris'?'velaris':'fluted');
  a.insertAdjacentHTML('beforeend','<i class="ds-dim" aria-hidden="true"></i><div class="ds-bglayer"><canvas class="vx-c vx-flute"></canvas></div>');
  flute(a.querySelector('.vx-flute'));
  ['.aurora.au-cs','.aurora.au-cta'].forEach(function(s){var b=document.querySelector(s);if(!b||b.querySelector('.ds-bglayer'))return;
    b.insertAdjacentHTML('beforeend','<div class="ds-bglayer ds-bg-sec"><canvas class="vx-c vx-flute vx-sec"></canvas></div>');flute(b.querySelector('.vx-flute'))})}
addEventListener('message',function(e){var d=e.data||{};if(d.bg)setBg(d.bg)});
if(document.readyState!=='loading')init();else document.addEventListener('DOMContentLoaded',init);
addEventListener('load',function(){document.querySelectorAll('.vx-c').forEach(function(c){c._size&&c._size()})});
})();</script>
