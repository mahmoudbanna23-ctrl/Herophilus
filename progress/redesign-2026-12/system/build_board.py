"""Offline, source-only board generator and contrast audit. Run: python build_board.py"""
from pathlib import Path
import re
import html
import json
import colorsys
from html.parser import HTMLParser

ROOT = Path(__file__).resolve().parent
def mix(a, b, t):
    a, b = a.lstrip('#'), b.lstrip('#')
    return '#' + ''.join(f'{round(int(a[i:i+2],16)*(1-t)+int(b[i:i+2],16)*t):02X}' for i in (0,2,4))
def luminance(c):
    channels = [int(c[i:i+2],16)/255 for i in (1,3,5)]
    channels = [v/12.92 if v <= .04045 else ((v+.055)/1.055)**2.4 for v in channels]
    return sum(v*w for v,w in zip(channels,(.2126,.7152,.0722)))
def contrast(a,b):
    a,b=sorted((luminance(a),luminance(b)))
    return (b+.05)/(a+.05)

BG='#12171C'; SURFACE='#1B222A'; TEXT='#ECE5D3'; MUTED='#A8A393'; GOLD='#CDA853'; BLUE='#6C9BC4'
GREEN='#6FB48E'; RED='#E0795F'
# Rotate existing material hues; retain their saturation/lightness before surface blending.
def rotate(seed, degrees):
    rgb=[int(seed[i:i+2],16)/255 for i in (1,3,5)]
    h,l,s=colorsys.rgb_to_hls(*rgb)
    return '#' + ''.join(f'{round(v*255):02X}' for v in colorsys.hls_to_rgb((h+degrees/360)%1,l,s))
PINK=rotate(RED,-35)
OLIVE=rotate(GOLD,35)
recipes=[]
def palette(light=False):
    bg=mix(TEXT,'#FFFFFF',.40) if light else BG
    surface=mix(TEXT,'#FFFFFF',.75) if light else SURFACE
    text=BG if light else TEXT
    muted=mix(BG,MUTED,.43) if light else MUTED
    p={'bg':bg,'fill-surface':surface,'tx-primary':text,'tx-muted':muted,'tx-on-brand':BG,
       'gold':GOLD,'blue':BLUE,'tx-accent':mix(GOLD,BG,.60) if light else GOLD,
       'line-subtle':mix(surface,text,.22),'line-control':mix(surface,text,.55),
       'line-focus':mix(BLUE,BG,.55) if light else mix(BLUE,TEXT,.28),
       'fill-hover':mix(surface,text,.055),'fill-pressed':mix(surface,text,.10),
       'fill-disabled':mix(surface,muted,.09),'fill-track':mix(surface,text,.70 if light else .20),
       'fill-gold-hover':mix(GOLD,TEXT,.15),'fill-gold-pressed':mix(GOLD,BG,.12),
       'fill-selected':mix(surface,BLUE,.13),
       'state-correct':mix(GREEN,BG,.58) if light else GREEN,
       'state-wrong':mix(RED,BG,.52) if light else RED,
       'fill-correct':mix(surface,GREEN,.10),'fill-wrong':mix(surface,RED,.10),
       'fill-endpoint':mix(surface,GOLD,.18),'fill-house':mix(surface,BLUE,.18),
       'fill-grade':mix(surface,PINK,.32 if light else .22),'fill-self':mix(surface,OLIVE,.32 if light else .14),
       'fill-lock':mix(GOLD,BG,.40) if light else mix(GOLD,SURFACE,.25)}
    return p
palettes={'dark':palette(),'light':palette(True)}
metrics={
 'font-display':"'GFS Didot', Georgia, 'Times New Roman', serif",'font-reading':"'Literata', Georgia, 'Times New Roman', serif",'font-ui':"'Inter', Arial, Helvetica, sans-serif",
 'radius-sm':'2px','radius-md':'6px','radius-lg':'12px','line-thin':'1px','line-strong':'2px','line-focus-width':'3px','focus-offset':'4px',
 'shadow':'none','motion-fast':'120ms','motion-normal':'180ms','motion-reduced':'0ms','ease':'cubic-bezier(0.2, 0, 0, 1)',
 'zero':'0','full':'100%','half':'50%','auto':'auto','board-width':'1440px','columns':'repeat(3, minmax(0, 1fr))','two-columns':'repeat(2, minmax(0, 1fr))',
 'swatch-columns':'repeat(4, minmax(0, 1fr))','button-columns':'140px repeat(5, minmax(0, 1fr))','flex-one':'1','regular':'400',
 'tracking':'.04em','measure':'65ch','laptop-control':'40px','touch-control':'48px','control-min':'44px','bar-height':'6px','thin-bar':'4px',
 'progress':'48%','chapter-progress':'30%','tally-columns':'repeat(10, 24px)','tile':'24px','chip-width':'40px','toggle-width':'64px',
 'figure-height':'160px','modal-width':'520px','swatch-height':'48px','mini-scale':'.5','laptop-width':'1440px','laptop-height':'900px','ipad-width':'1180px','ipad-height':'820px',
 'laptop-mini-width':'720px','laptop-mini-height':'450px','ipad-mini-width':'590px','ipad-mini-height':'410px','mini-origin':'top left','mini-margin':'80px',
 'mini-card':'680px','mini-ipad-body':'20px','scheme':'dark','outline-none':'none','fill-canvas':mix(TEXT,'#FFFFFF',.40),
}
for s in (4,8,12,16,20,24,32,40,48,64,80): metrics[f'space-{s}']=f'{s}px'
types={'wordmark':(22,1.2,400),'title':(40,1.2,400),'card':(24,1.25,400),'body':(18,1.6,400),'stem':(17,1.6,400),'ui':(16,1.5,400),'small':(14,1.5,400),'number':(60,1,400)}
for name,(size,leading,weight) in types.items():
    metrics.update({f'type-{name}-size':f'{size}px',f'type-{name}-leading':str(leading),f'type-{name}-weight':str(weight)})
