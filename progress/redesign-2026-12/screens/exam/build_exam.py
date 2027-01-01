"""Offline specimens. Run from any directory; writes only beside this file."""
from pathlib import Path
import ast
import html
import json
import re

BASE = Path(__file__).resolve().parent
DATA = json.loads((BASE / 'ref/sample-data.json').read_text(encoding='utf-8'))
MOD = {m['id']: m for m in DATA['modules']}
esc = html.escape
# Extract only the approved icon function, without importing its build side effects.
tree = ast.parse((BASE.parent / 'question/build_question.py').read_text(encoding='utf-8'))
scope = {}
exec(compile(ast.Module(body=[n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == 'icon'], type_ignores=[]), '<approved icon>', 'exec'), scope)
approved_icon = scope['icon']

def icon(kind):
    if kind == 'verdict':
        return approved_icon(kind)
    paths = {
        'target': '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>',
        'hourglass': '<path d="M6 3h12M6 21h12M7 3v4l10 10v4M17 3v4L7 17v4"/>',
        'amphora': '<path d="M9 3h6M10 3v5c-8 7-4 13 2 13s10-6 2-13V3M8 8C1 5 2 15 7 14M16 8c7-3 6 7 1 6"/>',
        'laurel': '<path d="M9 21C2 17 2 9 7 3M15 21c7-4 7-12 2-18M5 8l4 1M4 13l4 1M6 18l4-1M19 8l-4 1M20 13l-4 1M18 18l-4-1"/>',
        'play': '<path d="m8 4 12 8-12 8z"/>'}
    return '<svg class="icon" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">'+paths[kind]+'</svg>'

# Module signs: the shapes on the approved home sails (icons-c-flat/svg/ship-*.svg), in currentColor.
SIGNS = {'ent': 'ship-ent', 'ophtho': 'ship-ophthalmology', 'neuropsych': 'ship-neuropsychiatry', 'pediatrics': 'ship-pediatrics'}
BOXES = {'ent': '20 8 16 25', 'ophtho': '21 14 19 18', 'neuropsych': '20 13 29 20', 'pediatrics': '21 14 20 16'}
MASKS = [0]

def sign(mid):
    """Keep only the paths drawn on the sail; the cream cut-outs become real holes."""
    source = (BASE.parent.parent / 'icons-c-flat/svg' / (SIGNS[mid] + '.svg')).read_text(encoding='utf-8')
    start = re.search(r'<path d="M20 4 28 8H20Z"[^>]*/>', source).end()
    shapes = re.findall(r'<(?:path|circle)\b[^>]*/>', source[start:])[:-1]  # last one is the water line
    MASKS[0] += 1
    ref = f'sign-{MASKS[0]}'
    mask = ''
    for s in shapes:
        s = s.replace('#12171C', 'white').replace('#ECE5D3', 'black')
        if 'stroke=' in s and 'fill=' not in s:
            s = s.replace('<path ', '<path fill="none" ')
        mask += s
    return (f'<svg class="icon sign" viewBox="{BOXES[mid]}" aria-hidden="true" data-module="{mid}">'
            f'<mask id="{ref}" maskUnits="userSpaceOnUse" x="0" y="0" width="56" height="44">{mask}</mask>'
            f'<rect x="0" y="0" width="56" height="44" fill="currentColor" mask="url(#{ref})"></rect></svg>')

def md(text):
    """The app's mdInline: escape, then **bold**."""
    return re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', esc(text))

def stem(text, pointer, cut=None):
    """Cut by visible characters, so a bold mark is never split. Ellipsis only when something
    was actually cut (the live app always appends one; dropped on purpose, see NOTES)."""
    parts = re.split(r'\*\*(.+?)\*\*', text)
    left = len(''.join(parts)) if cut is None else cut
    out = ''
    for i, part in enumerate(parts):
        piece = part[:left]
        left -= len(piece)
        if piece:
            out += f'<strong>{esc(piece)}</strong>' if i % 2 else esc(piece)
    return f'<span class="stem-cut" data-source="{pointer}">{out}{"…" if cut is not None and len("".join(parts)) > cut else ""}</span>'

def b(text, cls='', attrs=''):
    return f'<button type="button" class="{cls}" {attrs}>{text}</button>'

