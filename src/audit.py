import sys,json,collections
from playwright.sync_api import sync_playwright
src=sys.argv[1]
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1440,'height':900})
    pg.goto('file://'+src,wait_until='load'); pg.wait_for_timeout(1500)
    res=pg.evaluate('''()=>{
      const out={bg:{},fg:{},ink:[]};
      const norm=c=>c;
      document.querySelectorAll('body *').forEach(el=>{
        const cs=getComputedStyle(el);
        const bg=cs.backgroundColor, fg=cs.color;
        if(bg!=='rgba(0, 0, 0, 0)'){(out.bg[bg]=out.bg[bg]||[]).push(el.className&&el.className.baseVal===undefined?el.className:el.tagName)}
        if(el.children.length==0&&el.textContent.trim()){(out.fg[fg]=out.fg[fg]||[]).push(el.className&&el.className.baseVal===undefined?el.className:el.tagName)}
      });
      return out}''')
    for k in ('bg','fg'):
        print('=====',k)
        for c,l in sorted(res[k].items(),key=lambda x:-len(x[1]))[:45]:
            print(len(l),c,collections.Counter(l).most_common(4))
    b.close()