def declarations(d): return '\n'.join(f'  --{k}: {v};' for k,v in d.items())
tokens='''/* Herophilus / S3. Intended families: GFS Didot display, Literata reading,
   Inter UI. No font downloads: local Georgia / Times New Roman / Arial / Helvetica.
   Text, line and fill families are independent even when values coincide.
   Light scope repeats the root tokens for this static two-theme board only. */
:root {\n'''+declarations(palettes['dark']|metrics)+'\n}\n\n:root[data-theme="light"], .theme[data-theme="light"] {\n'+declarations(palettes['light']|{'scheme':'light'})+'\n}\n\n@media (prefers-reduced-motion: reduce) {\n  :root { --motion-fast: var(--motion-reduced); --motion-normal: var(--motion-reduced); }\n}\n'

css='''
*{box-sizing:border-box}html,body{margin:var(--zero);background:var(--fill-canvas);color:var(--tx-primary)}
main{display:flow-root}
body{font-family:var(--font-ui);font-size:var(--type-ui-size);line-height:var(--type-ui-leading);font-weight:var(--type-ui-weight);font-variant-numeric:tabular-nums lining-nums}
.theme{width:var(--board-width);padding:var(--space-48) var(--space-48) var(--space-80);background:var(--bg);color:var(--tx-primary);color-scheme:var(--scheme)}
header{padding-bottom:var(--space-32);border-bottom:var(--line-strong) solid var(--line-control)}
h1,h2,h3,p,figure{margin:var(--zero)}h1,h2,h3{font-family:var(--font-display);font-weight:var(--regular)}
h1{font-size:var(--type-title-size);line-height:var(--type-title-leading)}h2{font-size:var(--type-card-size);line-height:var(--type-card-leading)}h3{font-size:var(--type-card-size);line-height:var(--type-card-leading)}
section{padding-top:var(--space-40)}section>h2{margin-bottom:var(--space-24)}p+p{margin-top:var(--space-16)}
.eyebrow,.label,small{font-size:var(--type-small-size);line-height:var(--type-small-leading);font-weight:var(--type-small-weight);color:var(--tx-muted)}
.eyebrow{letter-spacing:var(--tracking);margin-bottom:var(--space-12)}.label{display:block;margin-bottom:var(--space-8)}
.intro{margin-top:var(--space-16);max-width:var(--measure);color:var(--tx-muted)}
.grid{display:grid;grid-template-columns:var(--columns);gap:var(--space-24)}.two{grid-template-columns:var(--two-columns)}
.swatches{display:grid;grid-template-columns:var(--swatch-columns);gap:var(--space-16)}
.swatch{padding:var(--space-12);border:var(--line-thin) solid var(--line-subtle);border-radius:var(--radius-md);background:var(--fill-surface)}
.paint{height:var(--swatch-height);border-radius:var(--radius-sm);margin-bottom:var(--space-12)}.swatch strong{font-size:var(--type-small-size)}.swatch small{display:block;margin-top:var(--space-8)}
.card{background:var(--fill-surface);padding:var(--space-24);border:var(--line-thin) solid var(--line-subtle);border-radius:var(--radius-lg);box-shadow:var(--shadow)}
.row{display:flex;align-items:center;gap:var(--space-16)}.between{justify-content:space-between}.stack>*+*{margin-top:var(--space-16)}
.wordmark{font-family:var(--font-display);font-size:var(--type-wordmark-size);line-height:var(--type-wordmark-leading);font-weight:var(--type-wordmark-weight);letter-spacing:var(--tracking);color:var(--tx-accent)}
.reading{font-family:var(--font-reading);font-size:var(--type-body-size);line-height:var(--type-body-leading);font-weight:var(--type-body-weight);max-width:var(--measure);font-optical-sizing:auto}
.number{font-family:var(--font-display);font-size:var(--type-number-size);line-height:var(--type-number-leading);font-weight:var(--type-number-weight);color:var(--tx-accent)}
.type-row{display:grid;grid-template-columns:var(--two-columns);padding:var(--space-20) var(--zero);border-bottom:var(--line-thin) solid var(--line-subtle)}
.rulers{display:flex;gap:var(--space-24);align-items:flex-end;flex-wrap:wrap}.ruler{height:var(--space-16);background:var(--blue);margin-top:var(--space-8)}
.radius{width:var(--space-80);height:var(--space-80);border:var(--line-strong) solid var(--line-control);display:grid;place-items:center;background:var(--fill-surface)}
.matrix{display:grid;grid-template-columns:var(--button-columns);gap:var(--space-16);align-items:center;margin-top:var(--space-16)}
button,.button,input{font:inherit}button,.button{min-height:var(--laptop-control);padding:var(--space-8) var(--space-16);border:var(--line-thin) solid var(--line-control);border-radius:var(--radius-md);background:var(--fill-surface);color:var(--tx-primary);display:inline-flex;align-items:center;justify-content:center;gap:var(--space-8);transition:background-color var(--motion-fast) var(--ease)}
.touch button,.touch.button{min-height:var(--touch-control)}.primary{background:var(--gold);color:var(--tx-on-brand)}
.hover{background:var(--fill-hover)}.pressed{background:var(--fill-pressed)}
.primary.hover{background:var(--fill-gold-hover)}.primary.pressed{background:var(--fill-gold-pressed)}
.quiet{border-color:var(--fill-surface)}.danger{border:var(--line-strong) solid var(--line-control)}
.focus,:focus-visible{outline:var(--line-focus-width) solid var(--line-focus);outline-offset:var(--focus-offset)}
button:disabled,.disabled{background:var(--fill-disabled);color:var(--tx-muted);border-color:var(--line-subtle);cursor:default}
.gauge{height:var(--bar-height);background:var(--fill-track);border-radius:var(--radius-sm);margin:var(--space-12) var(--zero)}
.gauge span{display:block;width:var(--progress);height:var(--full);background:var(--gold);border-radius:var(--radius-sm)}
.chapter-bar{height:var(--thin-bar)}.chapter-bar span{width:var(--chapter-progress)}.accent{color:var(--tx-accent)}
.chapter{padding:var(--space-20);border:var(--line-thin) solid var(--line-subtle);border-radius:var(--radius-md);background:var(--fill-surface)}
.lock-status{display:inline-flex;align-items:center;gap:var(--space-8);color:var(--tx-muted)}.lock-marker{display:inline-block;width:var(--space-16);height:var(--space-4);background:var(--fill-lock);border-radius:var(--radius-sm)}
.chapter.disabled{background:var(--fill-disabled);color:var(--tx-muted)}.tally{display:grid;grid-template-columns:var(--tally-columns);gap:var(--space-4)}
.tile{height:var(--tile);background:var(--fill-track);border-radius:var(--radius-sm)}.tile.done{background:var(--gold)}
.question{max-width:var(--measure)}.stem{font-family:var(--font-reading);font-size:var(--type-stem-size);line-height:var(--type-stem-leading);font-weight:var(--type-stem-weight)}
.option{width:var(--full);justify-content:flex-start;min-height:var(--touch-control);padding:var(--space-16);text-align:left}
.selected{background:var(--fill-selected);border-color:var(--line-control)}.correct{background:var(--fill-correct);border-color:var(--state-correct)}.wrong{background:var(--fill-wrong);border-color:var(--state-wrong)}
.correct-mark{color:var(--state-correct)}.wrong-mark{color:var(--state-wrong)}.explanation{border-left:var(--line-focus-width) solid var(--line-control)}
.figure{height:var(--figure-height);display:grid;place-items:center;background:var(--bg);border:var(--line-thin) solid var(--line-control);border-radius:var(--radius-md)}figcaption{margin-top:var(--space-8);color:var(--tx-muted);font-size:var(--type-small-size)}
input{width:var(--full);min-height:var(--touch-control);padding:var(--space-12);color:var(--tx-primary);background:var(--fill-surface);border:var(--line-thin) solid var(--line-control);border-radius:var(--radius-md)}
input::placeholder{color:var(--tx-muted);opacity:var(--flex-one)}.check{width:var(--tile);height:var(--tile);min-height:var(--zero);accent-color:var(--gold)}
.check-demo{width:var(--tile);height:var(--tile);display:grid;place-items:center;border:var(--line-thin) solid var(--line-control);border-radius:var(--radius-sm);background:var(--gold);color:var(--tx-on-brand)}
.toggle{width:var(--toggle-width);height:var(--space-32);border:var(--line-thin) solid var(--line-control);border-radius:var(--radius-lg);padding:var(--space-4);background:var(--gold);display:flex;justify-content:flex-end}
.toggle span{width:var(--tile);height:var(--tile);border-radius:var(--radius-md);background:var(--tx-on-brand)}
.segment{display:inline-flex;gap:var(--space-4);padding:var(--space-4);border:var(--line-thin) solid var(--line-control);border-radius:var(--radius-md);background:var(--fill-surface)}
.chip{display:inline-flex;padding:var(--space-4) var(--space-12);border:var(--line-thin) solid var(--line-subtle);border-radius:var(--radius-sm);font-size:var(--type-small-size)}
.endpoint{background:var(--fill-endpoint)}.house{background:var(--fill-house)}.grade{background:var(--fill-grade)}.self{background:var(--fill-self)}
.overlay-stage{padding:var(--space-32);background:var(--fill-disabled);border-radius:var(--radius-lg)}.modal{max-width:var(--modal-width);margin:var(--zero) var(--auto)}
.toast,.tooltip{background:var(--fill-surface);border:var(--line-thin) solid var(--line-control);border-radius:var(--radius-md);padding:var(--space-16)}
.mini-wrap{box-sizing:content-box;width:var(--laptop-mini-width);height:var(--laptop-mini-height);overflow:hidden;border:var(--line-thin) solid var(--line-control);border-radius:var(--radius-lg)}
.mini-wrap.ipad{width:var(--ipad-mini-width);height:var(--ipad-mini-height)}
.mini{width:var(--laptop-width);height:var(--laptop-height);transform:scale(var(--mini-scale));transform-origin:var(--mini-origin);padding:var(--space-64);background:var(--bg)}
.ipad .mini{width:var(--ipad-width);height:var(--ipad-height)}.mini .card{max-width:var(--mini-card);margin:var(--mini-margin) var(--auto)}.ipad .reading{font-size:var(--mini-ipad-body)}
.frames{display:flex;gap:var(--space-24);align-items:flex-start}.full-button{width:var(--full)}
'''

