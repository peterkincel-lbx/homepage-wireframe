import re,base64,sys
sys.path.insert(0,'/home/claude/work')
import recolor
s=open('wf_orig.html',encoding='utf8').read()
m=re.search(r'window\.__SHELL_B64="([^"]*)"',s)
shell=base64.b64decode(m.group(1)).decode('utf8')
m2=re.search(r'window\.__PAGE_B64="([^"]*)"',shell)
page=base64.b64decode(m2.group(1)).decode('utf8')
def addovr(h):
    h=recolor.transform(h)
    blk='<style id="lbx-recolor">'+recolor.OVR+'</style>'
    return h.replace('</head>',blk+'</head>',1) if '</head>' in h else h+blk
page2=addovr(page)
open('page_new.html','w',encoding='utf8').write(page2)
shell2=shell.replace(m2.group(1),base64.b64encode(page2.encode()).decode(),1)
# shell's own CSS untouched (dock stays)
out=s.replace(m.group(1),base64.b64encode(shell2.encode()).decode(),1)
# outer inline fallback page
i=out.index('<script>window.__SHELL_B64')
k=out.rindex('<!doctype html>',0,i) if '<!doctype html>' in out[:i] else 0
pre=out[:i]; post=out[i:]
pre2=addovr(pre)
out=pre2+post
open('wf_new.html','w',encoding='utf8').write(out)
print(len(s),len(out))
