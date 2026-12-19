from pathlib import Path
P=Path('svg'); P.mkdir(exist_ok=True)
def save(name,w,h,body):
    (P/name).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none">\n{body}\n</svg>\n',encoding='utf-8')
def tower(level):
    # Shared geometry across all six exports; only light layers differ.
    defs='''<defs>
  <linearGradient id="stone" x1="18" y1="200" x2="96" y2="180" gradientUnits="userSpaceOnUse"><stop stop-color="#394951"/><stop offset=".72" stop-color="#8D938B"/><stop offset="1" stop-color="#D1C6A8"/></linearGradient>
  <linearGradient id="side" x1="80" y1="200" x2="107" y2="210" gradientUnits="userSpaceOnUse"><stop stop-color="#77796E"/><stop offset="1" stop-color="#343F47"/></linearGradient>
  <linearGradient id="warm" x1="21" y1="200" x2="87" y2="200" gradientUnits="userSpaceOnUse"><stop stop-color="#635333"/><stop offset=".55" stop-color="#BE994D"/><stop offset="1" stop-color="#F0DDA5"/></linearGradient>
  <radialGradient id="halo"><stop stop-color="#E9B866" stop-opacity=".82"/><stop offset=".45" stop-color="#CDA853" stop-opacity=".38"/><stop offset="1" stop-color="#CDA853" stop-opacity="0"/></radialGradient>
  <linearGradient id="flame" x1="60" y1="25" x2="60" y2="46" gradientUnits="userSpaceOnUse"><stop stop-color="#E9B866"/><stop offset="1" stop-color="#CDA853"/></linearGradient>
  <linearGradient id="ao" x2="0" y2="1"><stop stop-color="#080F16" stop-opacity=".85"/><stop offset="1" stop-color="#080F16" stop-opacity="0"/></linearGradient>
  <filter id="soft" x="-20%" y="-10%" width="140%" height="120%"><feGaussianBlur stdDeviation=".5"/></filter>
  <clipPath id="masonry"><path d="M29 176H80L87 316H21Z M46 99H70L77 163H39Z M49 56H68V87H49Z"/></clipPath>
</defs>'''
    # Each tier needs its own full tonal range, independent of tier width.
    for name,left,right in [('baseWarm',21,87),('midWarm',39,77),('topWarm',49,68)]:
        defs=defs.replace('</defs>',f'<linearGradient id="{name}" x1="{left}" y1="0" x2="{right}" y2="0" gradientUnits="userSpaceOnUse"><stop stop-color="#493E30"/><stop offset=".28" stop-color="#95713C"/><stop offset=".68" stop-color="#F2D99C"/><stop offset=".83" stop-color="#DCC18A"/><stop offset="1" stop-color="#A88A52"/></linearGradient></defs>')
    if not level:
        defs=defs.replace('stop-opacity=".82"','stop-opacity=".32"').replace('offset=".45" stop-color="#CDA853" stop-opacity=".38"','offset=".5" stop-color="#CDA853" stop-opacity=".12"')
    if level:
        defs=defs.replace('</defs>', '<filter id="bloom" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="3"/></filter><radialGradient id="opening"><stop stop-color="#FFF0C9"/><stop offset=".4" stop-color="#E9B866"/><stop offset="1" stop-color="#CDA853" stop-opacity=".2"/></radialGradient></defs>')
    b=defs+'''\n<ellipse cx="60" cy="331" rx="57" ry="7" fill="#080D12" opacity=".65"/>
<!-- Square limestone podium and tapered square first tier -->
<path d="M10 318H100L112 326V332H10Z" fill="#303C45"/>
<path d="M10 318H100V325H10Z" fill="url(#stone)"/>
<path d="M21 316L29 176H80L87 316Z" fill="url(#stone)"/>
<path d="M80 176L96 183L103 316H87Z" fill="url(#side)"/>
<path d="M80 177L87 315" stroke="#DED0A5"/>
<!-- Octagonal second tier: front plane and two chamfers -->
<path d="M39 163L46 99H70L77 163Z" fill="url(#stone)"/>
<path d="M70 99L80 105L87 163H77Z" fill="url(#side)"/>
<path d="M39 163L33 160L40 105L46 99Z" fill="#424F55"/>
<!-- Cylindrical upper tier -->
<path d="M49 56Q58 52 68 56V87Q58 91 49 87Z" fill="url(#stone)"/>
<path d="M68 56Q75 57 75 60V86L68 87Z" fill="url(#side)"/>'''
    if level:
        strength={1:.32,2:.5,3:.72,4:1}[level]
        # Halo sits behind the architecture; extent stays within the original canvas.
        halo=f'<ellipse cx="60" cy="39" rx="{40+level*4.75}" ry="38" fill="url(#halo)" opacity="{strength}"/>'
        b=b.replace('<!-- Square limestone',halo+'<!-- Square limestone')
        cut={1:253,2:176,3:99,4:56}[level]
        b+='\n<g clip-path="url(#masonry)">'
        for name,top,bottom in [('baseWarm',176,318),('midWarm',99,164),('topWarm',56,90)]:
            start=max(cut,top)
            if start<bottom:
                b+=f'<rect x="18" y="{start}" width="72" height="{bottom-start}" fill="url(#{name})" opacity=".88"/>'
        b+=f'<path d="M18 {cut+1}H90" stroke="#E9B866" stroke-width="2" opacity=".65"/></g>'
    b+='\n<g clip-path="url(#masonry)" stroke="#242F34" stroke-opacity=".43">'
    for i,y in enumerate(range(63,317,10)):
        b+=f'<path d="M18 {y}.5H90"/>'
        for x in ([35,59,82] if i%2 else [24,47,71]): b+=f'<path d="M{x}.5 {y-9}V{y}" opacity=".58"/>'
    b+='</g>\n'
    b+='''<!-- Sparse stone variation, recesses and cornice contact shadows -->
<g clip-path="url(#masonry)" fill="url(#ao)"><path d="M18 177H90V189H18Z"/><path d="M35 101H85V112H35Z"/><path d="M46 57H76V65H46Z"/></g>
<path d="M96 185L103 316M80 106L87 163M75 60V86" stroke="#12171C" stroke-width="2" stroke-opacity=".7" filter="url(#soft)"/>
<path d="M54 315V295Q54 286 60 283Q66 286 66 295V315Z" fill="#182229"/>
<path d="M61 286Q66 289 66 295V315" stroke="#CDA853" opacity=".6"/>
<path d="M56 223V211Q59 207 62 211V223Z M56 143V132Q59 129 62 132V143Z M57 78V66Q60 63 63 66V78Z" fill="#273237"/>
<path d="M62 211V223M62 132V143M63 66V78" stroke="#D0BB86"/>
<path d="M28 179H80L96 186V190L80 183H28Z M39 101H70L80 107V111L70 105H39Z" fill="#12171C" opacity=".45"/>
<path d="M23 169H83L99 176H23Z" fill="#B5AD95"/>
<path d="M23 170H83V177H23Z" fill="url(#stone)"/>
<path d="M83 170L99 176V182L83 177Z" fill="#4D5B60"/>
<path d="M23 170H83L99 176" stroke="#D8C99C"/>
<path d="M35 91H73L84 97H35Z" fill="#B5AD95"/>
<path d="M35 97H73V101H35Z" fill="#7A817A"/>
<path d="M73 97H84V101H73Z" fill="#3C4B54"/>
<path d="M44 49H73L79 53H44Z" fill="#B4A684"/>
<path d="M44 53H79V57H44Z" fill="#555E59"/>
<!-- Open circular lantern, without a figurative finial -->
<path d="M47 26Q60 20 73 26V48H47Z" fill="#192127"/>
'''
    if level: b+=f'<g opacity="{ {1:.45,2:.62,3:.8,4:1}[level] }"><ellipse cx="61" cy="37" rx="17" ry="17" fill="url(#halo)"/><path d="M56 46C49 39 60 35 59 26C67 32 62 35 67 39C70 44 64 48 56 46Z" fill="url(#flame)"/><path d="M59 45Q56 41 62 36Q61 41 64 44Z" fill="#FFF3D5"/></g>'

    b+='''<path d="M46 26V49M54 24V49M68 24V49M75 26V49" stroke="#A89A76" stroke-width="2"/>
<path d="M69 25V48M76 27V48" stroke="#E0BE73"/>
<path d="M43 26Q60 10 78 26Z" fill="url(#stone)"/>
<path d="M60 15Q70 17 78 26H60Z" fill="#BAA16C"/>
<path d="M43 27H78M44 49H78" stroke="#CDA853" stroke-width="2"/>
<path d="M60 10V15" stroke="#CDA853" stroke-width="2"/>
<path d="M15 326H101" stroke="#6C9BC4" opacity=".35"/>
'''
    if level < 4:
        b+=f'<path d="M49 57Q58 53 68 57L75 60V86L68 88Q58 92 49 88Z M43 26Q60 10 78 26V28H43Z M44 49H78V57H44Z" fill="#142330" opacity="{.48 if level == 0 else .38}"/>'
    if level:
        b+=f'<g opacity="{strength}">'
        # A soft spill follows only the already-lit courses and fire-facing edges.
        for left,right,top,bottom in [(21,87,176,316),(39,77,99,163),(49,68,56,87)]:
            start=max(cut,top)
            if start<bottom:
                b+=f'<path d="M{right-4} {start+3}L{right} {bottom-2}" stroke="#E9B866" stroke-width="7" opacity=".45" filter="url(#bloom)"/><path d="M{left+8} {start+6}L{right-7} {start+6}" stroke="#E9B866" stroke-width="9" opacity=".25" filter="url(#bloom)"/>'
        openings=[(283,'M54 315V295Q54 286 60 283Q66 286 66 295V315Z'),(207,'M56 223V211Q59 207 62 211V223Z'),(129,'M56 143V132Q59 129 62 132V143Z'),(63,'M57 78V66Q60 63 63 66V78Z')]
        for top,path in openings:
            if top>=cut:
                b+=f'<path d="{path}" fill="#E9B866" filter="url(#bloom)" opacity=".8"/><path d="{path}" fill="url(#opening)" opacity=".9"/>'
        b+='<ellipse cx="60" cy="328" rx="56" ry="10" fill="url(#halo)"/><ellipse cx="60" cy="323" rx="34" ry="5" fill="url(#halo)"/></g>'
    return b
