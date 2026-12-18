import sys
from playwright.sync_api import sync_playwright
src,out=sys.argv[1],sys.argv[2]
with sync_playwright() as p:
    b=p.chromium.launch()
    pg=b.new_page(viewport={'width':1440,'height':900})
    pg.goto('file://'+src,wait_until='load')
    pg.wait_for_timeout(1500)
    # reveal lazy/reveal elements
    h=pg.evaluate('document.documentElement.scrollHeight')
    y=0
    while y<h:
        pg.evaluate(f'window.scrollTo(0,{y})'); pg.wait_for_timeout(120); y+=700
    pg.evaluate('window.scrollTo(0,0)'); pg.wait_for_timeout(500)
    print('height',h)
    pg.screenshot(path=out,full_page=True)
    b.close()