# Every text token / fill combination allowed in these specimens is audited. This
# deliberately includes conservative combinations beyond those currently shown.
base_fills=['bg','fill-surface','fill-hover','fill-pressed','fill-disabled','fill-selected','fill-correct','fill-wrong','fill-endpoint','fill-house','fill-grade','fill-self']
pairs=[]
for tx in ['tx-primary','tx-muted']:
    pairs += [(tx,bg,4.5,'body') for bg in base_fills]
pairs += [('tx-accent',bg,4.5,'body') for bg in ['bg','fill-surface']]
pairs += [('tx-on-brand',bg,4.5,'body') for bg in ['gold','fill-gold-hover','fill-gold-pressed']]
pairs += [('state-correct','fill-correct',4.5,'body'),('state-wrong','fill-wrong',4.5,'body')]
pairs += [('line-focus',bg,3,'focus') for bg in base_fills]
pairs += [('line-control',bg,3,'control') for bg in ['bg','fill-surface','fill-hover','fill-pressed','fill-selected']]
pairs += [('gold','fill-track',3,'progress'),('fill-lock','fill-surface',3,'marker')]
results=[]
for theme,p in palettes.items():
    for fg,bg,minimum,kind in pairs:
        r=contrast(p[fg],p[bg]); results.append((theme,fg,bg,r,minimum,kind))
        assert r>=minimum, (theme,fg,bg,r,minimum)

