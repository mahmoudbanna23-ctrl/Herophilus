"""Static theory-reader specimens. All lecture text comes from ref/sample-theory.json."""
from pathlib import Path
import html
import json
import re

BASE = Path(__file__).resolve().parent
DATA = json.loads((BASE / 'ref' / 'sample-theory.json').read_text(encoding='utf-8'))
CH = DATA['chapter']
NAME = 'Maculopapular exanthems'
LBL = {'must': 'must know', 'high': 'high yield', 'know': 'background'}
SUB = ('High-yield summaries written from the question bank \u2014 what the examiners actually test, '
       'in the order they test it. Each lecture opens as one continuous document you can read '
       'straight through or save as a PDF.')
PAGES = {
    'home-laptop': ('laptop', 'home', 'dark'),
    'list-laptop': ('laptop', 'list', 'dark'),
    'doc-laptop': ('laptop', 'doc', 'dark'),
    'doc-ipad-port': ('portrait touch', 'doc', 'dark'),
    'doc-light': ('laptop', 'doc', 'light'),
    'book-laptop': ('laptop', 'book', 'dark'),
    'book-ipad-land': ('landscape touch', 'book', 'dark'),
    'book-light-laptop': ('laptop', 'book', 'light'),
}
SPECIMEN_PAGE = {'book-laptop': 3, 'book-ipad-land': 2, 'book-light-laptop': 3}  # zero-based page shown
SPECIMEN_ROWS = [  # real chapter names (subject/ref/modules.js); counts are specimens
    ('Bacterial infections and Kawasaki', 8, 5, 12), ('Maculopapular exanthems', None, None, None),
    ('Vesicular exanthems', 7, 4, 9), ('Immunity and immunodeficiency', 8, 4, 10),
    ('Vaccination and stewardship', 6, 3, 7), ('Allergy', 7, 3, 11),
    ('Pneumonia', 6, 4, 14), ('Asthma', 9, 5, 18), ('Bronchiolitis', 5, 3, 8),
]
BEFORE = [('The febrile child and meningitis', 10, 6, 21)]


def esc(s):
    # U+FE0F would turn the source's warning sign into a colour emoji; U+FE0E keeps it as text.
    return html.escape(s, quote=False).replace('\ufe0f', '\ufe0e')


def inline(s):
    s = re.sub(r'\*\*\*(.+?)\*\*\*', r'<strong><em>\1</em></strong>', esc(s))
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    return re.sub(r'(^|[^*])\*([^*]+?)\*', r'\1<em>\2</em>', s)


def table(rows, book):
    if len(rows) > 1 and re.match(r'^[|\s:-]+$', rows[1]) and '-' in rows[1]:
        rows = rows[:1] + rows[2:]

    def cells(r):
        c = r.split('|')
        if c and not c[0].strip():
            c.pop(0)
        if c and not c[-1].strip():
            c.pop()
        return [x.strip() for x in c]
    head = cells(rows[0])
    cols = len(head)
    kind = 'wide' if cols > 3 else 'narrow'
    labels = [html.escape(re.sub(r'\*', '', c), quote=True) for c in head]
    if book and cols > 3:
        return grouped(head, [cells(r) for r in rows[1:]])
    out = f'<div class="tbox {kind}"><table class="th-table"><thead><tr>'
    out += ''.join(f'<th scope="col">{inline(c)}</th>' for c in head) + '</tr></thead><tbody>'
    for r in rows[1:]:
        out += '<tr>' + ''.join(
            f'<td data-label="{labels[i] if i < cols else ""}">{inline(c)}</td>'
            for i, c in enumerate(cells(r))) + '</tr>'
    return out + '</tbody></table></div>'


def grouped(head, body):
    """A page cannot hold more than three columns: neighbouring columns share one, in source order."""
    n = len(head)
    groups = [range(0, n - 3), range(n - 3, n - 1), range(n - 1, n)] if n > 4 else [range(0, 1), range(1, 3), range(3, n)]

    def row(c, tag, attr=''):
        return '<tr>' + ''.join(
            f'<{tag}{attr}>' + ''.join(f'<span class="c">{inline(c[i])}</span>' for i in g if i < len(c)) + f'</{tag}>'
            for g in groups) + '</tr>'
    return ('<div class="tbox wide grouped"><table class="th-table"><thead>' + row(head, 'th', ' scope="col"')
            + '</thead><tbody>' + ''.join(row(r, 'td') for r in body) + '</tbody></table></div>')


