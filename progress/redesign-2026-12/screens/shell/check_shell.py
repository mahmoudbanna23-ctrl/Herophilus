"""Source-only acceptance checks. Never opens a browser or reads app/."""
from pathlib import Path
import sys,re,json,math
sys.dont_write_bytecode=True
from build_shell import ROOT,PAGES,FAMILIES,capture,clean,inventory,adapt_source,style_class,STYLE_RULES
from html.parser import HTMLParser

errors=[]
def require(ok,msg):
 if not ok:errors.append(msg)
def declarations(text):return dict(re.findall(r'(--[\w-]+)\s*:\s*([^;{}]+)',text))
def tokens(paths,theme):
 out={}
 for path in paths:
  text=path.read_text(encoding='utf-8')
  for selector,body in re.findall(r'([^{}]+)\{([^{}]*)\}',text):
   if ':root' not in selector:continue
   if 'data-family' in selector:continue
   if 'data-theme' in selector and theme!='light':continue
   out.update(declarations(body))
 return out
def resolve(t,key):
 value=t[key].strip()
 for _ in range(12):
  if not value.startswith('var('):return value
  value=t[value[4:-1]].strip()
 raise ValueError('Token cycle: '+key)
def lum(s):
 require(bool(re.fullmatch(r'#[\da-fA-F]{6}',s)),'Non-opaque colour in contrast pair: '+s)
 rgb=[int(s[i:i+2],16)/255 for i in (1,3,5)]
 return sum(w*(v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4) for v,w in zip(rgb,[.2126,.7152,.0722]))
def ratio(a,b):
 x,y=sorted((lum(a),lum(b)));return (y+.05)/(x+.05)
class Page(HTMLParser):
 def __init__(self):super().__init__();self.links=[];self.refs=[];self.templates={};self.active=None;self.depth=0;self.parts=[];self.buttons=[];self.button=None;self.inline=[]
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if tag=='link':self.links.append(a['href'])
  if tag in ('img','iframe'):self.refs.append(a['src'])
  if 'style' in a:self.inline.append(a['style'])
  if tag=='template':self.active=a['data-source-state'];self.parts=[];return
  if self.active is not None:self.parts.append(self.get_starttag_text())
  if tag=='button':self.button=[a,[]]
 def handle_endtag(self,tag):
  if tag=='template':self.templates[self.active]=''.join(self.parts);self.active=None;return
  if self.active is not None:self.parts.append('</'+tag+'>')
  if tag=='button' and self.button is not None:self.buttons.append(self.button);self.button=None
 def handle_data(self,data):
  if self.active is not None:self.parts.append(data)
  if self.button is not None:self.button[1].append(data)

