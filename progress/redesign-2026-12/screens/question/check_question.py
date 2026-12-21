"""Source assertions only. No browser, network, or rendered claims."""
from pathlib import Path
from html.parser import HTMLParser
import json
import re

BASE = Path(__file__).resolve().parent
NAMES = ['laptop-unanswered','laptop-answered','laptop-exam','laptop-light',
         'ipad-land-unanswered','ipad-land-answered','ipad-port-unanswered','ipad-port-answered']

class Node:
    def __init__(self, tag='', attrs=()):
        self.tag=tag; self.attrs=dict(attrs); self.children=[]
    def text(self):
        return ''.join(c if isinstance(c,str) else c.text() for c in self.children)
    def all(self):
        yield self
        for c in self.children:
            if isinstance(c,Node): yield from c.all()

class Page(HTMLParser):
    def __init__(self, source):
        super().__init__(convert_charrefs=True)
        self.root=Node(); self.stack=[self.root]; self.feed(source)
        assert len(self.stack)==1, 'Unclosed HTML'
        self.nodes=list(self.root.all())
    def handle_starttag(self,tag,attrs):
        n=Node(tag,attrs); self.stack[-1].children.append(n)
        if tag not in ('meta','link','img','br','input','hr'): self.stack.append(n)
    def handle_endtag(self,tag):
        assert self.stack[-1].tag==tag, tag
        self.stack.pop()
    def handle_data(self,data): self.stack[-1].children.append(data)
    def by_id(self,id): return next(n for n in self.nodes if n.attrs.get('id')==id)
    def classes(self,cls): return [n for n in self.nodes if cls in n.attrs.get('class','').split()]

def declarations(s): return dict(re.findall(r'(--[\w-]+)\s*:\s*([^;{}]+);',s))
def themes(s):
    dark={}; light={}
    for selector,body in re.findall(r'([^{}]+)\{([^{}]*)\}',s):
        if 'data-theme' in selector: light.update(declarations(body))
        elif ':root' in selector and '--bg:' in body: dark.update(declarations(body))
    return dark, {**dark,**light}
def lum(v):
    assert re.fullmatch(r'#[0-9A-Fa-f]{6}',v),v
    c=[int(v[i:i+2],16)/255 for i in (1,3,5)]
    c=[x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c]
    return sum(x*w for x,w in zip(c,(.2126,.7152,.0722)))
def ratio(a,b):
    x,y=sorted((lum(a),lum(b)))
    return (y+.05)/(x+.05)
def plain(s): return re.sub(r'\*\*([^*]+)\*\*|\*([^*]+)\*|`([^`]+)`',lambda m:next(g for g in m.groups() if g is not None),s)

