"""Source-only assertions; never starts a browser or renders."""
import sys
sys.dont_write_bytecode = True
from pathlib import Path
from html.parser import HTMLParser
import re
import json
import build_exam as build

BASE=Path(__file__).resolve().parent

class Document(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True);self.stack=[];self.fields=[];self.text=[];self.links=[];self.ids=[];self.buttons=[];self.active=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='link':self.links.append(a['href'])
        if 'id' in a:self.ids.append(a['id'])
        if tag=='button':self.buttons.append(a)
        if tag not in ['meta','link','img','br','hr','input','path','circle']:
            self.stack.append(tag)
        if 'data-source' in a:self.active.append([a['data-source'],'',len(self.stack)])
    def handle_endtag(self,tag):
        if tag in ['path','circle']:return
        assert self.stack and self.stack[-1]==tag, ('unbalanced',tag,self.stack[-3:])
        for field in self.active[:]:
            if field[2]==len(self.stack):self.fields.append(field[:2]);self.active.remove(field)
        self.stack.pop()
    def handle_data(self,text):
        self.text.append(text)
        for field in self.active:field[1]+=text

def resolve(pointer):
    path,_,operation=pointer.partition('@');obj=build.DATA
    for key in path.strip('/').split('/'):obj=obj[int(key)] if isinstance(obj,list) else obj[key]
    if operation=='length':obj=len(obj)
    if operation=='sum-mockable':obj=sum(c['mockable'] for c in obj if c['mockable'])
    if pointer.split('@')[0].endswith('/stem'):obj=obj.replace('**','')
    if operation=='cut96':obj=obj[:96]+('…' if len(obj)>96 else '')
    return str(obj)

def tokens(path,theme):
    text=path.read_text(encoding='utf-8');out={}
    for selector,body in re.findall(r'([^{}]+)\{([^{}]*)\}',text):
        if ':root' not in selector:continue
        if 'data-theme' in selector and theme!='light':continue
        out.update(re.findall(r'(--[\w-]+)\s*:\s*([^;]+);',body))
    return out

def lum(color):
    assert re.fullmatch(r'#[\da-fA-F]{6}',color),color
    v=[int(color[i:i+2],16)/255 for i in (1,3,5)]
    v=[x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in v]
    return sum(a*b for a,b in zip(v,[.2126,.7152,.0722]))

def contrast(a,b):
    x,y=sorted([lum(a),lum(b)]);return (y+.05)/(x+.05)

REQUIRED={
 'mock-setup':['Exam conditions','Mock exam',build.MOCK_SUB,'1 · Choose modules','2 · Choose length','All chapters · all sources ›','20 of 35 chapters · 1 of 2 sources ›','4600 questions in the selected pool.','10 questions','12 minutes on the clock','20 questions','24 minutes on the clock','40 questions','48 minutes on the clock'],
 'mock-topics':['Sources','Topics','All','None','Done'],
 'mock-handin':['Hand in the paper?','3 questions are still unanswered. Unanswered counts as wrong, the same as it would on the day.','Keep working','Hand in'],
 'mock-score':['75%','15 right out of 20, in 23 min 41 s. 2 left blank, counted as wrong.','Dashboard','Go through the paper'],
 'results':['Session result','14 / 18','4 answers waiting for review. 2 skipped, still unanswered.','23 minutes taken','Continue','Return home','Wrong answers (4)','Review wrong answers'],
 'review':['Spaced repetition','Review deck',build.REVIEW_SUB,'Due today','In the deck','Lucky guesses','Nearly retired','Start 5 due','Whole deck (9)','Reset deck','All topics ›','3 due now','2 due now','All 5','All 4','due now','in 3d'],
 'weak':['Where it hurts','Weakest chapters',build.WEAK_SUB,'Drill the 24 you got wrong in your 5 weakest chapters','Weak','Shaky','Ranked','Too early to tell','38%','46%','55%','62%','71%','—']}

