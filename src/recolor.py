import re,colorsys,base64,sys
def parse(tok):
    t=tok.strip()
    if t.startswith('#'):
        h=t[1:]
        if len(h) in(3,4): h=''.join(c*2 for c in h)
        r,g,b=int(h[0:2],16),int(h[2:4],16),int(h[4:6],16); a=int(h[6:8],16)/255 if len(h)==8 else None
        return r,g,b,a
    m=re.match(r'rgba?\(\s*([\d.]+)\s*,\s*([\d.]+)\s*,\s*([\d.]+)\s*(?:,\s*([\d.]+))?\s*\)',t)
    r,g,b=[float(m.group(i)) for i in(1,2,3)]; a=float(m.group(4)) if m.group(4) else None
    return r,g,b,a
def fmt(r,g,b,a,orig):
    r,g,b=[max(0,min(255,round(x))) for x in(r,g,b)]
    if orig.startswith('#') and a is None: return '#%02X%02X%02X'%(r,g,b)
    if a is None: return 'rgb(%d,%d,%d)'%(r,g,b)
    return 'rgba(%d,%d,%d,%s)'%(r,g,b,('%.3f'%a).rstrip('0').rstrip('.'))
KEEP={(17,26,33)}  # ink
def mapc(tok):
    r,g,b,a=parse(tok)
    if (round(r),round(g),round(b)) in KEEP: return tok
    h,l,s=colorsys.rgb_to_hls(r/255,g/255,b/255); H=h*360
    if s<0.04 and (l>0.97 or l<0.03): return tok  # pure white/black
    if s<0.04 and l>0.88: # neutral light grey -> teal-tinted
        pass
    cool = (170<=H<=250) or s<0.04
    if not cool: return tok
    if l>=0.88:  # light neutrals
        if l>=0.96: ns=0.62
        elif l>=0.93: ns=0.46
        else: ns=0.36
        if l>0.995: return tok
        nh=190/360; nl=l
        if l>=0.96: nl=min(0.985,l+0.012)   # F4F7FA -> F4FBFC-ish
        rr,gg,bb=colorsys.hls_to_rgb(nh,nl,ns)
    elif l>=0.70: # mid-light
        rr,gg,bb=colorsys.hls_to_rgb(192/360,l,min(0.45,s*0.9+0.08))
    elif l<=0.25: # darks -> deep teal
        if H>=190 and H<=200 and s>0.55: return tok
        nl=max(0.055,l-0.06)
        rr,gg,bb=colorsys.hls_to_rgb(195/360,nl,0.62)
    else: return tok
    return fmt(rr*255,gg*255,bb*255,a,tok)
COL=re.compile(r'#[0-9A-Fa-f]{8}\b|#[0-9A-Fa-f]{6}\b|#[0-9A-Fa-f]{3,4}\b|rgba?\([^)]*\)')
def mapcss(css):
    return COL.sub(lambda m:mapc(m.group(0)),css)
OVR=open('/home/claude/work/override.css').read()
def transform(html):
    # style blocks
    html=re.sub(r'(<style[^>]*>)(.*?)(</style>)',lambda m:m.group(1)+mapcss(m.group(2))+m.group(3),html,flags=re.S)
    # inline style attributes
    html=re.sub(r'(\sstyle=")([^"]*)(")',lambda m:m.group(1)+mapcss(m.group(2))+m.group(3),html)
    # svg fill/stroke attrs
    html=re.sub(r'(\s(?:fill|stroke|stop-color)=")(#[0-9A-Fa-f]{3,8}|rgba?\([^")]*\))(")',lambda m:m.group(1)+mapc(m.group(2))+m.group(3),html)
    return html
