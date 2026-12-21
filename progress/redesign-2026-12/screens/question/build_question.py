"""Offline static review specimens; all question copy comes from the JSON."""
from pathlib import Path
import html
import json
import re

BASE = Path(__file__).resolve().parent
PAGES = {
    'laptop-unanswered': ('laptop', 'unanswered', 'dark'),
    'laptop-answered': ('laptop', 'answered', 'dark'),
    'laptop-exam': ('laptop', 'exam', 'dark'),
    'laptop-light': ('laptop', 'unanswered', 'light'),
    'ipad-land-unanswered': ('landscape touch', 'unanswered', 'dark'),
    'ipad-land-answered': ('landscape touch', 'answered', 'dark'),
    'ipad-port-unanswered': ('portrait touch', 'unanswered', 'dark'),
    'ipad-port-answered': ('portrait touch', 'answered', 'dark'),
}
esc = html.escape

def inline(text):
    text = esc(text)
    text = re.sub(r'`([^`]+)`', r'<code>\1</code>', text)
    text = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', text)
    return re.sub(r'\*([^*]+)\*', r'<em>\1</em>', text)

def markdown(text):
    blocks = []
    for block in text.split('\n\n'):
        if block.startswith('|'):
            rows = block.splitlines()
            cells = lambda row: [inline(c.strip()) for c in row.strip('|').split('|')]
            head = ''.join('<th scope="col">'+c+'</th>' for c in cells(rows[0]))
            body = ''.join('<tr>'+''.join('<td>'+c+'</td>' for c in cells(row))+'</tr>' for row in rows[2:])
            blocks.append('<table><thead><tr>'+head+'</tr></thead><tbody>'+body+'</tbody></table>')
        else:
            blocks.append('<p>'+inline(block)+'</p>')
    return ''.join(blocks)

def button(label, control, cls='', attrs=''):
    return f'<button type="button" class="{cls}" data-control="{control}" {attrs}>{label}</button>'

def icon(kind):
    paths = {'verdict': '<circle cx="12" cy="12" r="9"></circle><path d="M12 7v6m0 3v1"></path>',
             'explain': '<path d="M4 14h16l-3 5H7zM16 14l4-3M11 11c-3-3 2-4 1-8 4 4 4 6 1 8"></path>'}
    return '<svg class="icon" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">'+paths[kind]+'</svg>'