for level in range(5):save(f'pharos-lit-{level}.svg',120,340,tower(level))
save('pharos.svg',120,340,tower(4))
emblems={
'ent':'<path fill="#273039" stroke="none" fill-rule="evenodd" d="M34 29C31 27 30 24 31 22C32 18 36 17 41 17C48 17 52 21 51 27C50 32 46 34 44 38C42 42 36 41 35 37L35 33Q39 34 39 31Q38 28 34 29Z M35 24C34 21 38 19 42 20C47 20 49 23 48 27C47 30 44 32 42 35L40 37L39 35C41 32 44 30 45 27C46 24 44 22 41 22L39 25L38 24L39 21Q36 21 35 24Z M39 26C42 24 44 26 43 29Q42 31 40 32Q41 28 37 27Z"/>',
'ophtho':'<path d="M27 28Q40 14 53 28Q40 42 27 28Z"/><circle cx="40" cy="28" r="5"/><circle cx="40" cy="28" r="1.6" fill="#273039" stroke="none"/>',
'neuro':'<path d="M40 21C37 16 31 19 32 23C26 23 26 31 30 32C28 37 35 41 40 36C45 41 52 37 50 32C55 29 52 23 48 23C49 18 43 17 40 21ZM40 21V36M32 25Q37 24 36 29M48 27Q43 26 44 31M32 33L35 34"/>',
'peds':'<path d="M28 20V38H53"/><path d="M31 33C39 33 43 29 49 20M44 20H49V25"/>'}
for subject,emblem in emblems.items():
    body='''<defs>
<linearGradient id="wood" x1="14" y1="60" x2="70" y2="37" gradientUnits="userSpaceOnUse"><stop stop-color="#293E4C"/><stop offset=".45" stop-color="#414B4E"/><stop offset=".72" stop-color="#82633D"/><stop offset="1" stop-color="#D7AF69"/></linearGradient>
<linearGradient id="linen" x1="27" y1="39" x2="55" y2="18" gradientUnits="userSpaceOnUse"><stop stop-color="#63869E"/><stop offset=".38" stop-color="#A6B6BB"/><stop offset=".7" stop-color="#DED0A8"/><stop offset="1" stop-color="#FFE6AD"/></linearGradient>
<linearGradient id="rim" x1="7" y1="48" x2="75" y2="38" gradientUnits="userSpaceOnUse"><stop stop-color="#6C9BC4"/><stop offset=".45" stop-color="#A8A393"/><stop offset=".75" stop-color="#E9BE73"/><stop offset="1" stop-color="#FFE0A0"/></linearGradient>
<linearGradient id="roll" x1="0" y1="15" x2="0" y2="23" gradientUnits="userSpaceOnUse"><stop stop-color="#E1D6B6"/><stop offset=".4" stop-color="#ADA88F"/><stop offset="1" stop-color="#5A615C"/></linearGradient>
</defs>
<ellipse cx="43" cy="61" rx="35" ry="3" fill="#080D12" opacity=".55"/>
<!-- Rigging behind furled linen; fire is above and to the right -->
<path d="M40 7L12 46M41 7L72 44M17 18L22 46M65 18L60 46" stroke="#A8A393" opacity=".65"/>
<path d="M40 7V49" stroke="#453C2E" stroke-width="3"/>
<path d="M41 7V48" stroke="#E9BE73" stroke-width="1.5"/>
<path d="M15 16L66 14" stroke="#443B2E" stroke-width="3"/>
<path d="M15 15L66 13" stroke="url(#rim)" stroke-width="1.5"/>
<!-- Sail gathered to the yard; emblem on the central hanging fold -->
<path d="M17 17Q27 15 40 17Q54 14 64 16L64 23Q53 25 43 22Q28 25 17 22Z" fill="url(#roll)"/>
<path d="M24 17Q40 20 57 16L55 40Q40 45 26 40Z" fill="url(#linen)"/>
<path d="M25 20L27 39M55 19L53 39M19 19L22 20M59 19L61 18" stroke="#6D7269"/>
<path d="M23 16L24 23M57 16L57 23" stroke="#665E47" stroke-width="2"/>
<path d="M40 43Q49 43 55 40L57 17L48 18" stroke="#F1D296" stroke-width="1.75"/>
'''+f'<g stroke="#273039" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">{emblem}</g>'+'''
<!-- Rounded merchant hull, raised stern left, inward-curled bow right -->
<path d="M8 37C4 34 4 42 10 49C17 62 54 63 68 54C75 50 76 44 77 37C73 35 71 39 72 42L68 46C48 50 24 49 13 43L11 37Z" fill="url(#wood)" stroke="#20282C"/>
<path d="M7 38Q5 35 7 36C13 51 53 54 70 46L75 39" stroke="url(#rim)" stroke-width="2" stroke-linecap="round"/>
<path d="M15 49Q39 60 65 51M19 54Q40 61 59 55" stroke="#B19A6A" opacity=".45"/>
<path d="M23 51L25 56M52 54L53 57" stroke="#242C2D"/>
<path d="M14 45Q41 54 69 47" stroke="#111B21" stroke-width="2"/>
<path d="M75 37Q79 34 79 38Q79 41 76 42" stroke="#F1D296" stroke-width="1.5" stroke-linecap="round"/>
<!-- Steering oar at the stern -->
<path d="M21 43L10 60" stroke="#A48A55" stroke-width="2"/>
<path d="M11 56L15 58L10 64L6 64Z" fill="#7B735B"/>
<path d="M15 58L10 64" stroke="#C8AF75"/>
</svg>'''
    save(f'ship-{subject}.svg',84,66,body.replace('</svg>',''))