def main():
    q=json.loads((BASE/'ref/sample-question.json').read_text(encoding='utf-8-sig'))
    css=(BASE/'question.css').read_text(encoding='utf-8')
    marble=(BASE/'tokens-marble.css').read_text(encoding='utf-8-sig')
    for f in ['build_question.py','check_question.py','NOTES.md','question.css']:
        assert (BASE/f).is_file(),f
    defined=set(declarations(marble))
    assert not set(re.findall(r'var\((--[\w-]+)',css))-defined
    assert not declarations(css)
    assert not re.search(r'#[\da-fA-F]{3,8}\b|\b(?:rgb|hsl)a?\(',css)
    assert not re.search(r'\b(?:animation|transition|filter|backdrop-filter)\s*:',css)
    assert not re.search(r'border-radius:\s*(?!var\()[^;}]+',css)
    assert 'max-width:65ch' in css
    assert '.touch button,.touch summary{min-height:48px;min-width:44px}' in css
    assert 'width:400px;height:auto;max-width:100%' in css
    assert 'button,summary{white-space:nowrap;' in css
    assert '.result{font-size:14px;white-space:nowrap;flex-basis:100%;' in css
    assert '.secondary button{flex:1 0 auto}' in css
    assert '.secondary [data-control="skip"]{flex-basis:100%}' in css
    assert '.portrait figure img{width:100%;max-width:480px}' in css
    for selector,body in re.findall(r'([^{}]+)\{([^{}]*)\}',marble):
        assert all(part.strip().startswith('--') for part in body.split(';') if part.strip()), selector
    for tokens in themes(marble):
        assert not set(re.findall(r'var\((--[\w-]+)',css+marble))-tokens.keys()
        assert [tokens[k] for k in ('--radius-sm','--radius-md','--radius-lg')]==['2px','6px','12px']
        hues=[tokens[k] for k in ('--fill-endpoint','--fill-house','--fill-grade','--fill-self','--blue','--state-correct','--state-wrong')]
        assert len(set(hues))==len(hues)
    report={'kind':'Source checks only; awaiting human review','pages':{},'contrast':{}}
    for name in NAMES:
        source=(BASE/(name+'.html')).read_text(encoding='utf-8')
        page=Page(source); answered=name.endswith('answered') and not name.endswith('unanswered'); exam=name=='laptop-exam'
        assert source.startswith('<!doctype html>\n<html') and '<head><meta charset="utf-8">' in source
        assert not re.search(r'#[\da-fA-F]{3,8}\b|\b(?:rgb|hsl)a?\(',source)
        assert not re.search(r'[\U0001F300-\U0001FAFF]',source)
        assert not any(n.tag=='script' or 'style' in n.attrs for n in page.nodes)
        ids=[n.attrs['id'] for n in page.nodes if 'id' in n.attrs]; assert len(ids)==len(set(ids))
        links=[n.attrs['href'] for n in page.nodes if n.tag=='link']
        assert links==['../../system/tokens.css','tokens-marble.css','question.css']
        for n in page.nodes:
            for attr in ('src','href'):
                if attr in n.attrs:
                    assert '://' not in n.attrs[attr] and (BASE/n.attrs[attr]).is_file()
        assert source.count('Maculopapular exanthems')==2 and q['chapter'] not in source
        assert page.by_id('stem').text()==q['stem']
        assert [n.text() for n in page.classes('option-text')]==q['options']
        images=[n for n in page.nodes if n.tag=='img']; assert len(images)==1
        assert images[0].attrs['alt']==q['imgAlt'] and images[0].attrs['src']=='ref/'+q['image']+'.jpg'
        assert page.classes('source')[0].text()==q['source']
        assert [n.text() for n in page.classes('tag')][-2:]==['House','Self assessment']
        expected={'nav-home','nav-subjects','nav-mock','nav-review','review-due','jump','back','flag','previous','eraser',*[f'option-{i}' for i in range(5)],*[f'pen-{p}' for p in ('yellow','green','pink','blue')]}
        expected |= {'next','hand-in'} if exam else {'next','clear','explanation','note','report','confidence-0','confidence-1','confidence-2'} if answered else {'check','skip'}
        if not answered: expected|={f'strike-{i}' for i in range(5)}
        actual=[n.attrs['data-control'] for n in page.nodes if 'data-control' in n.attrs]
        assert set(actual)==expected and len(actual)==len(expected),(name,set(actual)^expected)
        controls={n.attrs['data-control']:n for n in page.nodes if 'data-control' in n.attrs}
        labels={'jump':'8 / 20','flag':'Flag','previous':'←','back':'←','eraser':'⌫',
                'check':'Check answer','skip':'Skip →','next':'Next →','hand-in':'Hand in',
                'clear':'Clear all','note':'Write a note on this','report':'Something wrong here?',
                'confidence-0':'Guessed','confidence-1':'Unsure','confidence-2':'Confident'}
        for key,label in labels.items():
            if key in controls: assert controls[key].text()==label,(name,key)
        for i in range(5):
            assert ('disabled' in controls[f'option-{i}'].attrs)==answered
            if not answered:
                assert controls[f'strike-{i}'].attrs['aria-label']==('Restore option' if i==4 else 'Strike out option')
        assert page.classes('reading-head')[0].children[1].text()=='8 / 20'
        assert bool(page.classes('exam-clock'))==exam
        if exam:
            assert page.classes('exam-clock')[0].text()=='12:40'
            assert 'Check answer' not in source and 'explanation-copy' not in source
        if answered:
            assert any(n.tag=='svg' for n in page.classes('verdict')[0].all())
            assert any(n.tag=='svg' for n in controls['explanation'].all())
            blocks=[n for n in page.by_id('explanation-copy').children if isinstance(n,Node)]
            expected_blocks=q['explanation'].split('\n\n'); assert len(blocks)==len(expected_blocks)
            for node,text in zip(blocks,expected_blocks):
                if text.startswith('|'):
                    rows=text.splitlines()
                    wanted=[plain(c.strip()) for row in [rows[0]]+rows[2:] for c in row.strip('|').split('|')]
                    actual_cells=[n.text() for n in node.all() if n.tag in ('th','td')]
                    assert actual_cells==wanted
                else: assert node.tag=='p' and node.text()==plain(text)
            assert page.classes('objective')[0].children[1].text()==plain(q['objective'])
            assert 'open' in page.classes('explanation')[0].attrs
            assert len(page.classes('correct'))==len(page.classes('wrong'))==1
            assert page.classes('correct')[0].text().startswith(chr(65+q['answer'])+q['options'][q['answer']])
            assert '✓ Correct answer' in source and '× Your answer · Wrong' in source
            assert len([n for n in page.nodes if n.tag=='mark'])==1
        else:
            assert len(page.classes('struck'))==1 and not page.classes('result')
            if not exam: assert 'disabled' in next(n for n in page.nodes if n.attrs.get('data-control')=='check').attrs
        assert bool(page.classes('two-right'))==bool(q.get('alsoRight'))
        report['pages'][name]={'controls':sorted(expected),'question_copy_matches_sample':True,'declared_target_min_px':[44,48]}
    # Check all actual text/fill families and all control/focus boundaries,
    # including hover, pressed, disabled, options, tags and pen indicators.
    neutral=['--bg','--fill-surface','--fill-hover','--fill-pressed','--fill-disabled',
             '--fill-selected','--fill-endpoint','--fill-house','--fill-grade','--fill-self']
    pairs=[(ink,fill,4.5) for ink in ('--tx-primary','--tx-muted') for fill in neutral]
    pairs += [('--tx-accent',fill,4.5) for fill in ('--bg','--fill-surface','--fill-hover','--fill-pressed')]
    pairs += [('--tx-on-brand',fill,4.5) for fill in ('--blue','--fill-gold-hover','--fill-gold-pressed')]
    pairs += [(ink,fill,4.5) for ink in ('--state-correct','--state-wrong') for fill in ('--fill-surface','--fill-hover')]
    pairs += [(ink,fill,3) for ink in ('--line-control','--line-focus') for fill in neutral]
    pairs += [(ink,fill,3) for ink in ('--tx-accent','--state-correct','--state-wrong','--line-focus') for fill in ('--fill-surface','--fill-hover','--fill-pressed')]
    # Primary borders use the focus token; blue progress has neutral background.
    pairs += [('--blue','--bg',3)]
    for theme,tokens in zip(('dark','light'),themes(marble)):
        rows=[]
        for ink,fill,minimum in pairs:
            value=ratio(tokens[ink],tokens[fill]); assert value>=minimum,(theme,ink,fill,value,minimum)
            rows.append([ink,fill,round(value,3),minimum])
        report['contrast'][theme]=rows
    (BASE/'source-checks.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    notes=(BASE/'NOTES.md').read_text(encoding='utf-8').split('<!-- calculated -->')[0]
    notes+='<!-- calculated -->\n\n## Calculated contrast ledger\n\n| Theme | Foreground token | Background token | Actual foreground | Actual background | Ratio | Required |\n|---|---|---|---|---|---:|---:|\n'
    for theme,rows in report['contrast'].items():
        tokens=themes(marble)[0 if theme=='dark' else 1]
        notes+=''.join(f'| {theme} | {ink} | {fill} | {tokens[ink]} | {tokens[fill]} | {v:.3f}:1 | {minimum}:1 |\n' for ink,fill,v,minimum in rows)
    notes+='\n## Control inventory by page\n\n'
    for name,data in report['pages'].items(): notes+=f'- **{name}.html:** '+', '.join(data['controls'])+'.\n'
    notes+=f'\nSample explanation: {len(q["explanation"]):,} Unicode characters in the JSON, {len(q["explanation"].split(chr(10)+chr(10)))} Markdown blocks, including one table.\n'
    notes+='\nSource assertions passed for eight pages. These are calculated and declared values, not rendered measurements. Human review remains required.\n'
    (BASE/'NOTES.md').write_text(notes,encoding='utf-8')
    print('PASS: eight pages; source text, state control inventories, tokens, contrast and declared targets. No rendering.')
    print(json.dumps({theme:{'minimum_text':min(r[2] for r in rows if r[3]==4.5),'minimum_control':min(r[2] for r in rows if r[3]==3)} for theme,rows in report['contrast'].items()}))

if __name__=='__main__': main()