def section(n,title,body): return f'<section><h2>{n:02d} / {title}</h2>{body}</section>'
def bar(thin=False): return f'<div class="gauge {"chapter-bar" if thin else ""}" role="img" aria-label="{30 if thin else 48}% complete"><span></span></div>'
def card(label,body,extra=''): return f'<article><span class="label">{label}</span><div class="card stack {extra}">{body}</div></article>'
def button(text,cls='',disabled=False): return f'<button type="button" class="{cls}" {"disabled" if disabled else ""}>{text}</button>'
def swatches(theme):
    p=palettes[theme]; out=[]
    for token,value in p.items():
        lines=[]
        for th,fg,bg,r,minimum,kind in results:
            if th==theme and ((token==bg) or (token==fg and not token.startswith('fill-'))):
                lines.append(f'--{fg} / --{bg}: <b>{r:.2f}:1</b> ({kind}, ≥{minimum:g})')
        if not lines:
            lines=['Decorative fill / rule; no text placed on this token.']
        out.append(f'<div class="swatch"><div class="paint" style="background:var(--{token})"></div><strong>--{token} · {value}</strong><small>'+ '<br>'.join(lines)+'</small></div>')
    return '<p class="intro">Ratios use sRGB relative luminance. Text ≥4.5:1; focus and control boundaries ≥3:1. Each permitted text/fill pairing is listed beside its swatch. Progress fill/track and locked markers also meet ?3:1; decorative rules are not control boundaries.</p><div class="swatches">'+''.join(out)+'</div>'

