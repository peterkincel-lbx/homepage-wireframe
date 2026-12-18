import re,base64,sys
sys.path.insert(0,'/home/claude/work'); import darkmap, logos, pres, badges
s=open('/home/claude/work/wf_orig.html',encoding='utf8').read()
blk='<style id="lbx-buttons">'+open('/home/claude/work/btn.css').read()+'</style>\n<style id="lbx-dark">'+open('/home/claude/work/dark.css').read()+'</style>\n<style id="lbx-velaris">'+open('/home/claude/work/vel/velaris.css').read()+'</style>\n<style id="lbx-hero-shot">'+open('/home/claude/work/vel/heroshot.css').read()+'</style>\n<style id="lbx-logos">'+logos.CSS+badges.CSS+'</style>\n<script id="lbx-velaris-js">'+open('/home/claude/work/vel/velaris.js').read()+'</script>\n'
def inj(h):
    h=logos.apply(h) if 'class="oc8-marq"' in h else h
    h=badges.apply(h) if 'class="trv-bds"' in h else h
    h=h.replace('font-size:clamp(48px,3.8vw,56px) !important','font-size:56px !important')
    h=darkmap.html(h); i=h.rindex('</body>'); return h[:i]+blk+h[i:]
m=re.search(r'window\.__SHELL_B64="([^"]*)"',s)
shell=base64.b64decode(m.group(1)).decode('utf8')
m2=re.search(r'window\.__PAGE_B64="([^"]*)"',shell)
page=base64.b64decode(m2.group(1)).decode('utf8')
page2=inj(page); open('/home/claude/work/page9.html','w',encoding='utf8').write(page2)
shell2=pres.patch(shell.replace(m2.group(1),base64.b64encode(page2.encode()).decode(),1))
open('/home/claude/work/shell8.html','w',encoding='utf8').write(shell2)
out=s.replace(m.group(1),base64.b64encode(shell2.encode()).decode(),1)
i=out.index('<script>window.__SHELL_B64')
pre=darkmap.html(out[:i])
out=pre+blk+out[i:]
open('/home/claude/work/wf_g2.html','w',encoding='utf8').write(out)
import difflib
print(len(s),len(out))
a=re.findall(r'<style[^>]*>.*?</style>',page,flags=re.S); b=re.findall(r'<style[^>]*>.*?</style>',page2,flags=re.S)
ch=sum(1 for x,y in zip(''.join(a).split('}'),''.join(b).split('}')) if x!=y); print('changed rules',ch)
