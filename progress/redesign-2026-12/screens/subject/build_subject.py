from pathlib import Path
import re, html, json
base=Path(__file__).parent
s=(base/'ref/modules.js').read_text(encoding='utf-8').split("{id:'pediatrics'",1)[1]
s=re.sub(r'/\*.*?\*/','',s,flags=re.S)
groups=[]
for m in re.finditer(r"\{name:'([^']+)',\s*(?:paper:(\d),\s*)?chapters:\[(.*?)\]\s*\}",s,re.S):
 groups.append((m[1],int(m[2] or 0),re.findall(r"\['([^']+)','([^']+)'\]",m[3])))
assert len(groups)==22, len(groups)
rows={}; i=0
for name,paper,chapters in groups:
 for cid,title in chapters:
  count=0 if cid=='mental' else (40 if not paper else 24+(i*7)%55)
  done=count if i in (4,17,36,52) else (0 if i%5==2 else int(count*(12+(i*17)%77)/100))
  rows[cid]=(count,done,58+(i*11)%38 if done else None)
  i+=1
total=sum(r[0] for r in rows.values()); done=sum(r[1] for r in rows.values()); pct=round(done/total*100)
accuracy=round(sum(d*a for _,d,a in rows.values() if a is not None)/done)
def button(text,cls='',extra=''):return f'<button type="button" class="{cls}" {extra}>{text}</button>'
def gauge(pct):return f'<div class="gauge" role="img" aria-label="{pct}% answered"><span style="width:{pct}%"></span></div>'
header='<header><span class="wordmark">HEROPHILUS</span><nav aria-label="Main navigation">'+''.join(button(x,'', 'aria-current="page"' if x=='Subjects' else '') for x in ['Home','Subjects','Mock exams','Review'])+'</nav>'+button('Review due <span class="accent">38</span>','due')+'</header>'
hero='<div class="back-actions">'+button('← Dashboard','quiet')+button('Open saved mock exam')+'</div>'+f'<section class="hero" aria-labelledby="subject-title"><div><p class="muted label">4th year · 2nd semester</p><h1 id="subject-title">Pediatrics</h1><p class="muted">{len(rows)} chapters · {total:,} questions · 2 papers</p></div><div class="summary"><span class="number">{pct}%</span><div class="summary-detail"><p>Overall progress</p>{gauge(pct)}<small>{done:,} / {total:,} answered · {accuracy}% accuracy</small></div></div></section>'
actions='<section aria-label="Study actions"><div class="actions">'
for p in [1,2]:
 ids=[cid for _,paper,chs in groups if paper==p for cid,_ in chs]
 count=sum(rows[c][0] for c in ids); d=sum(rows[c][1] for c in ids)
 actions+=f'<div class="card"><h2>Paper {p}</h2><div class="action-buttons">'+button(f'Practise all Paper {p} · {count:,}','primary')+button(f'Unanswered Paper {p} · {count-d:,}')+'</div></div>'
actions+='</div><div class="utility">'+button('Mock exam')+button('Review deck · 38 due')+button('Theory · soon','','disabled')+button('All topics ›','quiet topics')+'</div></section>'
# Explicit four-bank selection: live filter retains its Show all reset.
banks='<section class="sources" aria-label="Question bank filter"><div class="banks"><span class="label muted">Source</span>'
for name,cl,n in [('Endpoint','endpoint',1480),('House','house',640),('Grade Gain','grade',520),('Self assessment','self',780)]:
 banks+=button(f'{name} · {n:,}',f'chip {cl}','aria-pressed="true"')
banks+=button('Show all','quiet')
banks+='</div><p class="muted label">All sources selected. Shared questions count in each bank.</p></section>'
body='<section class="catalogue" aria-label="Chapters"><h2>Chapters</h2><p class="theory"><span class="lock-marker" aria-hidden="true"></span>Theory · Locked for all chapters</p>'; last=None
for gi,(name,paper,chs) in enumerate(groups):
 if paper!=last:
  if last is not None:body+='</section>'
  label=f'Paper {paper}' if paper else 'Model Final Exams'
  amount=sum(len(c) for _,p,c in groups if p==paper)
  body+=f'<section class="paper" aria-label="{label}"><div class="paper-title"><h2>{label}</h2><small>{amount} chapters'+(' · Separate from paper practice' if not paper else '')+'</small></div>'
  last=paper
 body+=f'<section class="group" aria-label="{html.escape(name)}">'
 if len(chs)>1:
  body+=f'<div class="group-heading"><span class="group-index">{gi+1:02d}</span><h3>{html.escape(name)}</h3></div>'
 body+='<div class="rows">'
 for cid,title in chs:
  count,d,acc=rows[cid]; pc=round(d/count*100) if count else 0
  resume=' · Continue' if cid=='normal-dev' else (' · Restart' if cid=='pedep-mf1' else '')
  if cid=='pedep-mf1':
   # Restart denotes a completed session, not completion of every question in the bank.
   pass
  content=f'<span><span class="chapter-name">{html.escape(title)}{resume}</span><small>{count} questions'+(' · No questions added' if not count else f' · {acc}% accuracy' if acc else ' · Not started')+'</small></span>'
  content+=f'<span><small>{d} / {count} answered · {pc}%</small>{gauge(pc)}</span>' if count else '<span><small>Progress unavailable</small></span>'
  body+=button(content,'chapter'+(' disabled' if not count else ''),f'data-chapter="{cid}"'+(' disabled' if not count else ''))
 body+='</div></section>'
body+='</section></section>'
footer=''
for file,cls in [('laptop.html','laptop'),('ipad-landscape.html','landscape touch'),('ipad-portrait.html','portrait touch')]:
 out='<!doctype html>\n<html lang="en"><head><meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n<title>Pediatrics · Herophilus</title>\n<link rel="stylesheet" href="../../system/tokens.css">\n<link rel="stylesheet" href="subject.css">\n</head>\n'+f'<body class="{cls}"><div class="screen">{header}<main>{hero}{actions}{banks}{body}{footer}</main></div></body></html>\n'
 (base/file).write_text(out,encoding='utf-8')
print(json.dumps({'groups':len(groups),'chapters':len(rows),'questions':total,'answered':done,'progress':pct}))
