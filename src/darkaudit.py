import sys,json
from playwright.sync_api import sync_playwright
src=sys.argv[1]
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1440,'height':900})
    pg.goto('file://'+src,wait_until='load'); pg.wait_for_timeout(1500)
    r=pg.evaluate('''()=>{
      const lum=s=>{const m=s.match(/[\\d.]+/g);if(!m)return 1;return (0.2126*m[0]+0.7152*m[1]+0.0722*m[2])/255};
      const out=[];
      document.querySelectorAll('body *').forEach(e=>{
        if(e.offsetWidth<300||e.offsetHeight<120)return;
        const c=getComputedStyle(e), bf=getComputedStyle(e,'::before'), af=getComputedStyle(e,'::after');
        const bg=c.backgroundColor, im=c.backgroundImage;
        const dark=(bg!=='rgba(0, 0, 0, 0)'&&lum(bg)<.25)||/rgb\\((\\d{1,2}), (\\d{1,2}), (\\d{1,2})\\)/.test(im);
        if(!dark)return;
        const r=e.getBoundingClientRect();
        out.push({cls:(e.className.baseVal??e.className).toString().slice(0,40),y:Math.round(r.top+scrollY),w:e.offsetWidth,h:e.offsetHeight,bg,im:im.slice(0,260),
          before:bf.content!=='none'?(bf.backgroundColor+' '+bf.backgroundImage).slice(0,200):'',
          after:af.content!=='none'?(af.backgroundColor+' '+af.backgroundImage).slice(0,200):''});
      });return out}''')
    for x in r: print(json.dumps(x,ensure_ascii=False))
    b.close()