def field(value, pointer, cls=''):
    return f'<span class="{cls}" data-source="{pointer}">{esc(str(value))}</span>'

def header(active):
    return '<header><span class="wordmark">HEROPHILUS</span><nav aria-label="Main">'+''.join(b(t, attrs='aria-current="page"' if t == active else '') for t in ['Home','Subjects','Mock exams','Review'])+'</nav>'+b('Review due&nbsp; 38','due')+'</header>'

MOCK_SUB = 'Pick your modules and a length. Tap a subject line to choose its chapters and sources. Random order, a clock you can see, and no explanations until you hand the paper in. Anything left blank counts as wrong.'
REVIEW_SUB = 'Anything you got wrong, or got right but marked as a guess or as unsure, lands here. A guess comes back tomorrow, an unsure one in three days, then 7, 21, 60. Right answer moves it out a step; wrong resets it.'
WEAK_SUB = 'Every chapter you have started, worst score first. A chapter is only ranked once you have answered 5 of its questions — below that the percentage says more about luck than about you.'

def intro(eyebrow, title, sub, glyph):
    return f'<div class="eyebrow">{eyebrow}</div><h1>{icon(glyph)}{title}</h1><p class="page-sub">{sub}</p>'

def setup():
    out = intro('Exam conditions','Mock exam',MOCK_SUB,'amphora')+'<h2>1 · Choose modules</h2><div class="modules">'
    for i,m in enumerate(DATA['modules']):
        on = m['id'] != 'ophtho'
        out += '<section class="module">'+b(('✓ ' if on else '− ')+sign(m['id'])+field(m['name'],f'/modules/{i}/name')+' '+field(m['mockable'],f'/modules/{i}/mockable'), 'chip', f'aria-pressed="{str(on).lower()}"')
        if on:
            summary = 'All chapters · all sources ›'
            if m['id'] == 'neuropsych':
                summary = '20 of '+field(m['chaptersWithQuestions'],f'/modules/{i}/chaptersWithQuestions')+' chapters · 1 of '+field(len(m['banks']),f'/modules/{i}/banks@length')+' sources ›'
            out += b('<span>'+summary+'</span>','adjust')
        out += '</section>'
    out += '</div><h2>2 · Choose length</h2><p class="page-sub pool">4600 questions in the selected pool.</p><div class="lengths">'
    for n in [10,20,40]:
        out += b(f'{icon("hourglass")}<span class="length-number">{n} questions</span><span>{round(n*1.2)} minutes on the clock</span>','length')
    return out+'</div>'

def topics():
    m=MOD['pediatrics']; mi=DATA['modules'].index(m)
    out='<div class="sheet-head"><h2 id="dialog-title">'+sign('pediatrics')+field(m['name'],f'/modules/{mi}/name')+'</h2>'+b('Done','primary')+'</div><div class="bar"><span>Sources</span>'
    for i,bank in enumerate(m['banks']):
        out+=b(('− ' if i==1 else '✓ ')+field(bank['name'],f'/modules/{mi}/banks/{i}/name')+' '+field(bank['n'],f'/modules/{mi}/banks/{i}/n'),'chip bank '+bank['id'],f'aria-pressed="{str(i!=1).lower()}"')
    out+='</div><div class="bar"><span>Topics</span>'+b('All','chip')+b('None','chip')+'</div><div class="topic-grid">'
    for i,g in enumerate(DATA['groups']['pediatrics']):
        chapters=[c for c in g['chapters'] if c['mockable']]
        if not chapters: continue
        p=f'/groups/pediatrics/{i}'
        out+='<section class="topic"><div class="topic-head">'+b('✓ '+field(g['name'],p+'/name')+' '+field(sum(c['mockable'] for c in chapters),p+'/chapters@sum-mockable'),'chip','aria-pressed="true"')
        if len(chapters)>1:
            out+=b('›','more',f'aria-label="{"Hide" if i==1 else "Show"} {esc(g["name"])} topics" aria-expanded="{str(i==1).lower()}"')
        out+='</div>'
        if i==1:
            out+='<div class="chapter-chips">'
            for j,c in enumerate(g['chapters']):
                out+=b('✓ '+field(c['name'],p+f'/chapters/{j}/name')+' '+field(c['mockable'],p+f'/chapters/{j}/mockable'),'chip','aria-pressed="true"')
            out+='</div>'
        out+='</section>'
    return out+'</div>'

