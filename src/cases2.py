# Track record: original layout (featured case + tabs) with real logos and photos
import base64, logos, cases
ORDER=['skoda','o2','drmax','teamsports','kik','nespresso','notino']
PH={'skoda':cases.SK,'o2':cases.O2,'drmax':cases.DM,'teamsports':cases.TS,'kik':cases.KK,'nespresso':cases.NS,'notino':cases.NT}
def apply(h):
    a='<div class="csx csz" data-reveal>'; i=h.find(a); assert i>0
    j=h.find('\n      <div class="csx-more',i); assert j>0
    seg=h[i:j]
    for k in ORDER:
        lg='<img class="cs-logo lbx-cs-logo" draggable="false" alt="%s" src="data:image/svg+xml;base64,%s">'%(logos.ALT[k],base64.b64encode(logos.svg(k).encode()).decode())
        assert '<span class="cs-logo"></span>' in seg
        seg=seg.replace('<span class="cs-logo"></span>',lg,1)
    return h[:i]+seg+h[j:]
CSS='/* LBX-CASES2: Track record in its original layout, with client photos and logos */\n'
for n,k in enumerate(ORDER):
    CSS+='html[lang] body .csx-pane[data-p="%d"] .csx-asset,html[lang] body .csx-tab[data-i="%d"] .csx-lg{--cph:url(data:image/webp;base64,%s)}\n'%(n,n,PH[k])
CSS+='''html[lang] body .csx .csx-pane .csx-asset .az{background:linear-gradient(90deg,rgba(6,20,26,0) 55%,rgba(6,20,26,.35) 100%),linear-gradient(0deg,rgba(6,20,26,.45) 0%,rgba(6,20,26,0) 40%),var(--cph) center/cover no-repeat !important;box-shadow:none !important;border:0 !important}
html[lang] body .csx-pane .csx-asset::before,html[lang] body .csx-pane .csx-asset::after{display:none !important}
html[lang] body .csx-pane .csx-asset .asset-l{display:none !important}
html[lang] body .csx .csx-pane .csx-who img.lbx-cs-logo{display:block;width:auto !important;height:26px !important;max-width:150px;min-width:0 !important;padding:0 !important;border-radius:0 !important;background:none !important;object-fit:contain;object-position:left center;-webkit-user-drag:none}
html[lang] body .csx .csx-pane .csx-who span.csx-cn.csx-cn{display:none !important}
html[lang] body .csx .csx-tab .csx-lg,html[lang] body .csx .csx-tab.on .csx-lg,html[lang] body .csx .csx-tab[aria-selected=true] .csx-lg{background:var(--cph) center/cover no-repeat !important;box-shadow:none !important;opacity:1 !important}
'''
CSS+='''/* tabs: solid, so the fluted stripes don't show through */
html[lang] body .csx .csx-tab{background:#0F1C22 !important}
html[lang] body .csx .csx-tab:hover{background:#13242A !important}
html[lang] body .csx .csx-tab.on,html[lang] body .csx .csx-tab[aria-selected=true]{background:#040F14 !important}
'''
CSS+='''/* featured case card: solid, so the section gradient (Velaris or Fluted) stays behind it */
html[lang] body .csx .csx-pane{background:#0F1C22 !important;-webkit-backdrop-filter:none !important;backdrop-filter:none !important}
'''
CSS+='''/* square logos (O2, KiK, Nespresso) a bit bigger so they read as well as the wide wordmarks */
html[lang] body .csx .csx-pane .csx-who img.lbx-cs-logo[alt="O2"],html[lang] body .csx .csx-pane .csx-who img.lbx-cs-logo[alt="KiK"],html[lang] body .csx .csx-pane .csx-who img.lbx-cs-logo[alt="Nespresso"]{height:44px !important}
@media (max-width:760px){html[lang] body .csx .csx-pane .csx-who img.lbx-cs-logo[alt="O2"],html[lang] body .csx .csx-pane .csx-who img.lbx-cs-logo[alt="KiK"],html[lang] body .csx .csx-pane .csx-who img.lbx-cs-logo[alt="Nespresso"]{height:40px !important}}
'''
CSS+='''html[lang] body .csx .csx-pane .csx-who img.lbx-cs-logo[alt="Dr.Max"]{height:36px !important}
@media (max-width:760px){html[lang] body .csx .csx-pane .csx-who img.lbx-cs-logo[alt="Dr.Max"]{height:32px !important}}
'''
CSS+='''/* 11teamsports: keep the boy's head in frame */
html[lang] body .csx .csx-pane[data-p="3"] .csx-asset .az{background-position:0 0,0 0,50% 6% !important}
'''
CSS+='''/* "See More Success Stories" lines up with the text under the heading */
@media (min-width:761px){html[lang] body .csz-head .csz-all{margin-bottom:-2px !important}}
'''
