import re,base64
U='/mnt/user-data/uploads/'
F={'answear':'8855ffb4-answear.svg','drmax':'9b64d73a-drmax.svg','gap':'5480919c-gap.svg','kik':'ea78f9ca-kik.svg','muziker':'cabdb52f-muziker.svg','nespresso':'4ca48699-nespresso.svg','notino':'6211f2b5-notino.svg','o2':'eaddd6f4-o2.svg','skoda':'299abde7-skoda.svg','underarmour':'ff696da4-under-armour.svg','teamsports':'f3396c10-11teamsports__2__2.svg'}
ALT={'answear':'Answear','drmax':'Dr.Max','gap':'GAP','kik':'KiK','muziker':'Muziker','nespresso':'Nespresso','notino':'Notino','o2':'O2','skoda':'Škoda','underarmour':'Under Armour','teamsports':'11teamsports'}
H={'answear':17,'drmax':28,'gap':28,'kik':32,'muziker':15,'nespresso':28,'notino':16,'o2':32,'skoda':13,'underarmour':32,'teamsports':16}
def svg(k):
    s=open(U+F[k],encoding='utf8').read()
    if k=='notino':
        s=s.replace('<path d="M87.5405 0H0V33.2432H87.5405V0Z" fill="white"/>','').replace('fill="black"','fill="white"')
        s=s.replace('width="88" height="34" viewBox="0 0 88 34"','width="66" height="12" viewBox="11 10.6 65.6 11.9"')
    return s
def img(k):
    return '<img class="oc8-lg" src="data:image/svg+xml;base64,%s" alt="%s" style="height:%dpx">'%(base64.b64encode(svg(k).encode()).decode(),ALT[k],H[k])
R1=['notino','skoda','drmax','kik','teamsports','o2']
R2=['underarmour','answear','nespresso','muziker','gap']
def apply(h):
    i=h.find('<div class="oc8-marq">'); assert i>0
    j=h.find('</div></div>',h.find('oc8-row r',i))+12
    blk=h[i:j]
    rows=blk.split('<div class="oc8-row')
    out=[rows[0]]
    for n,r in enumerate(rows[1:]):
        seq=(R1 if n==0 else R2)*4
        a=r.find('<span class="oc8-t">'); b=r.rfind('</span>')+7
        r=r[:a]+''.join('<span class="oc8-t">'+img(k)+'</span>' for k in seq)+r[b:]
        out.append(r)
    nb='<div class="oc8-row'.join(out)
    assert nb.count('oc8-lg')==44, nb.count('oc8-lg')
    return h[:i]+nb+h[j:]
CSS='/* LBX-LOGOS: client logos in the Our clients marquee */\nhtml body .pf2 .oc8-t .oc8-lg{display:block;width:auto;max-width:78%;opacity:1;-webkit-user-drag:none;user-select:none}\n'