def results():
    out='<h1>Session result</h1><div class="result-grid"><section class="account"><div class="score">14 / 18</div><p class="score-label">Correct answers</p><p>4 answers waiting for review. 2 skipped, still unanswered.</p><div class="bar">'+b('Continue','primary')+b('Return home')+'</div><p class="muted">23 minutes taken</p></section><section><h2>Wrong answers (4)</h2><div class="rows">'
    for i,q in enumerate(DATA['resultsWrong']):
        out+='<div class="wrong-row">'+stem(q['stem'],f'/resultsWrong/{i}/stem')+'</div>'
    return out+'</div>'+b('Review wrong answers','primary')+'</section></div>'

def review():
    out=intro('Spaced repetition','Review deck',REVIEW_SUB,'hourglass')+'<div class="stats">'
    for label,n,glyph in [('Due today',5,'hourglass'),('In the deck',9,'amphora'),('Lucky guesses',2,'target'),('Nearly retired',1,'laurel')]:
        out+=f'<section class="stat">{icon(glyph)}<div class="stat-number">{n}</div><div>{label}</div></section>'
    out+='</div><div class="bar">'
    for mid,qs in DATA['deck'].items():
        mi=DATA['modules'].index(MOD[mid]);out+=b('✓ '+sign(mid)+field(MOD[mid]['name'],f'/modules/{mi}/name')+f' {len(qs)}','chip','aria-pressed="true"')
    out+='</div><div class="bar">'+b(icon('play')+'Start 5 due','primary')+b('Whole deck (9)')+b('Reset deck')+'</div>'
    for mid,qs in DATA['deck'].items():
        due=3 if mid=='pediatrics' else 2;mi=DATA['modules'].index(MOD[mid])
        out+='<section class="deck-group"><div class="group-heading"><h2>'+sign(mid)+field(MOD[mid]['name'],f'/modules/{mi}/name')+f' — {len(qs)} · {due} due</h2>'+b('All topics ›','adjust')+'</div><div class="bar">'+b(icon('play')+f'{due} due now','chip')+b(f'All {len(qs)}','chip')+'</div><div class="rows">'
        for i,q in enumerate(qs):
            guess= i==0
            tag=('<span class="tag due-now">'+icon('hourglass')+'due now</span>' if i<due else '<span class="tag later">in 3d</span>')
            out+=b('<span class="row-copy">'+('<span class="guess" aria-label="Lucky guess">'+icon('target')+'</span>' if guess else '')+stem(q['stem'],f'/deck/{mid}/{i}/stem@cut96',96)+field(q['chapterName'],f'/deck/{mid}/{i}/chapterName','chapter-name')+'</span>'+tag,'list-row')
        out+='</div></section>'
    return out

def band(pct):
    """Word for the live accColor bands (80 and up, 60 to 79, below 60)."""
    return 'Strong' if pct >= 80 else 'Shaky' if pct >= 60 else 'Weak'

def weak():
    out=intro('Where it hurts','Weakest chapters',WEAK_SUB,'target')+'<div class="bar">'+b(icon('play')+'Drill the 24 you got wrong in your 5 weakest chapters','primary')+'</div><h2 class="section-title">Ranked</h2><div class="rows">'
    # Fractions produce the requested rounded percentages; wrong sum is 24.
    # Drill total 24 = sum of the five ranked rows (main chat fixed the brief's 19).
    specimens=[(8,5,38),(13,7,46),(11,5,55),(13,5,62),(7,2,71),(3,0,None),(2,0,None)]
    for i,(c,(done,wrong,pct)) in enumerate(zip(DATA['weakChapters'],specimens)):
        if i==5:out+='</div><h2 class="section-title">Too early to tell</h2><div class="rows">'
        out+=b('<span class="row-copy">'+field(c['name'],f'/weakChapters/{i}/name','chapter-title')+field(c['module'],f'/weakChapters/{i}/module','chapter-name')+'</span><span class="counts">'+f'{done} of '+field(c['total'],f'/weakChapters/{i}/total')+f' answered'+(f' · {wrong} wrong' if pct is not None else '')+'</span><span class="band">'+(f'{pct}%<span class="band-word">{band(pct)}</span>' if pct is not None else '—')+'</span>','list-row weak-row')
    return out+'</div>'

