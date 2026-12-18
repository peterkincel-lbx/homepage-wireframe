import sys,json
from playwright.sync_api import sync_playwright
from PIL import Image
page=open('/home/claude/work/page3.html',encoding='utf8').read()
js=open('/home/claude/work/vel/velaris.js').read(); css=open('/home/claude/work/vel/velaris.css').read()
cfg=json.loads(sys.argv[1])
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'])
    shots=[]
    for n,c in enumerate(cfg):
        extra='<style>:root{--vel-h:%s;--vel-solid:%s}</style>'%(c.get('h','760px'),c.get('solid','45%'))
        h=page.replace('</body>','<style>'+css+'</style>'+extra+'<script>window.__LBX_VEL_PAL='+json.dumps(c['pal'])+';'+js+'</script></body>',1)
        open(f'/home/claude/work/vel/t{n}.html','w').write(h)
        pg=b.new_page(viewport={'width':1440,'height':1200}); pg.goto(f'file:///home/claude/work/vel/t{n}.html')
        for k,w in enumerate([2000,6000]):
            pg.wait_for_timeout(w); pg.screenshot(path=f'/home/claude/work/vel/u{n}{k}.png'); shots.append(f'/home/claude/work/vel/u{n}{k}.png')
        pg.close()
    b.close()
ims=[Image.open(s) for s in shots]
o=Image.new('RGB',(2890,1210*len(cfg)),'#888')
for i,im in enumerate(ims): o.paste(im,((i%2)*1450,(i//2)*1210))
o.resize((1445,605*len(cfg))).save('/home/claude/work/vel/cmp.png')
