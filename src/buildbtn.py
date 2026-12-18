import re,base64
s=open('/home/claude/work/wf_orig.html',encoding='utf8').read()
css=open('/home/claude/work/btn.css',encoding='utf8').read()
blk='<style id="lbx-buttons">'+css+'</style>\n'
def inj(h):
    i=h.rindex('</body>'); return h[:i]+blk+h[i:]
m=re.search(r'window\.__SHELL_B64="([^"]*)"',s)
shell=base64.b64decode(m.group(1)).decode('utf8')
m2=re.search(r'window\.__PAGE_B64="([^"]*)"',shell)
page=base64.b64decode(m2.group(1)).decode('utf8')
page2=inj(page); open('/home/claude/work/pagebtn.html','w',encoding='utf8').write(page2)
shell2=shell.replace(m2.group(1),base64.b64encode(page2.encode()).decode(),1)
out=s.replace(m.group(1),base64.b64encode(shell2.encode()).decode(),1)
i=out.index('<script>window.__SHELL_B64')
out=out[:i]+blk+out[i:]   # inline fallback copy of the page
open('/home/claude/work/wf_btn.html','w',encoding='utf8').write(out)
print(len(s),len(out))
