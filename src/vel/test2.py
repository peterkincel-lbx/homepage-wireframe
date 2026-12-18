import sys,json
from playwright.sync_api import sync_playwright
page=open('/home/claude/work/page3.html',encoding='utf8').read()
js=open('/home/claude/work/vel/velaris.js').read(); css=open('/home/claude/work/vel/velaris.css').read()
pals=json.loads(sys.argv[1]); times=[2000,9000]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'])
    for n,pal in enumerate(pals):
        h=page.replace('</body>','<style>'+css+'</style><script>window.__LBX_VEL_PAL='+json.dumps(pal)+';'+js+'</script></body>',1)
        open(f'/home/claude/work/vel/t{n}.html','w').write(h)
        pg=b.new_page(viewport={'width':1440,'height':900}); pg.goto(f'file:///home/claude/work/vel/t{n}.html'); pg.wait_for_timeout(times[0])
        pg.screenshot(path=f'/home/claude/work/vel/s{n}a.png'); pg.wait_for_timeout(times[1]-times[0]); pg.screenshot(path=f'/home/claude/work/vel/s{n}b.png'); pg.close()
    b.close()
from PIL import Image
ims=[Image.open(f'/home/claude/work/vel/s{n}{k}.png') for n in range(len(pals)) for k in 'ab']
o=Image.new('RGB',(2890,910*len(pals)),'#888')
for i,im in enumerate(ims): o.paste(im,((i%2)*1450,(i//2)*910))
o.resize((1445,455*len(pals))).save('/home/claude/work/vel/cmp.png')