def backdrop(unanswered):
    source=(BASE.parent/'question/laptop-exam.html').read_text(encoding='utf-8')
    body=re.search(r'<body[^>]*>(.*)</body>',source,re.S).group(1)
    body=re.sub(r'src="ref/', 'src="../question/ref/',body)
    # The paper behind must agree with its dialog, and belongs to the mock exam.
    body,n=re.subn(r'<span>13 unanswered</span>',f'<span>{unanswered} unanswered</span>',body);assert n==1
    body,n=re.subn(r'(data-control="nav-subjects") aria-current="page"',r'\1',body);assert n==1
    body,n=re.subn(r'(data-control="nav-mock")',r'\1 aria-current="page"',body);assert n==1
    # Wording in approved backdrop is retained; source fields are rebased to supplied JSON.
    q=DATA['resultsWrong'][0]
    body=re.sub(r'(<div class="stem" id="stem">).*?(</div>)',lambda m:m[1]+stem(q['stem'],'/resultsWrong/0/stem').replace(' class="stem-cut"','')+m[2],body,count=1)
    body=body.replace(esc(q['chapterName']),field(q['chapterName'],'/resultsWrong/0/chapterName'),1)
    return '<div class="backdrop" inert aria-hidden="true">'+body+'</div>'

PAGES={}
for kind,variants in [('mock-setup',['laptop','ipad-port']),('mock-topics',['laptop']),('mock-handin',['laptop']),('mock-score',['laptop','ipad-port']),('results',['laptop','ipad-port','light']),('review',['laptop','ipad-port','light']),('weak',['laptop','ipad-port'])]:
    for variant in variants:PAGES[kind+'-'+variant]=(kind,variant)

def build(name,kind,variant):
    MASKS[0]=0
    warm=kind in ['review','weak'];family='warm' if warm else 'marble';theme='light' if variant=='light' else 'dark'
    palette='../subject/warm/tokens-warm.css' if warm else '../question/tokens-marble.css'
    overlay=kind in ['mock-topics','mock-handin','mock-score']
    question=kind in ['mock-handin','mock-score']
    content={'mock-setup':setup,'results':results,'review':review,'weak':weak}.get(kind)
    if content: body='<div class="screen">'+header('Review' if kind=='review' else 'Mock exams' if kind=='mock-setup' else '')+'<main>'+content()+'</main></div>'
    elif kind=='mock-topics':body='<div class="backdrop" inert aria-hidden="true"><div class="screen">'+header('Mock exams')+'<main>'+setup()+'</main></div></div>'
    else:body=backdrop(3 if kind=='mock-handin' else 2)
    if overlay:
        if kind=='mock-topics':dialog=topics()
        elif kind=='mock-handin':dialog='<h2 id="dialog-title">Hand in the paper?</h2><p><strong>3</strong> questions are still unanswered. Unanswered counts as wrong, the same as it would on the day.</p><div class="bar">'+b('Keep working')+b('Hand in','primary')+'</div>'
        else:dialog='<h2 class="score" id="dialog-title">'+icon('target')+'75%</h2><p><strong>15</strong> right out of <strong>20</strong>, in 23 min 41 s. <strong>2</strong> left blank, counted as wrong.</p><div class="bar">'+b('Dashboard')+b('Go through the paper','primary')+'</div>'
        body+='<div class="scrim" aria-hidden="true"></div><div class="modal-layer"><section role="dialog" aria-modal="true" aria-labelledby="dialog-title" class="dialog '+('sheet' if kind=='mock-topics' else '')+'">'+dialog+'</section></div>'
    document=f'<!doctype html>\n<html lang="en" data-theme="{theme}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Herophilus · {kind}</title><link rel="stylesheet" href="../../system/tokens.css"><link rel="stylesheet" href="{palette}">'+('<link rel="stylesheet" href="../question/question.css">' if question else '')+f'<link rel="stylesheet" href="exam.css"></head><body class="{family} '+('portrait touch' if variant=='ipad-port' else 'laptop')+'">'+body+'</body></html>\n'
    return document

if __name__=='__main__':
    for name,(kind,variant) in PAGES.items(): (BASE/(name+'.html')).write_text(build(name,kind,variant),encoding='utf-8')
    print(f'Built {len(PAGES)} pages; no rendering.')
