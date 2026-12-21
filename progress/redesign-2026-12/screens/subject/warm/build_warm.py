"""Build static warm studies; never execute the parent builder's write loop."""
from pathlib import Path
import re

BASE = Path(__file__).resolve().parent
source = (BASE.parent / 'build_subject.py').read_text(encoding='utf-8-sig')
# Reuse the exact round-2 data and markup logic, stopping before its output loop.
source = source.split("for file,cls in", 1)[0]
source = source.replace("base=Path(__file__).parent", "base=Path(__file__).resolve().parent.parent")
source = source.replace('if len(chs)>1:', 'if True:')
scope = {'__file__': str(BASE / 'build_warm.py')}
exec(compile(source, str(BASE.parent / 'build_subject.py'), 'exec'), scope)

def art(name, cls='', alt=''):
    return f'<img class="{cls}" src="svg/{name}.svg" alt="{alt}" width="36" height="36">'

hero = scope['hero'].replace('<h1 id="subject-title">Pediatrics</h1>',
    '<div class="subject-sign"><img src="svg/pediatrics.svg" width="88" height="88" alt=""><h1 id="subject-title">Pediatrics</h1></div>')
body = scope['body']
body = body.replace('<h2>Chapters</h2>', '<h2>Chapters</h2><p class="lamp-legend">' +
    ''.join(f'<span>{art("lamp-" + state)}{state.title()}</span>' for state in ('new', 'started', 'finished')) + '</p>')
for cid, (count, done, _) in scope['rows'].items():
    if not count:
        continue
    state = 'finished' if done == count else 'started' if done else 'new'
    pattern = rf'(<button type="button" class=")chapter(" data-chapter="{re.escape(cid)}">)'
    body, n = re.subn(pattern, lambda m: m[1] + 'chapter ' + state + m[2] + art('lamp-' + state, 'chapter-lamp', state.title()), body)
    assert n == 1, cid

for filename, cls in [('laptop.html', 'laptop'), ('ipad-landscape.html', 'landscape touch'), ('ipad-portrait.html', 'portrait touch')]:
    page = '<!doctype html>\n<html lang="en"><head><meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n<title>Pediatrics · Herophilus</title>\n'
    page += '<link rel="stylesheet" href="../../../system/tokens.css">\n<link rel="stylesheet" href="tokens-warm.css">\n<link rel="stylesheet" href="warm.css">\n</head>\n'
    page += f'<body class="{cls}"><div class="paint" aria-hidden="true"><img src="art/harbour-dusk.png" alt=""></div><div class="screen">'
    page += scope['header'] + '<main>' + hero + scope['actions'] + scope['banks'] + body + '</main></div></body></html>\n'
    (BASE / filename).write_text(page, encoding='utf-8')
print('Built three warm pages; 60 chapters, 2,879 questions, 1,206 answered.')
