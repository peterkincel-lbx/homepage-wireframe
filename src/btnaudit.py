import sys,json
from playwright.sync_api import sync_playwright
src=sys.argv[1]; sel=sys.argv[2]
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1440,'height':900})
    pg.goto('file://'+src,wait_until='load'); pg.wait_for_timeout(1500)
    r=pg.evaluate('''(sel)=>{
      const sectBg=el=>{let e=el.parentElement;while(e){const c=getComputedStyle(e);if(c.backgroundColor!=='rgba(0, 0, 0, 0)'||c.backgroundImage!=='none')return (c.backgroundColor+' '+c.backgroundImage).slice(0,70);e=e.parentElement}return 'none'};
      return [...document.querySelectorAll(sel)].filter(e=>e.offsetWidth>0).map(e=>{const c=getComputedStyle(e);
       return {cls:(e.className.baseVal??e.className).slice(0,40),txt:e.textContent.trim().slice(0,28),bg:c.backgroundColor,img:c.backgroundImage.slice(0,90),fg:c.color,sh:c.boxShadow.slice(0,60),h:e.offsetHeight,r:c.borderRadius,under:sectBg(e),tone:document.documentElement.dataset.tone}})}''',sel)
    for x in r: print(json.dumps(x,ensure_ascii=False))
    b.close()
