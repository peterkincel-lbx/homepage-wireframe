import re,colorsys
def rgba_tokens(s):
    return re.finditer(r'rgba?\(\s*([\d.]+)\s*,\s*([\d.]+)\s*,\s*([\d.]+)\s*(?:,\s*([\d.]+))?\s*\)',s)
def fa(a): return ('%.3f'%a).rstrip('0').rstrip('.') if a is not None else None
def glow(m):
    r,g,b=[float(m.group(i)) for i in (1,2,3)]; a=float(m.group(4)) if m.group(4) else 1
    if a==0 or (r<20 and g<20 and b<20): return m.group(0)
    h,l,s=colorsys.rgb_to_hls(r/255,g/255,b/255); H=h*360
    if not (150<=H<=260): return m.group(0)
    if l>0.65: return 'rgba(150,241,254,%s)'%fa(a)
    if s>0.45 and 180<=H<=200: return 'rgba(53,194,214,%s)'%fa(a)
    return 'rgba(0,126,144,%s)'%fa(min(.9,a*1.5))
def bgdecl(body,fn):
    # apply fn only inside background* declarations
    return re.sub(r'(background(?:-color|-image)?\s*:)([^;}]*)',lambda d:d.group(1)+fn(d.group(2)),body)
DARK={'#08191F':'#06141A','#0A171C':'#06141A','#061217':'#06141A','#0E262E':'#0C2028','#0E1F25':'#0C2028','#0E1F26':'#0C2028','#0C1C22':'#0C2028'}
def tone(v):
    for k,n in DARK.items(): v=re.sub(re.escape(k)+r'\b',n,v,flags=re.I)
    v=re.sub(r'rgba\(\s*10\s*,\s*23\s*,\s*28\s*,',r'rgba(6,20,26,',v)
    def tint(m):
        a=float(m.group(4)) if m.group(4) else 1
        rgb=(m.group(1),m.group(2),m.group(3))
        if rgb==('229','239','242') and a<=.22: return 'rgba(124,218,231,%s)'%fa(a)
        if rgb==('150','180','195'): return 'rgba(53,194,214,%s)'%fa(a)
        return m.group(0)
    return re.sub(r'rgba\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*,\s*([\d.]+)\s*\)',tint,v)
def css(c):
    def rule(m):
        sel,body=m.group(1),m.group(2)
        if 'aurora' in sel or 'au-' in sel:
            body=bgdecl(body,lambda v:re.sub(r'rgba?\(\s*([\d.]+)\s*,\s*([\d.]+)\s*,\s*([\d.]+)\s*(?:,\s*([\d.]+))?\s*\)',glow,v))
        body=bgdecl(body,tone)
        # custom properties for dark base
        body=re.sub(r'(--dk2?\s*:\s*)(#[0-9A-Fa-f]{6})',lambda d:d.group(1)+DARK.get(d.group(2).upper(),d.group(2)),body)
        return sel+'{'+body+'}'
    return re.sub(r'([^{}]*)\{([^{}]*)\}',rule,c)
def html(h):
    return re.sub(r'(<style[^>]*>)(.*?)(</style>)',lambda m:m.group(1)+css(m.group(2))+m.group(3),h,flags=re.S)
