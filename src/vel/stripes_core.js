/* LBX-STRIPES (V2): animated striped glow, rising from below (inspired by the Verity template) */
(function(){
  var NOISE='vec3 permute(vec3 x){return mod(((x*34.0)+1.0)*x,289.0);}float snoise(vec2 v){const vec4 C=vec4(0.211324865405187,0.366025403784439,-0.577350269189626,0.024390243902439);vec2 i=floor(v+dot(v,C.yy));vec2 x0=v-i+dot(i,C.xx);vec2 i1=(x0.x>x0.y)?vec2(1.0,0.0):vec2(0.0,1.0);vec4 x12=x0.xyxy+C.xxzz;x12.xy-=i1;i=mod(i,289.0);vec3 p=permute(permute(i.y+vec3(0.0,i1.y,1.0))+i.x+vec3(0.0,i1.x,1.0));vec3 m=max(0.5-vec3(dot(x0,x0),dot(x12.xy,x12.xy),dot(x12.zw,x12.zw)),0.0);m=m*m;m=m*m;vec3 x=2.0*fract(p*C.www)-1.0;vec3 h=abs(x)-0.5;vec3 ox=floor(x+0.5);vec3 a0=x-ox;m*=1.79284291400159-0.85373472095314*(a0*a0+h*h);vec3 g;g.x=a0.x*x0.x+h.x*x0.y;g.yz=a0.yz*x12.xz+h.yz*x12.yw;return 130.0*dot(m,g);}';
  var VS='attribute vec2 position;varying vec2 vUv;void main(){vUv=position*0.5+0.5;gl_Position=vec4(position,0.0,1.0);}';
  var FS=['precision highp float;varying vec2 vUv;uniform vec2 u_res;uniform float u_time;uniform vec4 u_cfg;uniform float u_bar;uniform float u_amt;uniform vec3 u_bg;',NOISE,
  'void main(){vec2 uv=vUv;float t=u_time;',
  /* bars: each bar has a flat top and a soft highlight down its middle */
  'float per=u_bar;float idx=floor(gl_FragCoord.x/per);float f=fract(gl_FragCoord.x/per);',
  'float prof=smoothstep(0.0,0.45,f)*smoothstep(1.0,0.62,f);',
  'float cx=(idx*per+per*0.5)/u_res.x;',
  /* height of the glow for this bar: slow waves, larger near the focus */
  'float n=snoise(vec2(cx*1.4+t*0.05,t*0.035))*0.62+snoise(vec2(cx*3.6-t*0.08,t*0.05+3.7))*0.28+snoise(vec2(cx*9.0+t*0.12,t*0.09+7.1))*0.10;',
  'float env=exp(-pow((cx-u_cfg.x)/u_cfg.w,2.0));',
  'float h=(u_cfg.y+u_cfg.z*n)*(0.30+0.70*env);',
  'float d=h-uv.y;',
  'float inside=smoothstep(-0.015,0.12,d);',
  'float top=exp(-max(d,0.0)*2.6);',
  'float body=inside*(0.40+0.60*top)*(0.55+0.45*env);',
  /* soft unstriped light just above the edge */
  'float halo=exp(-abs(d+0.02)*9.0)*0.22*env;',
  'vec3 deep=vec3(0.0,0.30,0.36);vec3 cyan=vec3(0.16,0.80,0.92);vec3 hi=vec3(0.60,0.97,1.0);',
  'vec3 col=mix(deep,cyan,top);col=mix(col,hi,pow(top,5.0)*0.45);',
  'vec3 o=u_bg+(col*body*(0.06+1.10*prof)+cyan*halo)*u_amt;',
  'float grain=fract(sin(dot(uv*u_res,vec2(12.9898,78.233)))*43758.5453+t);o+=(grain-0.5)*0.018;',
  'gl_FragColor=vec4(o,1.0);}'].join('\n');
  function S(au,extra,dk,mb){if(!au)return;
  var cv=document.createElement('canvas');cv.className='lbx-velaris lbx-stripes'+(extra?' '+extra:'');cv.setAttribute('aria-hidden','true');
  var gl=cv.getContext('webgl',{antialias:false,alpha:false,preserveDrawingBuffer:true});if(!gl)return;
  function sh(t,s){var o=gl.createShader(t);gl.shaderSource(o,s);gl.compileShader(o);return gl.getShaderParameter(o,gl.COMPILE_STATUS)?o:null}
  var vs=sh(gl.VERTEX_SHADER,VS),fs=sh(gl.FRAGMENT_SHADER,FS);if(!vs||!fs)return;
  var pr=gl.createProgram();gl.attachShader(pr,vs);gl.attachShader(pr,fs);gl.linkProgram(pr);if(!gl.getProgramParameter(pr,gl.LINK_STATUS))return;gl.useProgram(pr);
  var bf=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,bf);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,1,-1,-1,1,1,1]),gl.STATIC_DRAW);
  var ps=gl.getAttribLocation(pr,'position');gl.enableVertexAttribArray(ps);gl.vertexAttribPointer(ps,2,gl.FLOAT,false,0,0);
  var L={res:gl.getUniformLocation(pr,'u_res'),time:gl.getUniformLocation(pr,'u_time'),cfg:gl.getUniformLocation(pr,'u_cfg'),bar:gl.getUniformLocation(pr,'u_bar'),amt:gl.getUniformLocation(pr,'u_amt'),bg:gl.getUniformLocation(pr,'u_bg')};
  var host=au.parentElement,bg=[0.024,0.078,0.102];
  function readBg(){var e=host,c;while(e&&e!==document.documentElement){c=getComputedStyle(e).backgroundColor;var m=c.match(/rgba?\(([\d.]+),\s*([\d.]+),\s*([\d.]+)(?:,\s*([\d.]+))?/);if(m&&(m[4]===undefined||+m[4]>0.5)){bg=[m[1]/255,m[2]/255,m[3]/255];return}e=e.parentElement}}
  readBg();
  au.insertBefore(cv,au.firstChild);au.classList.add('has-velaris');
  var dpr=1;function resize(){dpr=Math.min(window.devicePixelRatio||1,1.5);cv.width=Math.max(1,Math.round(cv.clientWidth*dpr));cv.height=Math.max(1,Math.round(cv.clientHeight*dpr));gl.viewport(0,0,cv.width,cv.height)}
  resize();if(window.ResizeObserver)new ResizeObserver(resize).observe(au);else addEventListener('resize',resize);
  function draw(ms){var mob=cv.clientWidth<760,c=mob?mb:dk;gl.uniform2f(L.res,cv.width,cv.height);gl.uniform1f(L.time,ms*0.001);gl.uniform4f(L.cfg,c[0],c[1],c[2],c[3]);gl.uniform1f(L.bar,(mob?9:12)*dpr);gl.uniform1f(L.amt,c[4]);gl.uniform3f(L.bg,bg[0],bg[1],bg[2]);gl.drawArrays(gl.TRIANGLE_STRIP,0,4)}
  var still=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches,vis=true,raf=0;
  function loop(t){draw(t);raf=vis&&!still?requestAnimationFrame(loop):0}
  if(window.IntersectionObserver)new IntersectionObserver(function(es){vis=es[0].isIntersecting;if(vis&&!raf&&!still)raf=requestAnimationFrame(loop)}).observe(au);
  raf=requestAnimationFrame(loop);
  }
  /* [focus x, base height, wave amplitude, focus width, strength] for desktop, then mobile */
  S(document.querySelector('.aurora.au-hero'),'lbx-stripes--hero',[0.5,0.57,0.14,0.55,1.05],[0.5,0.42,0.10,0.9,0.8]);
  S(document.querySelector('.aurora.au-cs'),'lbx-stripes--cs',[0.8,0.62,0.16,0.38,1.0],[0.7,0.36,0.10,0.7,0.8]);
  S(document.querySelector('.aurora.au-cta'),'lbx-stripes--cta',[0.5,0.44,0.14,0.5,1.0],[0.5,0.34,0.10,0.9,0.8]);
})();
