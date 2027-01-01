"""Source and browser checks for the theory specimens. Exit 1 on any failure."""
import json
import re
import subprocess
import sys
from html.parser import HTMLParser
from pathlib import Path

from build_theory import BASE, CH, PAGES, NAME
from render import CHROME, PAGES as SIZES

FAIL = []


def check(ok, msg):
    if not ok:
        FAIL.append(msg)


def read(p):
    return Path(p).read_text(encoding='utf-8')


# 1. variables and colour literals
marble = read(BASE / '../question/tokens-marble.css')
system = read(BASE / '../../system/tokens.css')
css = re.sub(r'/\*.*?\*/', '', read(BASE / 'theory.css'), flags=re.S)
defined = set(re.findall(r'(--[\w-]+)\s*:', system + marble + css))
used = set(re.findall(r'var\((--[\w-]+)', css))
check(not used - defined, f'undefined vars {used - defined}')
COLOUR = r'#[0-9a-fA-F]{3,8}\b|\b(?:rgb|hsl)a?\(|\b(?:white|black|purple|violet)\b(?!-)'
check(not re.findall(COLOUR, css.replace('white-space', '')), 'colour literal in theory.css')
for name in PAGES:
    h = read(BASE / f'{name}.html')
    body = h[h.find('<body'):]
    check(not re.search(r'style="|fill="#|stroke="#', body), f'inline colour/style in {name}')
radii = set(re.findall(r'border-radius:([^;}]+)', css))
check(all(r.startswith('var(--radius') for r in radii), f'radius off scale {radii}')
check(not re.search(r'animation|transition|backdrop-filter|@keyframes', css), 'motion or blur')


# 2. contrast
def tokens(theme):
    out = {}
    blocks = re.findall(r'([^{}]+)\{([^{}]*)\}', re.sub(r'/\*.*?\*/', '', marble, flags=re.S))
    for sel, body in blocks:
        if sel.strip() == ':root' or (theme == 'light' and 'light' in sel):
            out.update(re.findall(r'(--[\w-]+)\s*:\s*(#[0-9A-Fa-f]{6})', body))
    return out


