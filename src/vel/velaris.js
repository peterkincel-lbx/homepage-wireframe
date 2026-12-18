/* LBX-VELARIS: animated noise gradient behind the hero (adapted from the Velaris component) */
(function(){
  var PAL=window.__LBX_VEL_PAL||{bg:"#000000",colors:["#2DA1BA","#007E90","#004F5B","#000000"],speed:2.0,grain:0.3};
  function V(au,extra,topK,dk){if(!au)return;dk=dk||{anc:[-0.36,0.0,0.36,0.0],c:0.5};
  var cv=document.createElement('canvas');cv.className='lbx-velaris'+(extra?' '+extra:'');cv.setAttribute('aria-hidden','true');
  var gl=cv.getContext('webgl',{antialias:false,alpha:false,preserveDrawingBuffer:true});if(!gl)return;
  var VS='attribute vec2 position;varying vec2 vUv;void main(){vUv=position*0.5+0.5;gl_Position=vec4(position,0.0,1.0);}';
  var FS=['precision highp float;varying vec2 vUv;uniform vec2 u_resolution;uniform float u_time;uniform float u_grain;uniform vec3 u_colors[4];uniform vec3 u_bg;uniform vec2 u_side;uniform vec4 u_anc;uniform float u_edge;uniform float u_gs;uniform float u_top;uniform float u_amt;uniform float u_c;uniform float u_cmin;',
  'vec3 permute(vec3 x){return mod(((x*34.0)+1.0)*x,289.0);}',
  'float snoise(vec2 v){const vec4 C=vec4(0.211324865405187,0.366025403784439,-0.577350269189626,0.024390243902439);vec2 i=floor(v+dot(v,C.yy));vec2 x0=v-i+dot(i,C.xx);vec2 i1=(x0.x>x0.y)?vec2(1.0,0.0):vec2(0.0,1.0);vec4 x12=x0.xyxy+C.xxzz;x12.xy-=i1;i=mod(i,289.0);vec3 p=permute(permute(i.y+vec3(0.0,i1.y,1.0))+i.x+vec3(0.0,i1.x,1.0));vec3 m=max(0.5-vec3(dot(x0,x0),dot(x12.xy,x12.xy),dot(x12.zw,x12.zw)),0.0);m=m*m;m=m*m;vec3 x=2.0*fract(p*C.www)-1.0;vec3 h=abs(x)-0.5;vec3 ox=floor(x+0.5);vec3 a0=x-ox;m*=1.79284291400159-0.85373472095314*(a0*a0+h*h);vec3 g;g.x=a0.x*x0.x+h.x*x0.y;g.yz=a0.yz*x12.xz+h.yz*x12.yw;return 130.0*dot(m,g);}',
  'void main(){vec2 uv=vUv;float ratio=u_resolution.x/u_resolution.y;vec2 p=uv-0.5;p.x*=ratio;float t=u_time*0.1;',
  'float n1=snoise(p*0.4+vec2(t*0.2,-t*0.3));float n2=snoise(p*0.55+vec2(-t*0.15,t*0.25)+n1*0.25);float n3=snoise(p*0.75+vec2(t*0.1,-t*0.2)+n2*0.2);',
  'vec3 col=u_bg;float dist=length(p)*1.5;float vignette=1.0-smoothstep(0.3,1.2,dist);',
  'col=mix(col,u_colors[0],smoothstep(-0.2,0.5,n1)*0.85);col=mix(col,u_colors[1],smoothstep(-0.1,0.6,n2)*0.7);col=mix(col,u_colors[2],smoothstep(-0.3,0.4,n3)*0.6);col=mix(col,u_colors[3],smoothstep(0.0,0.7,n1*n2)*0.5);',
  'vec2 aL=vec2(u_anc.x*ratio,u_anc.y);vec2 aR=vec2(u_anc.z*ratio,u_anc.w);float glow=(smoothstep(0.75,0.0,length(p-aL)*u_gs)+smoothstep(0.75,0.0,length(p-aR)*u_gs))*0.22;col+=u_colors[1]*glow;','float side=smoothstep(u_side.x,u_side.y,abs(uv.x-u_c));col=mix(col*u_cmin,col,side);col*=1.0-smoothstep(0.40,0.5,abs(uv.x-0.5))*0.55*u_edge;col*=1.0-u_top*smoothstep(0.78,0.97,uv.y);col=mix(u_bg,col,u_amt);',
  'float grain=fract(sin(dot(uv,vec2(12.9898,78.233)))*43758.5453+u_time);col+=(grain-0.5)*u_grain*0.1;gl_FragColor=vec4(col,1.0);}'].join('\n');
  function sh(t,s){var o=gl.createShader(t);gl.shaderSource(o,s);gl.compileShader(o);return gl.getShaderParameter(o,gl.COMPILE_STATUS)?o:null}
  var vs=sh(gl.VERTEX_SHADER,VS),fs=sh(gl.FRAGMENT_SHADER,FS);if(!vs||!fs)return;
  var pr=gl.createProgram();gl.attachShader(pr,vs);gl.attachShader(pr,fs);gl.linkProgram(pr);if(!gl.getProgramParameter(pr,gl.LINK_STATUS))return;gl.useProgram(pr);
  var bf=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,bf);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,1,-1,-1,1,1,1]),gl.STATIC_DRAW);
  var ps=gl.getAttribLocation(pr,'position');gl.enableVertexAttribArray(ps);gl.vertexAttribPointer(ps,2,gl.FLOAT,false,0,0);
  function rgb(h){h=h.replace('#','');return [parseInt(h.slice(0,2),16)/255,parseInt(h.slice(2,4),16)/255,parseInt(h.slice(4,6),16)/255]}
  var L={res:gl.getUniformLocation(pr,'u_resolution'),time:gl.getUniformLocation(pr,'u_time'),grain:gl.getUniformLocation(pr,'u_grain'),colors:gl.getUniformLocation(pr,'u_colors'),bg:gl.getUniformLocation(pr,'u_bg'),side:gl.getUniformLocation(pr,'u_side'),cmin:gl.getUniformLocation(pr,'u_cmin'),anc:gl.getUniformLocation(pr,'u_anc'),edge:gl.getUniformLocation(pr,'u_edge'),gs:gl.getUniformLocation(pr,'u_gs'),top:gl.getUniformLocation(pr,'u_top'),amt:gl.getUniformLocation(pr,'u_amt'),c:gl.getUniformLocation(pr,'u_c')};
  var bg=rgb(PAL.bg),cols=new Float32Array([].concat.apply([],PAL.colors.slice(0,4).map(rgb)));
  au.insertBefore(cv,au.firstChild);au.classList.add('has-velaris');
  function resize(){var d=Math.min(window.devicePixelRatio||1,1.5);cv.width=Math.max(1,Math.round(cv.clientWidth*d));cv.height=Math.max(1,Math.round(cv.clientHeight*d));gl.viewport(0,0,cv.width,cv.height)}
  resize();if(window.ResizeObserver){var ro=new ResizeObserver(resize);ro.observe(au);ro.observe(cv)}else addEventListener('resize',resize);
  function draw(t){gl.uniform2f(L.res,cv.width,cv.height);gl.uniform1f(L.time,t*0.001*PAL.speed);gl.uniform1f(L.grain,PAL.grain);gl.uniform3f(L.bg,bg[0],bg[1],bg[2]);gl.uniform3fv(L.colors,cols);var mob=cv.clientWidth<760;if(mob){gl.uniform1f(L.c,0.5);if(topK){gl.uniform2f(L.side,0.06,0.42)}else{gl.uniform2f(L.side,-1.0,-0.5)}gl.uniform4f(L.anc,-0.42,0.06,0.48,-0.16);gl.uniform1f(L.edge,0.0);gl.uniform1f(L.gs,1.05);gl.uniform1f(L.top,0.45*topK);if(topK){gl.uniform1f(L.amt,0.36);gl.uniform1f(L.cmin,0.45)}else{gl.uniform1f(L.amt,0.62);gl.uniform1f(L.cmin,0.12)}}else{var sd=dk.side||PAL.side||[0.16,0.44];gl.uniform2f(L.side,sd[0],sd[1]);gl.uniform4f(L.anc,dk.anc[0],dk.anc[1],dk.anc[2],dk.anc[3]);gl.uniform1f(L.c,dk.c);gl.uniform1f(L.edge,dk.edge==null?1.0:dk.edge);gl.uniform1f(L.gs,1.5);gl.uniform1f(L.top,0.6*topK);gl.uniform1f(L.amt,1.0);gl.uniform1f(L.cmin,0.12)}gl.drawArrays(gl.TRIANGLE_STRIP,0,4)}
  var still=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches,vis=true,raf=0;
  function loop(t){draw(t);raf=vis&&!still?requestAnimationFrame(loop):0}
  if(window.IntersectionObserver)new IntersectionObserver(function(es){vis=es[0].isIntersecting;if(vis&&!raf&&!still)raf=requestAnimationFrame(loop)}).observe(au);
  raf=requestAnimationFrame(loop);
  }
  V(document.querySelector('.aurora.au-hero'),'',1);
  V(document.querySelector('.aurora.au-cs'),'lbx-velaris--cs',0,{anc:[0.08,0.06,0.42,-0.08],c:0.2});
  V(document.querySelector('.aurora.au-cta'),'lbx-velaris--cta',0,{anc:[-0.36,0.18,0.36,0.18],c:0.5});
})();
;(function(){var a=document.querySelector('.hero-asset.hv-video'),p=a&&a.querySelector('.hv-play');if(!p)return;var w=a.parentElement;w.classList.add('lbx-playwrap');w.appendChild(p)})();

