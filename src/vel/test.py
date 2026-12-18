import sys,json
from playwright.sync_api import sync_playwright
page=open('/home/claude/work/page3.html',encoding='utf8').read()
js=open('/home/claude/work/vel/velaris.js').read(); css=open('/home/claude/work/vel/velaris.css').read()
pals=json.loads(sys.argv[1])
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'])
    for n,pal in enumerate(pals):
        h=page.replace('</body>','<style>'+css+'</style><script>window.__LBX_VEL_PAL='+json.dumps(pal)+';'+js+'</script></body>',1)
        open(f'/home/claude/work/vel/t{n}.html','w').write(h)
        pg=b.new_page(viewport={'width':1440,'height':900}); pg.goto(f'file:///home/claude/work/vel/t{n}.html'); pg.wait_for_timeout(2500)
        print(n,pg.evaluate("()=>!!document.querySelector('.has-velaris')"))
        pg.screenshot(path=f'/home/claude/work/vel/s{n}.png',clip={'x':0,'y':0,'width':1440,'height':1300})
        pg.close()
    b.close()
