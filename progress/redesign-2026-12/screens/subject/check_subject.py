from pathlib import Path
from html.parser import HTMLParser
import re,json
base=Path(__file__).parent
tokens=(base/'../../system/tokens.css').resolve().read_text(encoding='utf-8')
defs=set(re.findall(r'(--[\w-]+)\s*:',tokens))
css=(base/'subject.css').read_text(encoding='utf-8-sig')
class Check(HTMLParser):
 def __init__(self):super().__init__();self.stack=[];self.ids=[];self.chapters=[];self.headfirst=None;self.inhead=False
 def handle_starttag(self,t,a):
  a=dict(a)
  if self.inhead and self.headfirst is None:self.headfirst=(t,a)
  if t=='head':self.inhead=True
  if 'id' in a:self.ids.append(a['id'])
  if 'data-chapter' in a:self.chapters.append(a['data-chapter'])
  if t not in ['meta','link','br','hr','img','input']:self.stack.append(t)
 def handle_endtag(self,t):
  assert self.stack and self.stack.pop()==t,t
  if t=='head':self.inhead=False
def luminance(value):
 channels=[int(value[i:i+2],16)/255 for i in (1,3,5)]
 return sum(w*(c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4) for w,c in zip((.2126,.7152,.0722),channels))
def contrast(a,b):
 x,y=sorted((luminance(a),luminance(b)))
 return (y+.05)/(x+.05)
palette={}
for theme,block in zip(('dark','light'),re.findall(r'(?:^|\n)(?::root \{|:root\[data-theme="light"\], \.theme\[data-theme="light"\] \{)(.*?)\n}',tokens,re.S)):
 values=dict(re.findall(r'(--[\w-]+):\s*(#[0-9A-Fa-f]{6})',block))
 ratios={key:contrast(values[key],values['--fill-self']) for key in ('--tx-primary','--tx-muted')}
 assert all(r>=4.5 for r in ratios.values()),ratios
 palette[theme]={'fill_self':values['--fill-self'],'text_contrast':{k:round(v,2) for k,v in ratios.items()},'endpoint_fill_ratio':round(contrast(values['--fill-self'],values['--fill-endpoint']),2)}
assert len(palette)==2
results={}
for f in ['laptop.html','ipad-landscape.html','ipad-portrait.html']:
 s=(base/f).read_bytes().decode('utf-8');p=Check();p.feed(s)
 assert not p.stack
 assert p.headfirst==('meta',{'charset':'utf-8'})
 assert len(p.ids)==len(set(p.ids))
 assert len(p.chapters)==60 and len(set(p.chapters))==60
 assert re.search(r'<div class="back-actions"><button[^>]*>← Dashboard</button><button[^>]*>Open saved mock exam</button></div>',s)
 assert s.count('Theory · Locked')==1
 group_blocks=re.findall(r'<section class="group".*?</section>',s)
 assert len(group_blocks)==22
 singles=0
 for group in group_blocks:
  n=group.count('data-chapter=')
  assert ('class="group-heading"' in group)==(n>1)
  singles+=n==1
 progress=[int(x) for x in re.findall(r'answered · (\d+)%',s)]
 assert 0 in progress and progress.count(100)==4 and len(set(progress))>20
 accuracy=set(re.findall(r'(\d+)% accuracy',s))
 assert len(accuracy)>15
 refs=set(re.findall(r'var\((--[\w-]+)',s+css));assert not refs-defs,refs-defs
 assert not re.search(r'#[0-9a-fA-F]{3,8}\b|\b(?:rgb|rgba|hsl|hsla)\(',s+css)
 assert '<script' not in s and 'https://' not in s
 if f.startswith('ipad'):
  assert 'touch' in s and '.touch button{min-height:var(--touch-control)}' in css
  assert re.search(r'--touch-control:\s*48px',tokens)
 results[f]={'strict_utf8':True,'charset_first':True,'balanced_html':True,'unique_ids':True,'chapters':len(p.chapters),'undefined_vars':sorted(refs-defs),'saved_mock_beside_dashboard':True,'theory_status_count':1,'single_chapter_groups_without_heading':singles,'distinct_progress_values':len(set(progress)),'complete_chapters':progress.count(100),'self_palette':palette,'colour_literals':0,'script_tags':0,'touch_min_height_css':48 if f.startswith('ipad') else 40}
(base/'source-checks.json').write_text(json.dumps(results,indent=2)+'\n',encoding='utf-8')
print(json.dumps(results,indent=2))