def check():
    css=(BASE/'exam.css').read_text(encoding='utf-8')
    assert not re.search(r'#[0-9a-fA-F]{3,8}\b|(?:rgb|hsl)a?\(',css)
    assert not re.search(r'animation\s*:|transition\s*:|blur\(',css)
    assert 'white-space:nowrap' in css and 'min-height:48px;min-width:44px' in css
    assert '-webkit-line-clamp:2' in css
    ledger=[];fields=0;controls=0
    for family,palette in [('marble','../question/tokens-marble.css'),('warm','../subject/warm/tokens-warm.css')]:
        for theme in ['dark','light']:
            tok=tokens(BASE/'../../system/tokens.css',theme);tok.update(tokens(BASE/palette,theme))
            pairs=[]
            fills=['--bg','--fill-surface','--fill-hover','--fill-pressed','--fill-selected']
            for fg in ['--tx-primary','--tx-muted']:
                pairs += [(fg,bg,4.5,'text') for bg in fills]
            pairs += [('--tx-accent',bg,4.5,'eyebrow / header') for bg in ['--bg','--fill-surface']]
            pairs += [('--line-control',bg,3,'control boundary') for bg in fills]
            pairs += [('--line-focus',bg,3,'focus') for bg in ['--bg','--fill-surface']]
            primary='--blue' if family=='marble' else '--gold'
            pairs += [('--tx-on-brand',bg,4.5,'primary text') for bg in [primary,'--fill-gold-hover','--fill-gold-pressed']]
            if family=='marble':
                pairs += [('--tx-primary',bg,4.5,'source chip') for bg in ['--fill-endpoint','--fill-self']]
                pairs += [('--line-control',bg,3,'source boundary') for bg in ['--fill-endpoint','--fill-self']]
            for fg,bg,minimum,role in pairs:
                ratio=contrast(tok[fg],tok[bg]);assert ratio>=minimum,(family,theme,fg,bg,ratio)
                ledger.append([family,theme,fg,bg,ratio,minimum,role])
    for name,(kind,variant) in build.PAGES.items():
        path=BASE/(name+'.html');source=path.read_text(encoding='utf-8')
        assert source==build.build(name,kind,variant),('stale build',name)
        parser=Document();parser.feed(source);assert not parser.stack
        assert len(parser.ids)==len(set(parser.ids)),name
        assert '<meta charset="utf-8">' in source
        assert not re.search(r'<script|https?://|#[0-9a-fA-F]{3,8}\b|(?:rgb|hsl)a?\(',source)
        text=''.join(parser.text)
        assert '**' not in source,(name,'raw bold marks')
        if kind in ['mock-handin','mock-score']:
            n=3 if kind=='mock-handin' else 2
            assert re.findall(r'(\d+) unanswered',text)==[str(n)],(name,'backdrop count')
            assert (f'{n} questions are still unanswered' if n==3 else f'{n} left blank') in text,(name,'dialog count')
            assert re.search(r'data-control="nav-mock" aria-current="page"',source),(name,'active tab')
        for phrase in REQUIRED[kind]:assert phrase in text,(name,phrase)
        for pointer,value in parser.fields:assert value==resolve(pointer),(name,pointer,value)
        fields+=len(parser.fields);controls+=len(parser.buttons)
        theme='light' if variant=='light' else 'dark';tok={};styles=''
        for href in parser.links:
            sheet=(BASE/href).resolve();assert sheet.is_file(),href
            if 'tokens' in href:tok.update(tokens(sheet,theme))
            else:styles+=sheet.read_text(encoding='utf-8')
        used=set(re.findall(r'var\((--[\w-]+)',styles));assert not used-set(tok),(name,used-set(tok))
        if kind=='results':
            for q in build.DATA['resultsWrong']:assert q['stem'].replace('**','') in text
        if kind=='review':
            assert source.count('aria-label="Lucky guess"')==2
            for qs in build.DATA['deck'].values():
                for q in qs:assert (lambda t:t[:96]+('…' if len(t)>96 else ''))(q['stem'].replace('**','')) in text and q['chapterName'] in text
        if kind=='weak':
            for c in build.DATA['weakChapters']:assert c['name'] in text
        if kind=='mock-topics':
            for g in build.DATA['groups']['pediatrics']:assert g['name'] in text
        if kind in ['mock-topics','mock-score','mock-handin']:
            assert 'inert aria-hidden="true"' in source and 'aria-modal="true"' in source
    return ledger,{'pages':len(build.PAGES),'source_fields':fields,'buttons':controls,'contrast_pairs':len(ledger),'contrast_failures':0,'rendered':False}

if __name__=='__main__':
    ledger,report=check()
    notes=BASE/'NOTES.md'
    if notes.exists():
        content=notes.read_text(encoding='utf-8').split('<!-- source-report -->')[0]
        content+='<!-- source-report -->\n## Source check results\n\n```json\n'+json.dumps(report,indent=2)+'\n```\n\n| Family | Theme | Foreground | Background | Ratio | Minimum | Role |\n|---|---|---|---|---:|---:|---|\n'
        content+='\n'.join(f'| {f} | {t} | {a} | {b} | {r:.2f} | {minimum} | {role} |' for f,t,a,b,r,minimum,role in ledger)+'\n'
        notes.write_text(content,encoding='utf-8')
    print(json.dumps(report,indent=2))