def components(theme):
    sections=[section(1,'Colour / independent roles',swatches(theme))]
    examples=[('wordmark','HEROPHILUS','GFS Didot · display'),('title','A quieter place to study','GFS Didot · display'),('card','Chapters and question banks','GFS Didot · display'),('body','Read at your own pace. Return to the explanation when you need it.','Literata · reading'),('small','Question bank · 46 questions','Inter · UI'),('number','30%','Inter for timers; Didot for mastery')]
    rows=''
    for k,sample,family in examples:
        size,lh,w=types[k]; cls={'body':'reading','small':'label','number':'number','wordmark':'wordmark'}.get(k,'')
        style=f'font-size:var(--type-{k}-size);line-height:var(--type-{k}-leading);font-weight:var(--type-{k}-weight);font-family:var(--font-display)' if k in ('title','card') else ''
        rows+=f'<div class="type-row"><div><strong>{k.title()}</strong><p class="label">{family} · {size}px / {lh} · {w}</p></div><div class="{cls}" style="{style}">{sample}</div></div>'
    sections.append(section(2,'Type / Pair A', '<p class="intro">Intended: GFS Didot, Literata, Inter. Local fallbacks: Georgia / Times New Roman; Arial / Helvetica. Reading measure 65ch. All counts and timers use tabular lining figures.</p>'+rows+'<p class="intro">Quiz stem 17px / 1.6. Reading 18px / 1.6 on laptop; 20px / 1.6 on iPad. UI 16px / 1.5. Timer uses Inter at 16px; the 60px display number is mastery only.</p>'))
    rulers=''.join(f'<div><small>{s}px</small><div class="ruler" style="width:var(--space-{s})"></div></div>' for s in (4,8,12,16,20,24,32,40,48,64,80))
    radii=''.join(f'<div class="radius" style="border-radius:var(--radius-{name})">{v}px</div>' for name,v in [('sm',2),('md',6),('lg',12)])
    sections.append(section(3,'Spacing / corners',f'<div class="rulers">{rulers}</div><div class="row" style="margin-top:var(--space-32)">{radii}<p class="label">2: bars, tags, tiles · 6: controls, rows · 12: cards, modal<br>Hairlines 1px · emphasis 2px · focus 3px with 4px offset · shadows none</p></div>'))
    matrices=''
    for size in ('Laptop · 40px','iPad touch · 48px'):
        matrices+=f'<h3 style="margin-top:var(--space-32)">{size}</h3><div class="matrix {"touch" if "iPad" in size else ""}"><span class="label">Component</span>'+''.join(f'<small>{s}</small>' for s in ('Default','Hover','Pressed','Focus','Disabled'))
        for label,cls,text in [('Primary','primary','Continue'),('Secondary','','Save note'),('Quiet / text','quiet','View chapter'),('Danger','danger','End session')]:
            matrices+=f'<small>{label}</small>'+''.join(button(text,cls+' '+state,state=='disabled') for state in ('','hover','pressed','focus','disabled'))
        matrices+='</div>'
    sections.append(section(4,'Buttons / visible state specimens',matrices+'<p class="intro">Danger uses a strong neutral outline and explicit action wording. Red is reserved for wrong answers. Disabled controls retain readable text; these states are static examples, not an application workflow.</p>'))
    subject='<div class="row between"><h3>ENT</h3><small>2,240 questions</small><span class="accent">48% lit</span></div>'+bar()+'<p class="label">14 ships arriving for review</p>'
    cont='<h3>Continue where you left off</h3><p class="label">ENT · Otalgia · question 20 of 46</p>'+button('Continue','primary full-button touch')
    chapters='<div class="chapter"><div class="row between"><strong>Otalgia</strong><small>46 questions · 30%</small></div>'+bar(True)+'</div><div class="chapter locked"><div class="row between"><strong>Unavailable chapter</strong><small class="lock-status"><span class="lock-marker" aria-hidden="true"></span>Locked</small></div><p>Not available in this collection · 0 questions</p></div><div class="chapter disabled"><strong>Empty chapter</strong><p>No questions added · progress unavailable</p></div>'
    sections.append(section(5,'Cards / catalogue', '<div class="grid two">'+card('Subject card · home proportions',subject)+card('Continue card',cont)+'</div><div style="margin-top:var(--space-24)"><span class="label">Chapter rows · available / locked / empty</span><div class="stack">'+chapters+'</div></div>'))
    tally='<div class="tally">'+''.join(f'<span class="tile {"done" if i<6 else ""}"></span>' for i in range(10))+'</div><p>6 of 10 answered</p>'
    sections.append(section(6,'Progress / no loss states','<div class="grid">'+card('Home gauge · flat 48% fill',bar()+'<p>48% lit</p>')+card('Chapter bar · 4px',bar(True)+'<p>30% complete</p>')+card('Session tally · one tile per answer',tally)+'</div><p class="intro">Home gauge keeps the gold track treatment with a flat endpoint and corrected 2px corners. Session tiles count answered questions, regardless of outcome.</p>'))
    opts=''
    for name,cls,text in [('Default','','A · First answer option'),('Hover','hover','B · Second answer option'),('Selected','selected','C · Selected answer'),('Correct','correct','D · Correct answer'),('Wrong','wrong','E · Your answer — incorrect'),('Disabled after answer','disabled','F · Other answer — unavailable')]:
        mark='<span class="correct-mark">✓</span> ' if cls=='correct' else '<span class="wrong-mark">×</span> ' if cls=='wrong' else ''
        opts+=f'<div><span class="label">Answer option / {name}</span>'+button(mark+text,'option '+cls,cls=='disabled')+'</div>'
    question='<div class="row between"><span>Question counter · 20 / 46</span><span>Timer · 02:46</span></div><div class="card stack"><span class="label">Question stem block</span><p class="stem">This space holds the question stem exactly as supplied by the source. Keep the reading column narrow and the answer choices directly below it.</p><p class="label">Layout specimen only · no clinical content</p></div>'+opts
    explanation='<h3>Explanation</h3><p class="reading">Show the source explanation after answering in tutor mode. Explain each distractor separately. In timed mode, show explanations after the test.</p><p class="label">A · Rationale placeholder<br>B · Rationale placeholder<br>C · Rationale placeholder</p>'
    figure='<figure><div class="figure"><span class="label">Source figure placeholder</span></div><figcaption>Figure frame / caption · modality and view only when supplied.</figcaption></figure>'
    sections.append(section(7,'Question / one reading column','<div class="grid two"><div class="stack question">'+question+'</div><div class="stack">'+card('Explanation box',explanation,'explanation')+card('Figure frame and caption',figure)+'<p class="label">Selected, correct and wrong states have explicit labels. Colour is supplementary. Disabled-after-answer text remains legible.</p></div></div>'))
    prefix=theme
    forms=f'<div class="grid two">'+card('Text input',f'<label for="{prefix}-note">Note title</label><input id="{prefix}-note" value="Otalgia revision">')+card('Search field',f'<label for="{prefix}-search">Search chapters</label><input type="search" id="{prefix}-search" placeholder="Search by chapter title">')+card('Checkbox / checked specimen','<div class="row"><span class="check-demo" role="img" aria-label="Checked">✓</span><span>Include previously answered</span></div><p class="label">44px minimum interaction wrapper in product</p>')+card('Toggle / on specimen','<div class="row"><span class="toggle" role="img" aria-label="On"><span></span></span><span>Show explanations · On</span></div><p class="label">48px interaction wrapper; 32px visual track</p>')+'</div>'
    forms+='<div class="stack" style="margin-top:var(--space-24)"><span class="label">Segmented control / Tutor selected</span><div class="segment touch">'+button('Tutor · selected','selected')+button('Timed')+'</div><span class="label">Bank tags / muted semantic fills</span><div class="row"><span class="chip endpoint">Endpoint</span><span class="chip house">House</span><span class="chip grade">Grade Gain</span><span class="chip self">Self assessment</span></div></div>'
    sections.append(section(8,'Forms / restrained signals',forms))
    modal='<span class="label">Modal / end session</span><div class="overlay-stage"><div class="card modal stack"><h3>End this session?</h3><p>Your answers will be saved. You can return from the subject page.</p><div class="row">'+button('Keep studying','primary touch')+button('End session','danger touch')+'</div></div></div>'
    sections.append(section(9,'Overlays / in-flow specimens','<div class="grid two"><div>'+modal+'</div><div class="stack"><span class="label">Toast</span><div class="toast row between"><span>Note saved</span>'+button('Dismiss','quiet')+'</div><span class="label">Tooltip</span><div class="tooltip">Flag this question · F</div><p class="label">Opaque surfaces. No blur, translucent cards or motion loops. Production modal requires focus trapping and focus return; this is a static composition.</p></div></div>'))
    frames=''
    for device,dim in [('laptop','1440 × 900'),('ipad','1180 × 820')]:
        frames+=f'<div><span class="label">{"iPad" if device=="ipad" else "Laptop"} / {dim} / 50%</span><div class="mini-wrap {device}"><div class="mini"><header class="row between"><span class="wordmark">HEROPHILUS</span><span>Subjects · Review · Settings</span></header><div class="card stack"><span class="label">ENT / Otalgia</span><h1>Review the chapter</h1><p class="reading">A plain surface, a measured reading column and a single next action. The harbour painting belongs only on Home.</p>'+bar(True)+button('Continue studying','primary touch')+'</div></div></div></div>'
    sections.append(section(10,'Study surfaces / calm at device scale','<div class="frames">'+frames+'</div>'))
    return f'<div class="theme" data-theme="{theme}"><header><p class="eyebrow">HEROPHILUS / S3 / DESIGN SYSTEM</p><h1>{theme.title()} · Alexandria, distilled</h1><p class="intro">A static component library for study. Gold, serif headings and flat surfaces from the approved home. No painting on study screens.</p></header>'+''.join(sections)+'</div>'