def lead(t):
    m = re.match(r'<strong>([^<]*?)</strong>', t)
    if not m:
        return t
    inner = m.group(1)
    cut = re.search(r'[:\u2014]', inner[:44])
    if cut and cut.start() > 0:
        n = cut.start() + 1
    elif len(inner) <= 44:
        n = len(inner)
    else:
        return t
    return f'<strong><span class="lt">{inner[:n]}</span>{inner[n:]}</strong>' + t[m.end():]


def markdown(s, book):
    out, para, items, tbl = [], [], [], []

    def flush(keep=''):
        if para and keep != 'p':
            out.append('<p>' + ' '.join(para) + '</p>')
            para.clear()
        if items and keep != 'l':
            out.append('<ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>')
            items.clear()
        if tbl and keep != 't':
            out.append(table(tbl, book))
            tbl.clear()
    for line in s.split('\n'):
        t = line.strip()
        if t.startswith('|'):
            flush('t')
            tbl.append(t)
        elif not t:
            flush()
        elif t.startswith('> '):
            flush()
            out.append('<blockquote>' + inline(t[2:]) + '</blockquote>')
        elif t.startswith('- '):
            flush('l')
            items.append(lead(inline(t[2:])))
        elif t.startswith('### '):
            flush()
            out.append('<h3 class="th-sub">' + inline(t[4:]) + '</h3>')
        elif t.startswith('Src:'):
            flush()
            out.append('<p class="src">' + inline(t) + '</p>')
        else:
            flush('p')
            para.append(lead(inline(t)))
    flush()
    return ''.join(out)


def button(label, cls='', attrs=''):
    return f'<button type="button" class="{cls}" {attrs}>{label}</button>'


def header():
    # The approved home has no item for notes, so none is marked current here.
    nav = ''.join(button(x) for x in ('Home', 'Subjects', 'Mock exams', 'Review'))
    return (f'<header><span class="wordmark">HEROPHILUS</span><nav aria-label="Main">{nav}</nav>'
            f'{button("Review due&nbsp; 38", "due")}</header>')


def eyebrow(text):
    return f'<div class="eyebrow">{text}</div>'


def home():
    # ENT / Ophthalmology / Neuropsychiatry counts are specimens (NOTES.md)
    cards = [('ENT', 30), ('Ophthalmology', 36), ('Neuropsychiatry', 36), ('Pediatrics', 51)]
    out = f'<main class="index">{eyebrow("Study notes")}<h1>Theory</h1><p class="page-sub">{SUB}</p><div class="mods">'
    for name, n in cards:
        out += (f'<button type="button" class="mod-card"><span class="mod-name">{name}</span>'
                f'<span class="mod-meta">{n} lectures written</span></button>')
    return out + '</div></main>'


def counts():
    secs = CH['sections']
    qs = []
    for s in secs:
        qs += [q for q in s.get('qs', []) if q not in qs]
    return secs, sum(1 for s in secs if s.get('w') == 'must'), qs


def lecture_list():
    secs, must, _ = counts()
    linked = sum(len(s.get('qs', [])) for s in secs)
    out = (f'<main class="index">{button("\u2190 Theory", "quiet back")}{eyebrow("Pediatrics")}'
           '<h1>Pediatrics notes</h1><p class="page-sub">Tap a lecture to open its full summary.</p><div class="rows">')
    for name, n, m, q in BEFORE + SPECIMEN_ROWS:
        if n is None:
            n, m, q = len(secs), must, linked
        out += (f'<button type="button" class="th-ch"><span class="ch-dot"></span><span class="n">{name}</span>'
                f'<span class="m">{n} sections \u00b7 {m} must-know \u00b7 {q} linked Qs</span></button>')
    return out + '</div></main>'