def main():
 raw=capture()
 require(len(PAGES)==20,'Expected 20 named pages')
 css=(ROOT/'shell.css').read_text(encoding='utf-8')
 require('white-space: nowrap' in css,'Button nowrap missing')
 require('min-height: 48px' in css and 'min-width: 48px' in css,'48px target declarations missing')
 require(not re.search(r'(?:animation|transition|backdrop-filter)\s*:',css),'Motion or blur declaration')
 require(not re.search(r'#[0-9a-fA-F]{3,8}\b|\b(?:rgba?|hsla?)\(',css),'Stray colour literal in shell.css')
 require(all(v.strip() in ['var(--radius-sm)','var(--radius-md)','var(--radius-lg)'] for v in re.findall(r'border-radius\s*:\s*([^;}]+)',css)),'Invalid radius')
 try:
  from PIL import ImageFont
  fontpath=Path('C:/Windows/Fonts/arial.ttf')
  fonts={n:ImageFont.truetype(str(fontpath),n) for n in (14,16)}
 except Exception:
  fonts={}
  require(False,'Arial font measurement unavailable; cannot check label budgets')
 for name,(family,state,variants) in PAGES.items():
  file=ROOT/(name+'.html');require(file.is_file(),'Missing '+file.name)
  if not file.is_file():continue
  text=file.read_text(encoding='utf-8');page=Page();page.feed(text)
  paths=[(ROOT/link).resolve() for link in page.links]
  require(page.links[0]=='../../system/tokens.css',name+': base token order')
  if FAMILIES[family]:require(page.links[1]==FAMILIES[family],name+': family token order')
  for ref in page.links+page.refs:
   require(not re.match(r'https?:|data:',ref),name+': external/embedded asset '+ref)
   require((ROOT/ref).is_file(),name+': missing asset '+ref)
  require(not page.inline,name+': unexpected inline CSS')
  loaded='\n'.join(p.read_text(encoding='utf-8') for p in paths)
  defined=set(re.findall(r'(--[\w-]+)\s*:',loaded))
  used=set(re.findall(r'var\((--[\w-]+)',loaded+text))
  require(not used-defined,name+': undefined variables '+str(sorted(used-defined)))
  require(not re.search(r'#[\da-fA-F]{3,8}\b|\b(?:rgba?|hsla?)\(',re.sub(r'<script>.*?</script>','',text,flags=re.S)),name+': stray colours')
  require(not re.search('[\U0001F300-\U0001FAFF\u2600-\u26ff]',text),name+': emoji')
  for key in [state]+variants:
   require(key in page.templates,name+': missing state '+key)
   if key not in page.templates:continue
   expected=inventory(adapt_source(raw[key]));actual=inventory(page.templates[key])
   require(' '.join(expected.words)==' '.join(actual.words),name+': source wording differs for '+key)
   # Compare controls to normalized source, including accessible labels added to icon-only controls.
   normalized=clean(raw[key])
   # Every retained styled source element must carry its replacement class,
   # and that class must have the exact token-normalized CSS declaration.
   styles=re.findall(r'style="([^"]*)"',adapt_source(raw[key]))
   for style in styles:
    cls=style_class(style)
    require(page.templates[key].count(cls)==styles.count(style),name+': dropped or duplicated style replacement '+cls)
    require('.'+cls+' { '+STYLE_RULES[cls]+'; }' in loaded,name+': missing style replacement rule '+cls)
   norm=inventory(normalized)
   require(norm.controls==actual.controls,name+': source control inventory differs for '+key)
  require('<div id="state-content" data-source-state="'+state+'">'+clean(raw[state])+'</div>' in text,name+': visible default differs from source output')
  if state in ('jump','report','mock-resume','toast'):
   require('../question/laptop-unanswered.html' in page.refs,name+': approved backdrop missing')
  if state=='profile-edit':
   portraits={'ref/av/'+p.name for p in (ROOT/'ref/av').glob('*.jpg')}
   require(len(portraits)==8,name+': expected eight supplied portraits')
   require(portraits.issubset(set(page.refs)),name+': unreferenced portraits '+str(sorted(portraits-set(page.refs))))
   require('missing-portrait' not in text,name+': blank portrait placeholder')
  if state=='toast':
   require(not re.search(r'class="[^"\n]*(?:overlay|scrim)',text),name+': toast has a scrim')
  if state=='case':
   for key in [state]+variants:
    markup=page.templates[key]
    require('class="case-layout"' in markup and '<aside class="qactions"' in markup,name+': case action card missing '+key)
    require(len(re.findall(r'>\u2190</button>',markup))==1,name+': expected one back control '+key)
  if state in ('jump','schedule','flagged'):
   marker='ch-dot' if state=='flagged' else 'sw'
   require(re.search(r'class="'+marker+r' source-style-',page.templates[state]) is not None,name+': semantic marker replacement missing')
  for attrs,chunks in page.buttons:
   label=' '.join(''.join(chunks).split());cls=attrs.get('class','')
   size=14 if 'conf-b' in cls or 'ch-row' in cls else 16
   # Budgets are content widths after padding, gaps and sibling allocation.
   budget=626 if 'conf-b' in cls else 860 if 'ch-row' in cls else 580
   if 'pcard' in cls:budget=124
   if 'qg' in cls:budget=42
   if fonts:require(fonts[size].getlength(label)<=budget,name+': label exceeds source width budget: '+label)
 table=['| Family / theme | Pair | Ratio | Minimum |','|---|---|---:|---:|']
 for family in FAMILIES:
  paths=[ROOT/'../../system/tokens.css']+([ROOT/FAMILIES[family]] if FAMILIES[family] else [])+[ROOT/'tokens-shell.css']
  for theme in ['dark','light']:
   t=tokens(paths,theme)
   action='--blue' if family=='marble' else '--gold'
   pairs=[]
   for bg in ['--bg','--fill-surface','--fill-hover','--fill-selected']:
    for tx in ['--tx-primary','--tx-muted']:pairs.append((tx,bg,4.5))
   pairs += [('--tx-accent','--bg',4.5),('--tx-accent','--fill-surface',4.5),('--tx-on-brand',action,4.5)]
   for bg in ['--bg','--fill-surface','--fill-hover','--fill-selected']:
    pairs += [('--line-control',bg,3),('--line-focus',bg,3)]
   for bg in ['--bg','--fill-surface']:
    for fg in ['--state-correct','--state-wrong']:
     pairs.append((fg,bg,4.5))
   pairs += [('--state-wrong','--fill-wrong',4.5),('--state-correct','--fill-correct',4.5)]
   if family=='marble':
    for bg in ['--fill-correct','--fill-wrong']:pairs.append(('--tx-primary',bg,4.5))
    for marker in ['--gold','--state-correct','--state-wrong','--line-focus']:pairs.append((marker,'--fill-surface',3))
   # The contrasting border, not the gold fill, defines light-theme action boundaries.
   for fg,bg,minimum in pairs:
    r=ratio(resolve(t,fg),resolve(t,bg));require(r>=minimum,f'{family}/{theme} {fg}/{bg} = {r:.2f} < {minimum}')
    table.append(f'| {family} / {theme} | {fg} / {bg} | {r:.2f}:1 | {minimum}:1 |')
 for key,n in [('figure',150),('gate',200),('confetti',250),('modal',300),('toast',400)]:
  require(re.search(r'--z-'+key+r':\s*'+str(n)+r'\s*;', (ROOT/'tokens-shell.css').read_text()),'Layer order '+key)
 notes=ROOT/'NOTES.md';txt=notes.read_text(encoding='utf-8')
 block='<!-- CONTRAST -->\n\n'+'\n'.join(table)+'\n\n<!-- END CONTRAST -->'
 txt=re.sub(r'<!-- CONTRAST -->(?:.*?<!-- END CONTRAST -->)?',lambda _:block,txt,count=1,flags=re.S)
 notes.write_text(txt,encoding='utf-8')
 report={'status':'FAIL' if errors else 'PASS','pages':len(PAGES),'source_states':len(raw),'rendered':False,'font_measurement':'Arial 14/16 px via Pillow' if fonts else 'unavailable','errors':errors}
 (ROOT/'source-checks.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
 print(json.dumps(report,indent=2))
 return bool(errors)
if __name__=='__main__':raise SystemExit(main())
