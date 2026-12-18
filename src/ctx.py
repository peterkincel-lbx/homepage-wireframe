import sys,json,collections
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1440,'height':900})
    pg.goto('file:///home/claude/work/pagebtn.html',wait_until='load'); pg.wait_for_timeout(1200)
    r=pg.evaluate('''()=>{
      const lum=s=>{const m=s.match(/[\\d.]+/g);return (0.2126*m[0]+0.7152*m[1]+0.0722*m[2])/255};
      const base=e=>{let x=e.parentElement;while(x){const c=getComputedStyle(x).backgroundColor;const m=c.match(/[\\d.]+/g);if(m&&(m.length<4||+m[3]>.6))return lum(c);x=x.parentElement}return 1};
      const res={};
      document.querySelectorAll('body *').forEach(e=>{const c=getComputedStyle(e);const s=c.backgroundColor+' '+c.backgroundImage;
        if(!/rgba\\((229, 239, 242|255, 255, 255|150, 180, 195|160, 225, 236|140, 225, 240|150, 220, 232|206, 236, 242), 0?\\.\\d+\\)/.test(s))return;
        const k=[...e.classList].join('.')||e.tagName; const d=base(e)<.2;
        (res[k]=res[k]||[0,0,s.slice(0,90)])[d?0:1]++});
      return res}''')
    for k,v in sorted(r.items(),key=lambda x:-(x[1][0]+x[1][1])): print(v[0],'dark',v[1],'light',k[:40],'|',v[2])
    b.close()