def lum(c):
    v = [int(c[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    v = [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in v]
    return .2126 * v[0] + .7152 * v[1] + .0722 * v[2]


def ratio(a, b):
    x, y = sorted((lum(a), lum(b)), reverse=True)
    return (x + .05) / (y + .05)


TABLE = []
for theme in ('dark', 'light'):
    t = tokens(theme)
    sheet = '--fill-hover' if theme == 'dark' else '--fill-surface'
    grounds = ['--bg', '--fill-surface', sheet]
    pairs = [(f, b, 4.5) for f in ('--tx-primary', '--tx-muted', '--tx-accent') for b in dict.fromkeys(grounds)]
    pairs += [('--tx-primary', b, 4.5) for b in ('--fill-endpoint', '--fill-selected', '--fill-disabled')]
    pairs += [('--tx-on-brand', '--blue', 4.5), ('--tx-on-brand', '--fill-gold-hover', 4.5),
              ('--tx-muted', '--fill-disabled', 4.5)]
    pairs += [('--line-control', b, 3) for b in dict.fromkeys(grounds)]
    pairs += [('--line-focus', b, 3) for b in dict.fromkeys(grounds)]
    pairs += [('--gold', '--fill-disabled', 3)]
    for f, b, need in pairs:
        r = ratio(t[f], t[b])
        TABLE.append(f'| {theme} | {f} {t[f]} | {b} {t[b]} | {r:.2f} | {need} | {"pass" if r >= need else "FAIL"} |')
        check(r >= need, f'contrast {theme} {f} on {b} {r:.2f}')
    s, bg = t[sheet], t['--bg']
    TABLE.append(f'| {theme} | sheet {s} | room {bg} | {ratio(s, bg):.2f} | lighter, not white | '
                 f'{"pass" if lum(s) > lum(bg) and s.upper() != "#FFFFFF" else "FAIL"} |')
    check(lum(s) > lum(bg) and s.upper() != '#FFFFFF', f'sheet {theme}')


# 3. lecture text identical to the JSON
class Blocks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.stack, self.got = [], {'intro': [], 'body': [], 'h': []}

    def handle_starttag(self, tag, attrs):
        if tag not in ('meta', 'link', 'br', 'img'):
            self.stack.append((tag, dict(attrs).get('class') or ''))
            for key, mark in (('body', 'th-body'), ('intro', 'th-intro')):
                if mark in self.stack[-1][1].split():
                    self.got[key].append('')
            if tag == 'h2':
                self.got['h'].append('')

    def handle_endtag(self, tag):
        while self.stack and self.stack.pop()[0] != tag:
            pass

    def handle_data(self, data):
        cls = ' '.join(c for _, c in self.stack).split()
        if 'th-test' in cls or 'script' in [t for t, _ in self.stack]:
            return
        if 'th-body' in cls:
            self.got['body'][-1] += data
        elif 'th-intro' in cls:
            self.got['intro'][-1] += data
        elif any(t == 'h2' for t, _ in self.stack):
            self.got['h'][-1] += data


def plain(md):
    out = []
    for line in md.split('\n'):
        t = line.strip()
        if t.startswith('|'):
            if re.match(r'^[|\s:-]+$', t) and '-' in t:
                continue
            t = ''.join(t.strip('|').split('|'))
        else:
            t = re.sub(r'^(- |### |> )', '', t)
        out.append(t)
    return norm(re.sub(r'(^|[^*])\*([^*]+?)\*', r'\1\2', ''.join(out).replace('**', '')))


def norm(s):
    return re.sub(r'[\s\ufe0e\ufe0f]', '', s)


for name, (_, kind, _) in PAGES.items():
    if kind not in ('doc', 'book'):
        continue
    p = Blocks()
    p.feed(read(BASE / f'{name}.html'))
    secs = CH['sections']
    check([norm(x) for x in p.got['intro']] == [plain(CH['intro'])], f'{name}: intro differs')
    check(len(p.got['body']) == len(secs), f'{name}: section count')
    for s, body, head in zip(secs, p.got['body'], p.got['h']):
        check(norm(body) == plain(s['body']), f'{name}: body {s["id"]} differs')
        check(norm(head) == norm(s['h']), f'{name}: heading {s["id"]} differs')

# 4. browser: wrapped labels, target size, page overflow, line length
PROBE = """<script>
window.addEventListener('load',function(){
var bf=document.getElementById('bkFlow');if(bf){bf.style.display='none';void bf.offsetHeight;bf.style.display=''}
var r={wrapped:[],small:[],over:document.documentElement.scrollWidth-innerWidth,tables:[]};
[].forEach.call(document.querySelectorAll('button'),function(b){
 var q=b.getBoundingClientRect(),g=document.createRange(),tops={};g.selectNodeContents(b);
 if(!b.querySelector('span,svg')&&g.getClientRects().length>1)
  [].forEach.call(g.getClientRects(),function(c){tops[Math.round(c.top/8)]=1});
 if(Object.keys(tops).length>1)r.wrapped.push(b.textContent);
 if(q.width<44||q.height<44)r.small.push(b.textContent+' '+q.width+'x'+q.height)});
/* real characters on each full line (a paragraph's last line is excluded) */
[].forEach.call(document.querySelectorAll('.th-intro p,.page-sub'),function(p){
 var t=document.createTreeWalker(p,NodeFilter.SHOW_TEXT),n,g=document.createRange(),lines={};
 while((n=t.nextNode()))for(var i=0;i<n.length;i++){g.setStart(n,i);g.setEnd(n,i+1);var c=g.getClientRects()[0];
  if(c){var k=Math.round((c.top+c.height/2)/12)+':'+Math.round(c.left/2000);lines[k]=(lines[k]||0)+1}}
 var v=Object.keys(lines).map(function(k){return lines[k]});v.pop();r.lines=(r.lines||[]).concat(v)});
var flow=document.getElementById('bkFlow');
if(flow){var view=flow.parentElement,step=view.getBoundingClientRect().width+48,H=view.clientHeight,
 col=function(e){return Math.floor((e.getClientRects()[0].left-flow.getBoundingClientRect().left+24)/step)};
 r.clip=parseFloat(flow.style.height)-H;
 var sh=view.parentElement.getBoundingClientRect();r.a4=Math.round(sh.height*210/297-sh.width);
 r.low=[];r.split=[];r.badsplit=[];r.badge=[];
 [].forEach.call(flow.querySelectorAll('.th-h'),function(h){
  var y=(h.getBoundingClientRect().top-view.getBoundingClientRect().top)/H,b=h.querySelector('.wbadge').getBoundingClientRect();
  if(y>0.8)r.low.push(h.textContent);
  if(b.top>h.querySelector('h2').getBoundingClientRect().top+30)r.badge.push(h.textContent)});
 var at=function(e){return col(e.tagName==='TR'?e.querySelector('.c'):e)},prev=null;[].forEach.call(flow.querySelectorAll('.tbox.grouped'),function(x){
  var head=x.querySelector('thead tr'),c=head&&at(head);
  if(!head||[].some.call(x.querySelectorAll('tbody tr,.bk-cont'),function(e){return at(e)!==c}))r.badsplit.push('part spans pages or lacks header');
  if(x.classList.contains('cont')){r.split.push(at(prev.querySelector('thead tr'))+1+'>'+(c+1));
   if(!/table continues/.test(prev.textContent)||!/table continued/.test(x.textContent)||head.textContent!==prev.querySelector('thead tr').textContent)r.badsplit.push('continuation unmarked')}
  else if(prev&&x.parentElement===prev.parentElement&&x.previousElementSibling===prev)r.badsplit.push('split without header');
  prev=x})}
[].forEach.call(document.querySelectorAll('.tbox'),function(x){
 if(x.scrollWidth>x.clientWidth+1)r.tables.push(x.scrollWidth+'>'+x.clientWidth)});
var o=document.createElement('pre');o.id='probe';o.textContent=JSON.stringify(r);document.body.appendChild(o)});
</script>"""
MEASURE = []
for name, (w, h) in SIZES.items():
    tmp = BASE / f'_probe-{name}.html'
    tmp.write_text(read(BASE / f'{name}.html').replace('</body>', PROBE + '</body>'), encoding='utf-8', newline='')
    try:
        dom = subprocess.run([str(CHROME), '--headless=new', '--disable-gpu', '--hide-scrollbars',
                              '--user-data-dir=D:/scratch 2026/chrome-prof-theory', f'--window-size={w},{h}',
                              '--virtual-time-budget=3000', '--dump-dom', tmp.as_uri()],
                             capture_output=True, timeout=90).stdout.decode('utf-8', 'replace')
    finally:
        tmp.unlink()
    m = re.search(r'<pre id="probe">(.*?)</pre>', dom, re.S)
    check(m is not None, f'{name}: probe did not run')
    if not m:
        continue
    r = json.loads(m.group(1).replace('&gt;', '>').replace('&lt;', '<').replace('&amp;', '&'))
    MEASURE.append(f'{name}: {r}')
    check(not r['wrapped'], f'{name}: wrapped labels {r["wrapped"]}')
    if 'ipad' in name:
        check(not r['small'], f'{name}: small targets {r["small"]}')
    check(r['over'] <= 0, f'{name}: page wider than window by {r["over"]}')
    if r.get('lines'):
        check(max(r['lines']) <= 72, f'{name}: longest full line {max(r["lines"])} chars')
        check(sum(r['lines']) / len(r['lines']) >= 56, f'{name}: lines too short {r["lines"]}')
    check(not r['tables'], f'{name}: table overflows {r["tables"]}')
    if name.startswith('book'):
        check('low' in r, f'{name}: book probe missing')
        check(r.get('clip') == 0, f'{name}: page bottom clipped by {r.get("clip")}px')
        check(abs(r.get('a4', 99)) <= 1, f'{name}: sheet is not A4, off by {r.get("a4")}px')
        check(not r.get('low'), f'{name}: heading in last 20% {r.get("low")}')
        check(not r.get('badge'), f'{name}: tag off the heading line {r.get("badge")}')
        check(not r.get('badsplit'), f'{name}: table split {r.get("badsplit")}')

if __name__ == '__main__':
    print('\n'.join(MEASURE))
    if '--table' in sys.argv:
        print('\n'.join(TABLE))
    print('\n'.join('FAIL ' + f for f in FAIL))
    print(f'vars used {len(used)}, contrast rows {len(TABLE)}, failures {len(FAIL)}')
    sys.exit(bool(FAIL))