def build(name, layout, state, theme, q):
    answered = state == 'answered'
    exam = state == 'exam'
    # Deterministic wrong specimen; never alter the supplied answer index.
    wrong = next(i for i in range(len(q['options'])) if i != q['answer'])
    nav = ''.join(button(label, 'nav-'+key, attrs='aria-current="page"' if key=='subjects' else '') for key,label in [('home','Home'),('subjects','Subjects'),('mock','Mock exams'),('review','Review')])
    header = f'<header><span class="wordmark">HEROPHILUS</span><nav aria-label="Main">{nav}</nav>{button("Review due&nbsp; 38", "review-due", "due")}</header>'
    head = f'<div class="reading-head"><span>{esc("Maculopapular exanthems")}</span>{button("8 / 20", "jump", attrs="title=\"Jump to a question (J)\"")}'
    if exam:
        head += '<span class="exam-clock" title="Time left in this paper">12:40</span>'
    head += '</div>'
    stem = esc(q['stem'])
    if answered:
        phrase = '3 day history of cough and fever'
        assert phrase in q['stem']
        stem = stem.replace(phrase, '<mark>'+phrase+'</mark>', 1)
    pens = ''.join(button('', 'pen-'+key, 'pen '+key, f'title="{label} highlighter" aria-label="{label} highlighter"') for key,label in [('yellow','Yellow'),('green','Green'),('pink','Pink'),('blue','Blue')])
    marker = '<div class="marker"><span>Marker</span>'+pens+button('⌫','eraser',attrs='title="Eraser" aria-label="Eraser"')
    if answered:
        marker += button('Clear all', 'clear')
    marker += '<span class="hint">Pick a colour to start</span></div>'
    notice = '<div class="two-right">Two sources mark different answers here. Both count as right — read the explanation.</div>' if q.get('alsoRight') else ''
    figure = f'<figure><img src="ref/{esc(q["image"])}.jpg" alt="{esc(q["imgAlt"])}" width="270" height="345"></figure>'
    options = '<div class="options" aria-label="Answer options">'
    for i, option in enumerate(q['options']):
        cls = 'option'
        status = ''
        if answered and i == q['answer']:
            cls += ' correct'; status = '<span class="result">✓ Correct answer</span>'
        elif answered and i == wrong:
            cls += ' wrong'; status = '<span class="result">× Your answer · Wrong</span>'
        elif not answered and i == 4:
            cls += ' struck'
        options += f'<div class="{cls}">'+button(f'<span class="letter">{chr(65+i)}</span><span class="option-text">{esc(option)}</span>{status}',f'option-{i}','option-answer','disabled' if answered else 'aria-pressed="false"')
        if not answered:
            label = 'Restore option' if i==4 else 'Strike out option'
            options += button('<span aria-hidden="true">—</span>', f'strike-{i}', 'strike', f'aria-label="{label}" title="{label}" aria-pressed="{str(i==4).lower()}"')
        options += '</div>'
    options += '</div>'
    explanation = ''
    if answered:
        explanation = f'<p class="verdict">{icon("verdict")}Not quite — the answer is {chr(65+q["answer"])}</p><section class="confidence"><p>How sure were you? This sets when it comes back.</p><div class="row">'+''.join(button(label,'confidence-'+str(i)) for i,label in enumerate(('Guessed','Unsure','Confident')))+'</div></section>'
        explanation += '<details class="explanation" open><summary data-control="explanation">'+icon('explain')+'Explain this answer<span aria-hidden="true"> ▾</span></summary><div id="explanation-copy">'+markdown(q['explanation'])+'</div><section class="objective"><h2>Educational objective</h2>'+markdown(q['objective'])+'</section></details>'
        explanation += '<div class="foot">'+button('Write a note on this','note')+button('Something wrong here?','report')+'</div>'
    if exam:
        primary = button('Next →','next','primary')
        secondary = button('←','previous',attrs='aria-label="Previous question"')+button('Flag','flag')+'<span>13 unanswered</span>'+button('Hand in','hand-in')
    elif answered:
        primary = button('Next →','next','primary')
        secondary = button('Flag','flag')+button('←','previous',attrs='aria-label="Previous question"')
    else:
        primary = button('Check answer','check','primary','disabled')
        secondary = button('Flag','flag')+button('←','previous',attrs='aria-label="Previous question"')+button('Skip →','skip')
    actions = f'<aside class="actions" aria-label="Question actions"><div>{primary}</div><div class="secondary">{secondary}</div></aside>'
    bank_labels = {'house': ('House','house'), 'selfassess': ('Self assessment','self')}
    tags = ''.join(f'<span class="tag {bank_labels[key][1]}">{bank_labels[key][0]}</span>' for key in [q['bank']]+q.get('alsoIn',[]))
    tools = '<div class="tools">'+button('←','back',attrs='aria-label="Back to Pediatrics"')+f'<span class="tag">{esc("Maculopapular exanthems")}</span>{tags}<span class="source">{esc(q["source"])}</span></div>'
    return f'<!doctype html>\n<html lang="en" data-theme="{theme}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Herophilus · Question 8 · {state}</title><link rel="stylesheet" href="../../system/tokens.css"><link rel="stylesheet" href="tokens-marble.css"><link rel="stylesheet" href="question.css"></head><body class="{layout}" data-state="{state}"><div class="screen">{header}<main>{head}<div class="question-layout"><article><div class="stem" id="stem">{stem}</div>{marker}{notice}{figure}{options}{explanation}</article>{actions}{tools}</div></main></div></body></html>\n'

def main():
    q = json.loads((BASE/'ref/sample-question.json').read_text(encoding='utf-8-sig'))
    assert type(q['answer']) is int and 0 <= q['answer'] < len(q['options'])
    for name, (layout,state,theme) in PAGES.items():
        (BASE/(name+'.html')).write_text(build(name,layout,state,theme,q),encoding='utf-8')
    print('Built eight static question specimens from sample-question.json.')

if __name__ == '__main__':
    main()