;(function(){var w=document.querySelector('.lbx-playwrap'),a=w&&w.querySelector('.hero-asset');if(!w||!a)return;
var NS='http://www.w3.org/2000/svg',svg=document.createElementNS(NS,'svg');svg.setAttribute('class','lbx-circuit');svg.setAttribute('aria-hidden','true');
function mk(t,at,par){var e=document.createElementNS(NS,t);for(var k in at)e.setAttribute(k,at[k]);(par||svg).appendChild(e);return e}
var defs=mk('defs',{}),rg=mk('radialGradient',{id:'lbxPulseG'},defs);
[[0,1],[.35,.75],[.65,.32],[1,0]].forEach(function(s){mk('stop',{offset:s[0],'stop-color':'#fff','stop-opacity':s[1]},rg)});
var L1=mk('path',{'class':'lc-line'}),L2=mk('path',{'class':'lc-line'});
var still=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
/* each pulse: a soft radial spot moving along the line, used as a mask over a brighter copy of the line */
var SPEC=[[12,0,.04,.62],[14.6,2.9,.12,.78],[12,7,.22,.86],[14.6,10.7,.02,.55]],PU=[];
if(!still)SPEC.forEach(function(s,n){var id='lbxPulseM'+n,m=mk('mask',{id:id,maskUnits:'userSpaceOnUse',x:-200,y:-200,width:6000,height:6000},defs);
 var c=mk('circle',{r:95,cx:0,cy:0,fill:'url(#lbxPulseG)',opacity:0},m);
 var mo=mk('animateMotion',{dur:s[0]+'s',begin:s[1]+'s',repeatCount:'indefinite',calcMode:'spline',keyPoints:s[2]+';'+s[3]+';'+s[3],keyTimes:'0;0.88;1',keySplines:'.4 0 .6 1;0 0 1 1'},c);
 mk('animate',{attributeName:'opacity',dur:s[0]+'s',begin:s[1]+'s',repeatCount:'indefinite',values:'0;1;1;0;0',keyTimes:'0;0.3;0.52;0.86;1',calcMode:'spline',keySplines:'.4 0 .6 1;0 0 1 1;.4 0 .6 1;0 0 1 1'},c);
 var bright=mk('path',{'class':'lc-glow',mask:'url(#'+id+')'});PU.push({mo:mo,p:bright,side:n%2})});
w.insertBefore(svg,w.firstChild);
function draw(){var wr=w.getBoundingClientRect(),ar=a.getBoundingClientRect();if(!ar.width)return;var g=28,o=4,x0=ar.left-wr.left-g+o,x1=ar.right-wr.left+g+o,y0=ar.top-wr.top-g+o,y1=ar.bottom-wr.top+g+o,cx=(ar.left+ar.right)/2-wr.left+o,r=28;
 var ct=ar.top-wr.top+o,H=ar.height,q=function(v){return Math.round(ct+H*v)+'px'},m='linear-gradient(180deg,#000 0px,#000 '+q(.22)+',rgba(0,0,0,.72) '+q(.45)+',rgba(0,0,0,.38) '+q(.68)+',rgba(0,0,0,.12) '+q(.88)+',transparent '+q(1)+')';svg.style.webkitMaskImage=m;svg.style.maskImage=m;
 var left='M'+cx+' '+y0+'H'+(x0+r)+'Q'+x0+' '+y0+' '+x0+' '+(y0+r)+'V'+(y1-r)+'Q'+x0+' '+y1+' '+(x0+r)+' '+y1+'H'+cx;
 var right='M'+cx+' '+y0+'H'+(x1-r)+'Q'+x1+' '+y0+' '+x1+' '+(y0+r)+'V'+(y1-r)+'Q'+x1+' '+y1+' '+(x1-r)+' '+y1+'H'+cx;
 L1.setAttribute('d',left);L2.setAttribute('d',right);PU.forEach(function(u){var d=u.side?right:left;u.p.setAttribute('d',d);u.mo.setAttribute('path',d)})}
draw();if('ResizeObserver' in window)new ResizeObserver(draw).observe(w);window.addEventListener('resize',draw)})();
;
(function(){var a=document.querySelector('.hero-asset.hv-video');if(!a||a.querySelector('.ds-lb'))return;
a.insertAdjacentHTML('beforeend','<svg class="ds-lb" viewBox="0 0 44 44" aria-hidden="true"><path class="lb-s" fill="#35C2D6" d="M41.0225 0C42.6666 0 43.999 1.3384 43.999 2.98926V41.0107C43.999 42.6616 42.6666 44 41.0225 44H2.97656C1.33262 43.9998 0 42.6615 0 41.0107V2.98926C0 1.33853 1.33262 0.000216688 2.97656 0H41.0225Z"/><path class="lb-c" fill="#fff" d="M7.6101 15.5246C7.47046 15.3849 7.47046 15.1987 7.6101 15.059L12.0942 10.5891C12.2338 10.4495 12.42 10.4495 12.5597 10.5891L23.8242 21.8569C23.9173 21.95 24.0104 21.95 24.1035 21.8569L30.5426 15.416C30.6822 15.2763 30.8684 15.2763 31.008 15.416L34.918 19.3271C35.0577 19.4668 35.0577 19.653 34.918 19.7927L23.638 31.076C23.4984 31.2157 23.3122 31.2157 23.1725 31.076L7.6101 15.5246Z"/></svg>')})();