save('ship-mini.svg',22,17,'''<path d="M10 1V12" stroke="#CDA853"/>
<path d="M4 4L17 3V7L4 8Z" fill="#7893A5"/>
<path d="M4 4L17 3V5L4 6Z" fill="#E6D4A5"/>
<path d="M2 10Q11 15 20 9L19 13Q11 18 4 14Z" fill="#7A7054"/>
<path d="M2 10Q11 14 20 9" stroke="#8DA5B1"/><path d="M11 12Q16 12 20 9" stroke="#E9BE73" stroke-width="1.5"/>
<path d="M5 11L2 15" stroke="#A8A393"/>''')
save('wave-rule.svg',1312,16,'''<defs><pattern id="wave" width="32" height="16" patternUnits="userSpaceOnUse"><path d="M0 12C8 12 9 3 17 3C24 3 27 10 22 11C18 12 16 8 20 7M17 3C25 3 24 12 32 12" stroke="#CDA853" stroke-opacity=".65"/><path d="M0 15.5H32" stroke="#A8A393" stroke-opacity=".22"/></pattern></defs>
<path d="M0 0H1312V16H0Z" fill="url(#wave)"/>''')
save('gauge.svg',418,8,'''<defs><linearGradient id="fill"><stop stop-color="#796338"/><stop offset=".85" stop-color="#CDA853"/><stop offset="1" stop-color="#E9B866"/></linearGradient><linearGradient id="channel" x2="0" y2="1"><stop stop-color="#0A1016"/><stop offset="1" stop-color="#2D3942"/></linearGradient></defs>
<rect x=".5" y=".5" width="417" height="7" rx="3.5" fill="url(#channel)" stroke="#3C4549"/>
<!-- 418 × .41 = 171.38; fill endpoint retains the exact percentage. -->
<path d="M4 1H171.38V7H4A3 3 0 0 1 4 1Z" fill="url(#fill)"/>
<path d="M4 1.5H170.38" stroke="#ECE5D3" opacity=".28"/>
<path d="M170.38 2V6" stroke="#F0D394" stroke-width="2"/>''')
files=[('pharos.svg',120,340)]+[(f'pharos-lit-{i}.svg',120,340) for i in range(5)]+[(f'ship-{s}.svg',84,66) for s in emblems]+[('ship-mini.svg',22,17),('wave-rule.svg',1312,16),('gauge.svg',418,8)]
head='''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Herophilus · Harbour icon study C</title><style>
*{box-sizing:border-box}body{margin:0;background:#12171C;color:#ECE5D3;font-family:Georgia,serif}h1,h2,p{margin:0}header{height:100px;padding:20px 64px}h1{font-size:25px;font-weight:400}p{color:#A8A393;font:14px/1.6 system-ui;margin-top:12px}.scene{position:relative;width:1440px;height:800px;background:linear-gradient(#12171C33,#12171C33),url('ref/harbour-painting.png') center/cover}.nav{position:absolute;left:64px;top:30px;color:#CDA853;letter-spacing:2px}.rule{position:absolute;left:64px;top:78px}.panel{position:absolute;left:64px;top:100px;width:820px;height:620px;background:#12171Cbd;border:1px solid #a8a39324;border-radius:8px}.mastery{position:absolute;left:32px;top:30px}.mastery strong{display:block;color:#CDA853;font-size:56px;font-weight:400}.tower{position:absolute;left:410px;top:72px}.water{position:absolute;left:0;right:0;bottom:0;height:210px;background:repeating-linear-gradient(to bottom,transparent 0px,transparent 51px,#6c9bc455 52px,transparent 54px),linear-gradient(#6c9bc418,#6c9bc42b);border-top:1px solid #6c9bc444}.boat{position:absolute;text-align:center}.boat img{display:block}.boat:after{content:"";position:absolute;left:4px;top:59px;width:78px;height:3px;border-top:1px solid #a8a39388;border-bottom:1px solid #6c9bc455;border-radius:50%}.boat small{display:block;color:#ECE5D3;font:11px system-ui;padding:0 4px;text-shadow:0 1px 3px #080D12}.rows{position:absolute;left:916px;top:100px;width:460px}.row{background:#1b222aeb;border:1px solid #a8a39324;padding:20px;margin-bottom:22px;border-radius:8px}.row h2{font-size:24px;font-weight:400}.row .track{display:block;margin:16px 0}.row small{font:13px system-ui;color:#A8A393;display:flex;gap:8px;align-items:center}.levelstrip{position:absolute;left:64px;top:742px;font:12px system-ui;color:#A8A393}.catalog{padding:36px 64px}.native{display:flex;gap:30px;align-items:end;flex-wrap:wrap;margin-top:28px}.tile{margin:0}.tile figcaption{font:12px/1.5 system-ui;color:#A8A393;margin-top:12px}.inspection{padding:40px 64px;background:#12171C}.inspection figure{margin:36px 0 64px}.inspection img{display:block;max-width:none}.inspection figcaption{font:14px system-ui;color:#A8A393;margin-bottom:18px}.scroll{overflow:auto;border-top:1px solid #a8a39322}img{object-fit:contain}
</style><header><h1>Pharos at Night · C / game icons with light</h1><p>Original vector study · proposed ships 84 × 66 · tower 120 × 340 · light track 418 × 8</p></header><main><section class="scene" aria-label="Harbour placement at 1440 by 900"><div class="nav">HEROPHILUS</div><img class="rule" src="svg/wave-rule.svg" alt="Running wave ornament"><div class="panel"><div class="mastery"><p>Overall mastery</p><strong>30%</strong><p>The tower lights from the base as you master questions.</p></div><img class="tower" src="svg/pharos-lit-2.svg" alt="Pharos, mastery level two"><div class="water"></div>'''
for s,label,x,y in [('ent','ENT',215,403),('peds','Pediatrics',555,403),('ophtho','Ophthalmology',410,457),('neuro','Neuropsychiatry',690,511)]:head+=f'<div class="boat" style="left:{x}px;top:{y}px"><img src="svg/ship-{s}.svg" alt="{label} ship"><small>{label}</small></div>'
head+='</div><div class="rows">'
for label in ['ENT','Ophthalmology','Neuropsychiatry','Pediatrics']:head+=f'<article class="row"><h2>{label}</h2><img class="track" src="svg/gauge.svg" alt="41 percent light track"><small><img src="svg/ship-mini.svg" alt="">Ships arriving for review</small></article>'
head+='</div><p class="levelstrip">Placement study · sample tracks all show 41% · complete native-size asset inventory below</p></section><section class="catalog"><h2>Every asset · display size</h2><p>All six tower exports share the same silhouette. The default tower equals level 4. Levels below progress from 0 to 4.</p><div class="native">'
for name,w,h in files:head+=f'<figure class="tile"><img src="svg/{name}" width="{w}" height="{h}" alt="{name}"><figcaption>{name} · {w} × {h}</figcaption></figure>'
head+='</div></section><section class="inspection"><h2>Every asset · 4× inspection</h2><p>Exact four-times dimensions; wide ornaments scroll horizontally.</p>'
for name,w,h in files:head+=f'<figure><figcaption>{name} · 4×</figcaption><div class="scroll"><img src="svg/{name}" width="{w*4}" height="{h*4}" alt="{name} enlarged"></div></figure>'
head+='</section></main></html>'
# Catalogue also sits on the same harbour artwork, as required for all display-size exports.
head=head.replace('.catalog{padding:36px 64px}',".catalog{padding:36px 64px;background:linear-gradient(#12171C88,#12171C88),url('ref/harbour-painting.png') center/cover}")
Path('preview.html').write_text(head,encoding='utf-8')
print('Wrote',len(files),'SVGs and preview.html')