document='<!doctype html>\n<html lang="en">\n<head><meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n<title>Herophilus · Design system board</title>\n<link rel="stylesheet" href="tokens.css">\n<style>'+css+'</style>\n</head>\n<body><main>'+components('dark')+components('light')+'</main></body>\n</html>\n'
notes='''# S3 — Herophilus design system

Static board awaiting human review. No rendering or visual inspection was performed. Source checks and mathematical contrast calculations only; no claim of clinical or visual verification.

## Decisions

- Read the approved icons-c-flat/index.html and all SVG sources, research-spec.md, the supplied rendered home reference and ../../../style/*.md. No network, git, app access or scanned-page handling.
- Preserved the dark palette exactly. Study screens are opaque, plain and flat. No painting, texture, blur, glow, people, faces or emoji. Textual check and cross symbols are state indicators, not emoji.
- Pair A: GFS Didot display, Literata reading, Inter UI. Local fallback fonts only; no @font-face or download. Font metrics await review when intended files are available.
- 18px/1.6 reading, 17px/1.6 stem, 20px/1.6 iPad reading; 65ch reading measure. Counts/timers have tabular-nums lining-nums. Mastery uses the 60px serif number; timers use UI type.
- Radius is exactly 2 / 6 / 12px. Spacing uses multiples of 4. Laptop buttons 40px; iPad buttons and options 48px. Checkbox and switch are labelled static specimens; product hit wrappers must be at least 44px.
- Text (--tx-*), borders (--line-*) and raised fills (--fill-*) are independent semantic families. Never substitute one for another just because their hex values coincide.
- Gold remains #CDA853 in both themes. Dark ink #12171C is selected for gold fills by calculation. Light accent text uses a dark gold-derived tone; bright gold itself is not used for light-theme text.
- Correct/wrong use the research verdigris and terracotta seeds and explicit state labels. Danger uses a strong neutral outline to reserve red for wrong answers. Grade Gain pink is a muted mixture, not a new vivid accent.
- Native-looking flat gold gauge preserves the home's fill percentage. Removed its gradient glow and changed the 3px rounding to 2px. Tally counts answers without punishing wrong outcomes.
- Tutor explanation follows the options; timed explanations wait until completion. No real clinical question or answer key is invented.
- Laptop miniature is 1440×900 at transform scale(.5), with a 720×450 wrapper. iPad is 1180×820 at .5, with a 590×410 wrapper. Both fit beside each other on the 1440px board.
- Light overrides contain custom-property declarations only. The additional .theme[data-theme="light"] selector shares exactly the root theme values so both themes appear in one static file. No component CSS is duplicated by theme.
- No shadows. Short 120/180ms token budget; reduced motion sets both durations to 0ms. No looping effects.
- Overlays are intentionally in normal document flow; no application behaviour, focus trap, persistence or modal dismissal logic is shipped.

## Home drift and corrections

| Approved source | Drift | Board |
|---|---|---|
| mastery, subject, continue | radius 10px | 12px |
| continue button | radius 5px | 6px |
| due badge, ship captions | radius 4px | 2px tags / 6px controls |
| SVG gauge track and fill | rx 3px | 2px |
| continue button | height 43px | 40px laptop, 48px iPad |
| cards | near-opaque alpha fills over painting | opaque surface |
| gauge tip | radial glow | flat endpoint |
| score | lining-nums only | tabular-nums lining-nums |

## Colour derivation

All blends are rounded per sRGB channel, not optical or linear-light blends. Contrast calculation subsequently linearises sRGB. Base seeds are the six owner colours. White is used solely as a neutral lightening endpoint for the cream, never as a standalone UI colour. The two research state seeds are #6FB48E and #E0795F. Every output colour appears in tokens.css and the board swatches.

- Dark bg/surface/primary/muted/gold/blue: exact owner colours.
- Light bg = cream → white 40%; surface = cream → white 75%; primary = dark bg; muted = dark bg → owner muted 43%.
- Light accent text = gold → dark bg 60%; dark accent text = gold.
- Subtle line = surface → primary 22%; control line = surface → primary 55%.
- Focus = blue → cream 28% dark, blue → dark bg 55% light.
- Hover/pressed: surface toward primary 5.5%/10%; disabled: surface toward muted 9%; track: surface toward primary 20% dark / 70% light.
- Gold hover = gold → cream 15%; pressed = gold → dark bg 12%.
- Selected = surface → blue 13%; correct/wrong fill = surface → corresponding state seed 10%.
- Correct/wrong foreground in light = state seed → dark bg 58%/52%; dark = original seeds.
- Endpoint: surface toward gold 18%; House: surface toward blue 18%. Grade Gain: terracotta HLS hue rotated -35 degrees toward rose, then blended into surface 22% dark / 32% light. Self assessment: gold HLS hue rotated +35 degrees toward olive, then blended into surface 14% dark / 32% light. Bank hues follow the Round 2 owner request.
- Locked marker: gold toward surface 25% dark; gold toward dark bg 40% light. Exposed page canvas uses the light background.

## Contrast ledger

Reproduce with `python build_board.py` (offline; writes only beside this script). WCAG contrast = (Llighter + 0.05)/(Ldarker + 0.05). sRGB channels use the 0.04045 threshold, division by 12.92 below it, and exponent 2.4 above it; luminance weights 0.2126, 0.7152, 0.0722. Decisions use unrounded ratios; display uses two decimals. Body text threshold 4.5:1 is applied to all text, including large text (whose minimum would be 3:1). Focus/control boundaries use 3:1. Disabled text also meets 4.5:1 voluntarily. Chips' nonessential borders and dividers are exempt; they never carry the sole indication of a control or outcome.

The ledger includes conservative text/fill combinations beyond the actual specimens so variants do not silently create unmeasured pairs. Focus is offset by 4px, adjoining the parent background/surface rather than the gold fill.

| Theme | Foreground | Background | Ratio | Required | Role |
|---|---|---|---:|---:|---|
'''
notes+='\n'.join(f'| {th} | --{fg} {palettes[th][fg]} | --{bg} {palettes[th][bg]} | {r:.2f}:1 | {minimum:g}:1 | {kind} |' for th,fg,bg,r,minimum,kind in results)
notes+='''

## Remaining review

No unresolved design choice prevented this board. Human review still needed for overall appearance, fallback-font wrapping, intended font metrics, exact visual fit, iPad touch ergonomics and assistive-technology interaction in later implementation. No screenshot or browser rendering is claimed. The board is deliberately 1440px fixed width; phone layout is a later screen concern.

## Source check results

'''