def acts():
    _, _, qs = counts()
    test = button(f'\u25b6\ufe0e Test the lecture ({len(qs)})', 'primary') if qs else ''
    return (f'<div class="bk-top">{button("\u2190 Pediatrics notes", "quiet back")}'
            f'<div class="bk-acts">{test}{button("Save as PDF")}</div></div>')


def lecture(book):
    secs, must, qs = counts()
    out = (f'<div class="bk-title">{eyebrow("Pediatrics")}<h1>{esc(NAME)}</h1>'
           f'<div class="doc-meta">{len(secs)} sections \u00b7 {must} must-know \u00b7 {len(qs)} linked questions</div></div>')
    if CH.get('intro'):
        out += f'<div class="th-intro">{markdown(CH["intro"], book)}</div>'
    for i, s in enumerate(secs):
        w = s.get('w') or 'know'
        out += (f'<section class="th-sec {w}" id="sec-{s["id"]}"><div class="th-h"><span class="th-num">{i+1:02d}</span>'
                f'<h2>{esc(s["h"])}</h2><span class="wbadge {w}">{LBL[w]}</span></div>'
                f'<div class="th-body">{markdown(s["body"], book)}</div>')
        n = len(s.get('qs', []))
        if n:
            out += (f'<div class="th-test"><span class="lbl">Test yourself \u2014</span>'
                    f'{button(f"{n} question{chr(115) if n != 1 else chr(32) * 0} on this", "primary")}</div>')
        out += '</section>'
    return out


def doc():
    return f'<main class="doc">{acts()}<article class="lecture">{lecture(False)}</article></main>'


def chevron(d):
    path = 'M15 5l-7 7 7 7' if d == 'l' else 'M9 5l7 7-7 7'
    return (f'<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" fill="none" '
            f'stroke="currentColor" stroke-width="1.5"><path d="{path}"/></svg>')


PAGINATE = """<script>
/* after load: measured at parse time, the sheet can still be the wrong width */
window.addEventListener('load',function(){
  var flow=document.getElementById('bkFlow'),view=flow.parentElement,gap=48;
  /* the page counter takes its line before the page is measured, or the foot clips the last line */
  document.getElementById('bkNum').textContent='Page';
  /* the column width is fractional; a rounded one drifts a pixel a page */
  var w=view.getBoundingClientRect().width,H=view.clientHeight;flow.style.height=H+'px';flow.style.columnWidth=w+'px';
  var step=w+gap;
  function col(el){return Math.floor((el.getClientRects()[0].left-flow.getBoundingClientRect().left+gap/2)/step)}
  function note(text){var p=document.createElement('p');p.className='bk-cont';p.textContent=text;return p}
  /* Chrome reports rows and cells at the table's first fragment; the text inside them is reliable. */
  function colRow(tr){return col(tr.querySelector('.c'))}
  /* Measure a fresh layout: after DOM moves Chrome keeps stale table fragments. */
  function relay(){flow.style.display='none';void flow.offsetHeight;flow.style.display=''}
  /* Put earlier continuations back, before the table start moves to another page. */
  function merge(box){
    var body=box.querySelector('tbody'),n;
    while((n=box.nextElementSibling)&&n.classList.contains('cont')){
      [].slice.call(n.querySelectorAll('tbody tr')).forEach(function(r){body.appendChild(r)});n.remove()}
    [].slice.call(box.querySelectorAll('.bk-cont')).forEach(function(p){if(p.textContent==='table continues')p.remove()});
  }
  /* Split a table where the page breaks: header repeated, both halves marked.
     Every part is re-measured after each move, because the header can drift back. */
  function split(first){
    var box=first;
    for(var guard=0;guard<40;guard++){
      relay();
      var head=box.querySelector('thead'),rows=[].slice.call(box.querySelectorAll('tbody tr')),c=colRow(head.rows[0]),i=0;
      while(i<rows.length&&colRow(rows[i])===c)i++;
      if(i===rows.length){
        var after=box.nextElementSibling;
        if(after&&after.classList.contains('cont')){box=after;continue}
        return;
      }
      if(i===0){
        /* not even one row fits under the header: the heading travels with its table */
        var sec=box.closest('.th-sec');
        merge(first);box=first;
        if(!sec.classList.contains('brk')&&col(sec.querySelector('.th-h'))===c)sec.classList.add('brk');
        else first.classList.add('brk');
        continue;
      }
      var next=box.cloneNode(false),table=box.querySelector('table').cloneNode(false),body=document.createElement('tbody');
      next.className='tbox wide grouped cont brk';
      table.appendChild(head.cloneNode(true));table.appendChild(body);
      next.appendChild(note('table continued'));next.appendChild(table);
      rows.slice(i).forEach(function(r){body.appendChild(r)});
      box.after(next);
      var end=note('table continues');box.appendChild(end);
      relay();
      while(col(end)!==c&&i>1){i--;body.insertBefore(rows[i],body.firstChild);relay()}
    }
  }
  /* Document order, one pass: each fix only moves what follows it. */
  [].slice.call(flow.querySelectorAll('.th-h,.tbox.grouped')).forEach(function(el){
    if(el.classList.contains('tbox'))return split(el);
    relay();
    if(el.getBoundingClientRect().top-view.getBoundingClientRect().top>H*0.8)el.parentElement.classList.add('brk');
  });
  var left=flow.getBoundingClientRect().left,max=0,node,
      tw=document.createTreeWalker(flow,NodeFilter.SHOW_TEXT),r=document.createRange();
  while((node=tw.nextNode())){if(!node.nodeValue.trim())continue;r.selectNodeContents(node);
    [].forEach.call(r.getClientRects(),function(c){if(c.width&&c.height)max=Math.max(max,c.left-left)})}
  var asked=location.hash.match(/p=([0-9]+)/);
  var pages=Math.floor((max+gap/2)/step)+1,page=Math.min(asked?asked[1]-1:PAGE_NO,pages-1),run='';
  [].forEach.call(flow.querySelectorAll('.th-sec'),function(s){
    if(col(s.querySelector('.th-h'))<=page)run=s.querySelector('h2').textContent});
  relay();flow.style.position='relative';flow.style.left=(-page*step)+'px';
  document.getElementById('bkRun').textContent=run;
  document.getElementById('bkNum').textContent='Page '+(page+1)+' of '+pages;
  document.getElementById('bkProg').style.width=(pages<2?100:page/(pages-1)*100)+'%';
  document.getElementById('bkPrev').disabled=page<=0;
  document.getElementById('bkNext').disabled=page>=pages-1;
});
</script>"""