# Source-only checks: no browser, no render, no external libraries.
defined=set(re.findall(r'--([\w-]+)\s*:',tokens))
used=set(re.findall(r'var\(--([\w-]+)\)',document))
assert not (used-defined), used-defined
assert re.search(r'<head>\s*<meta charset="utf-8">',document)
assert not re.search(r'#[0-9a-fA-F]{3,8}\b',css)
assert not re.search(r'https?://|@import|@font-face',document+tokens)
light_block=re.search(r':root\[data-theme="light"\][^{]*\{([^}]+)\}',tokens).group(1)
assert all(re.match(r'\s*--[\w-]+\s*:',line) for line in light_block.split(';') if line.strip())
assert set(re.findall(r'--radius-\w+:\s*(\d+)px',tokens))=={'2','6','12'}
assert not re.search(r'<script\b',document)
allowed=set(v.upper() for p in palettes.values() for v in p.values()) | {metrics['fill-canvas']}
assert set(re.findall(r'#[0-9A-Fa-f]{6}',tokens)) <= allowed
class StructureCheck(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack=[]; self.ids=set(); self.sections=0; self.themes=[]; self.resources=[]
    def handle_starttag(self,tag,attrs):
        attrs=dict(attrs)
        if tag not in {'meta','link','input','br','hr','img','source','wbr','area','base','col','embed','param','track'}:
            self.stack.append(tag)
        if 'id' in attrs:
            assert attrs['id'] not in self.ids
            self.ids.add(attrs['id'])
        if tag=='section': self.sections+=1
        if 'data-theme' in attrs: self.themes.append(attrs['data-theme'])
        for k in ('src','href'):
            if k in attrs: self.resources.append(attrs[k])
    def handle_endtag(self,tag):
        assert self.stack and self.stack.pop()==tag, tag
structure=StructureCheck(); structure.feed(document); structure.close()
assert not structure.stack
assert structure.sections==20 and structure.themes==['dark','light']
assert structure.resources==['tokens.css']
# All scalar CSS style values must be token references; structural keywords are allowed.
style_values=css+'\n'+'\n'.join(re.findall(r'style="([^"]*)"',document))
assert not re.search(r'(?<![\w-])\d+(?:\.\d+)?(?:px|rem|em|ms|%|vh|vw)\b',style_values)
for text in (tokens,document,notes): text.encode('utf-8',errors='strict').decode('utf-8',errors='strict')
report={'variable_references':len(used),'defined_tokens':len(defined),'missing_tokens':[], 'contrast_pairs':len(results),'contrast_failures':0,'strict_utf8':True,'charset_first':True,'light_declarations_only':True,'radius_scale':[2,6,12],'balanced_html':True,'unique_ids':True,'sections_per_theme':10,'external_resources':0,'literal_style_dimensions':0,'rendered':False}
notes+='\n'.join(f'- {k}: {v}' for k,v in report.items())+'\n'
notes+='''
## Round 2

- Separated Grade Gain (muted rose) and Self assessment (muted olive) in both themes. Updated the swatch ratios and full contrast ledger above.
- Corrected both miniature labels to iPad.
- Locked rows now use the surface fill with a short flat gold-muted bar and explicit muted Locked text. Empty rows retain the greyed disabled fill and no-questions wording.
- Darkened the light progress track; gold stays #CDA853. Gauge, chapter bar and tally share this token.
- Set the page canvas to the light background and made main a flow root so the page ends on light, including any exposed canvas below the final section.
- Updated the generator so subsequent offline runs retain all five fixes. Source checks only; no rendering, git, network or deletes. Visual appearance awaits human review.

| Theme | Grade primary / muted text | Self primary / muted text | Gold / track |
|---|---:|---:|---:|
'''
for theme,p in palettes.items():
    notes+=f"| {theme} | {contrast(p['tx-primary'],p['fill-grade']):.2f}:1 / {contrast(p['tx-muted'],p['fill-grade']):.2f}:1 | {contrast(p['tx-primary'],p['fill-self']):.2f}:1 / {contrast(p['tx-muted'],p['fill-self']):.2f}:1 | {contrast(p['gold'],p['fill-track']):.2f}:1 |\n"
notes+='\nRound 2 source checks: '+json.dumps(report,sort_keys=True)+'\n'

for name,content in [('tokens.css',tokens),('index.html',document),('NOTES.md',notes)]:
    (ROOT/name).write_text(content,encoding='utf-8',newline='\n')
    (ROOT/name).read_bytes().decode('utf-8',errors='strict')
print(json.dumps(report,indent=2))