def book(name):
    return (f'<main class="reader">{acts()}<div class="bk-stage">'
            f'<button type="button" class="bk-btn" id="bkPrev" aria-label="Previous page">{chevron("l")}</button>'
            f'<div class="bk-sheet"><div class="bk-run"><span>{esc(NAME)}</span><span class="r" id="bkRun"></span></div>'
            '<div class="bk-view"><div class="bk-tap l" title="Previous page"></div><div class="bk-tap r" title="Next page"></div>'
            f'<div class="bk-flow" id="bkFlow">{lecture(True)}</div></div><div class="bk-foot" id="bkNum"></div></div>'
            f'<button type="button" class="bk-btn" id="bkNext" aria-label="Next page">{chevron("r")}</button></div>'
            '<div class="bk-prog"><i id="bkProg"></i></div></main>'
            + PAGINATE.replace('PAGE_NO', str(SPECIMEN_PAGE[name])))


def build():
    for name, (layout, kind, theme) in PAGES.items():
        body = {'home': home, 'list': lecture_list, 'doc': doc}.get(kind, lambda: book(name))()
        attr = ' data-theme="light"' if theme == 'light' else ''
        page = (f'<!doctype html><html lang="en"{attr}><head><meta charset="utf-8">'
                '<meta name="viewport" content="width=device-width,initial-scale=1">'
                f'<title>Theory \u00b7 {name}</title>'
                '<link rel="stylesheet" href="../../system/tokens.css">'
                '<link rel="stylesheet" href="../question/tokens-marble.css">'
                '<link rel="stylesheet" href="theory.css"></head>'
                f'<body class="{layout} {kind}-page"><div class="screen">{header()}{body}</div></body></html>')
        (BASE / f'{name}.html').write_text(page, encoding='utf-8', newline='')


if __name__ == '__main__':
    build()
    print('built', len(PAGES))
