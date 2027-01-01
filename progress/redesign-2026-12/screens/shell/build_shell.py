"""Reproducible static source build. No browser, rendering, app reads or network."""
from pathlib import Path
from html.parser import HTMLParser
from html import escape
import json, re, subprocess, hashlib

ROOT=Path(__file__).resolve().parent
PAGES={
 'gate-signin-laptop':('home','signin',['signin-new','signin-embedded','signin-file','signin-file-new']),
 'gate-signin-ipad-port':('home','signin',['signin-new','signin-embedded','signin-file','signin-file-new']),
 'gate-profiles-laptop':('home','profiles',['profiles-signed','profiles-offline','profiles-loading','profiles-empty']),
 'profile-edit-laptop':('home','profile-edit',['profile-upload','profile-new']),
 'manage-profiles-laptop':('home','manage-profiles',[]),
 'term-picker-laptop':('home','term-picker',['term-settings','term-unpublished']),
 'flagged-laptop':('warm','flagged',['flagged-empty']),
 'session-laptop':('warm','session',['session-running','session-paused','session-log']),
 'schedule-laptop':('warm','schedule',['schedule-edit','schedule-empty']),
 'schedule-ipad-port':('warm','schedule',['schedule-edit','schedule-empty']),
 'moved-laptop':('warm','moved',['moved-empty','moved-overflow']),
 'empty-term-laptop':('warm','empty-term',[]),
 'case-laptop':('marble','case',['case-previous','case-answered','case-revealed','case-correct','case-last']),
 'case-ipad-port':('marble','case',['case-previous','case-answered','case-revealed','case-correct','case-last']),
 'jump-laptop':('marble','jump',['jump-exam']),
 'report-laptop':('marble','report',[]),
 'mock-resume-laptop':('marble','mock-resume',['mock-expired']),
 'toast-laptop':('marble','toast',[]),
 'light-gate-signin-laptop':('home','signin',['signin-new','signin-embedded','signin-file','signin-file-new']),
 'light-schedule-laptop':('warm','schedule',['schedule-edit','schedule-empty'])
}
FAMILIES={'home':None,'warm':'../subject/warm/tokens-warm.css','marble':'../question/tokens-marble.css'}
MODALS={'jump','report','mock-resume'}
VOID={'img','input','br','hr','meta','link','source'}
# Every source style has a deterministic, auditable class replacement.
STYLE_RULES={}
TOKEN_MAP={'neuro':'line-focus','bad':'state-wrong','ok':'state-correct',
 'bad-bg':'fill-wrong','ok-bg':'fill-correct','bg-2':'fill-surface',
 'card':'fill-surface','fill':'fill-selected','tx':'tx-primary',
 'ink-2':'tx-muted','ink-3':'tx-muted','ink-4':'tx-muted','line-2':'line-control',
 'r-lg':'radius-lg','on-accent':'tx-on-brand','peds':'gold','buffer':'gold',
 'ent':'line-focus','ophtho':'state-correct'}
def style_class(style):
 cls='source-style-'+hashlib.sha256(style.encode()).hexdigest()[:12]
 value=re.sub(r'var\(--([\w-]+)\)',lambda m:'var(--'+TOKEN_MAP.get(m[1],m[1])+')',style)
 value=value.replace('#7a6a55','var(--fill-selected)').replace('undefined','var(--fill-surface)').replace('transparent','var(--shell-clear)').replace('rgba(109,76,125,.4)','var(--line-focus)')
 # Preserve static delay metadata without adding motion. Keep text fully opaque.
 value=value.replace('opacity:.7','opacity:1')
 if style=='background:var(--bad);border-color:var(--bad)':
  value='background:var(--fill-wrong);border-color:var(--state-wrong);color:var(--state-wrong);font-weight:700'
 STYLE_RULES[cls]=value
 return cls

def adapt_source(s):
 # Round 2 explicitly removes the duplicate lower back control in case pages.
 s=re.sub(r'<button class="tb-btn"[^>]*>\u2190</button>', '', s)
 if '<div class="qcard">' in s:
  s=s.replace('<div class="qcard">','<div class="case-layout"><div class="qcard">',1)
  s=s.replace('<div class="qactions">','</div><aside class="qactions" aria-label="Question actions">',1)
  s=s.replace('</div><div class="qtools qcase-tools">','</aside><div class="qtools qcase-tools">',1)
 return s

class Clean(HTMLParser):
 def __init__(self): super().__init__(convert_charrefs=True); self.parts=[]; self.stack=[]
 def handle_starttag(self,tag,attrs):
  a=dict(attrs); original=tag
  if tag=='img':
   src=a.get('src','')
   if src.startswith('assets/icon-'): return
   if src.startswith('ref/av/') and not (ROOT/src).is_file():
    self.parts.append('<span class="missing-portrait" aria-label="'+escape(a.get('alt',''),quote=True)+'"></span>');return
  if tag=='span' and a.get('class')=='ed-col': tag='button'; a['aria-label']='Change colour'
  if tag not in VOID:self.stack.append((original,tag))
  style=a.pop('style',None)
  if style is not None:a['class']=(a.get('class','')+' '+style_class(style)).strip()
  for k in list(a):
   if k.startswith('on'):a.pop(k)
  if tag=='button':
   a['type']='button'
   if a.get('title') and not a.get('aria-label'):a['aria-label']=a['title']
   if 'colb' in a.get('class',''):a['aria-label']='Profile colour';a['class']+=' colour-choice'
   if 'frtile' in a.get('class',''):a['aria-label']='Portrait frame'
  if tag=='input' and a.get('type')!='file':a.setdefault('aria-label',a.get('placeholder','Date' if a.get('type')=='date' else 'Name'))
  if tag=='input' and a.get('type')=='file':a['hidden']=None
  if tag=='textarea':a.setdefault('aria-label',a.get('placeholder','Your answer'))
  for k,v in list(a.items()):
   if v and 'var(' in v:
    a[k]=v.replace('var(--line-2)','var(--line-control)').replace('var(--ok)','var(--state-correct)')
  self.parts.append('<'+tag+''.join(' '+k if v is None else ' '+k+'="'+escape(v,quote=True)+'"' for k,v in a.items())+'>')
 def handle_endtag(self,tag):
  if tag in VOID:return
  mapped=self.stack.pop()[1] if self.stack else tag
  self.parts.append('</'+mapped+'>')
 def handle_data(self,data):self.parts.append(escape(data))
def clean(s):
 p=Clean();p.feed(adapt_source(s));return ''.join(p.parts)
class Inventory(HTMLParser):
 def __init__(self):super().__init__();self.words=[];self.controls=[];self.button=None
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if tag=='button':self.button=[a.get('aria-label') or a.get('title') or '',[]]
  if tag in ('input','textarea'):self.controls.append(tag+': '+(a.get('placeholder') or a.get('aria-label') or a.get('type','text')))
 def handle_data(self,d):
  if d.strip():self.words.append(d.strip())
  if self.button is not None:self.button[1].append(d)
 def handle_endtag(self,tag):
  if tag=='button' and self.button is not None:
   self.controls.append('button: '+(self.button[0] or ' '.join(''.join(self.button[1]).split()) or '[colour / frame choice]'));self.button=None
def inventory(s):p=Inventory();p.feed(s);return p
def capture():
 return json.loads(subprocess.check_output(['node',str(ROOT/'source_states.js')],cwd=ROOT,encoding='utf-8'))
HEADER='<header><span class="wordmark">HEROPHILUS</span><nav aria-label="Main">'+''.join('<button type="button">'+t+'</button>' for t in ['Home','Subjects','Mock exams','Review'])+'</nav><button type="button" class="due">Review due 38</button></header>'
BACKDROP='<iframe class="backdrop" src="../question/laptop-unanswered.html" title="Approved unanswered question backdrop" tabindex="-1" aria-hidden="true" inert></iframe>'
def page(name,family,state,variants,states):
 theme='light' if name.startswith('light-') else 'dark'
 links=['../../system/tokens.css']+([FAMILIES[family]] if FAMILIES[family] else [])+['tokens-shell.css','source-styles.css','shell.css']
 top='<!doctype html>\n<html lang="en" data-theme="'+theme+'" data-family="'+family+'"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Herophilus · '+state+'</title>'+''.join('<link rel="stylesheet" href="'+x+'">' for x in links)+'</head>'
 bodyclass=('ipad-port' if 'ipad-port' in name else 'laptop')+(' entrance' if family=='home' else '')
 content='<div id="state-content" data-source-state="'+state+'">'+states[state]+'</div>'
 if state in MODALS: body=BACKDROP+'<div class="overlay"><section class="dialog" role="dialog" aria-modal="true" aria-label="'+state+'">'+content+'</section></div>'
 elif state=='toast':body=BACKDROP+'<div class="toast">'+content+'</div>'
 elif family=='home':
  panel='<section class="gate-panel'+(' profile-dialog' if state=='profile-edit' else '')+'">'+content+'</section>'
  body='<main class="gate '+('signin' if state=='signin' else 'profile-modal' if state in ('profile-edit','manage-profiles') else '')+'"><button class="theme-control" type="button" aria-label="Switch colour theme">'+('Dark theme' if theme=='light' else 'Light theme')+'</button>'+panel+'</main>'
 else:body='<div class="screen">'+HEADER+'<main>'+content+'</main></div>'
 templates=''.join('<template id="state-'+k+'" data-source-state="'+k+'">'+states[k]+'</template>' for k in [state]+variants)
 script="""<script>
// Static source states only. No app state, storage, network, timers or motion.
function selectSourceState(){const key=location.hash.slice(1);const template=document.getElementById('state-'+key);if(template){const target=document.getElementById('state-content');target.replaceChildren(template.content.cloneNode(true));target.dataset.sourceState=key;}}
selectSourceState();addEventListener('hashchange',selectSourceState);
document.querySelector('.theme-control')?.addEventListener('click',()=>{const root=document.documentElement;root.dataset.theme=root.dataset.theme==='light'?'dark':'light';document.querySelector('.theme-control').textContent=root.dataset.theme==='light'?'Dark theme':'Light theme';});
</script>"""
 return top+'<body class="'+bodyclass+'">'+body+templates+script+'</body></html>\n'
def main():
 raw=capture();states={k:clean(v) for k,v in raw.items()}
 (ROOT/'source-styles.css').write_text('/* Generated token-based replacements for source inline styles. */\n'+'\n'.join('.'+k+' { '+v+'; }' for k,v in sorted(STYLE_RULES.items()))+'\n',encoding='utf-8')
 for name,(family,state,variants) in PAGES.items():(ROOT/(name+'.html')).write_text(page(name,family,state,variants,states),encoding='utf-8')
 manifest={name:{'family':f,'state':s,'variants':v} for name,(f,s,v) in PAGES.items()}
 (ROOT/'manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
 notes='''# S4 batch 3 — source-only round 1

20 pages: the brief enumerated 19 filenames; `manage-profiles-laptop.html` supplies the explicitly requested manageProfiles screen as number 20. All output is data awaiting human review. No rendering or visual inspection was performed. No app, theory sibling, git, network, deletion or process-kill operation was used.

Run `python build_shell.py` then `python check_shell.py` from this directory. The builder executes only extracted presentation functions from ref in a stubbed, isolated Node context. It never starts the application. The checker compares page templates against those source-function outputs, and checks tokens, colour pairs, geometry declarations and local references. Pixel fit and actual font fallback remain for a later render review.

## Decisions

Entrance uses the existing home harbour painting, referenced in place, with completely opaque reading panels and the home system palette. No new image, icon lettering, face or figure is drawn. Lists have warm tokens and no painted strip. Case and overlays have marble tokens. The answer pop-ups reference the approved unanswered page via an inert iframe; modal dialogs alone have a solid dim layer with no blur. No modal close cross is added: showModal supplies none. Toast has no dim layer, matching the real toast and superseding the first brief; it has no added dismiss control.

Normal online sign-in is the default: Sign in with Google, then Use a profile on this device →. With no profiles the latter is Continue without an account →. The file: variant reverses emphasis/order: Choose your profile → (or Create your profile → when empty), then disabled Sign in with Google and the exact offline explanation. The embedded-browser warning is retained as a source state. No OAuth or storage is wired in these review pages.

The original eight portrait choices remain. All eight supplied ref/av portraits appear in the profile editor. No face is synthesized or substituted. The eight colour choices are preserved but mapped to muted non-purple palette roles. Frame controls retain plain/mount/moulding/walnut structure. Profile names and PIN are specimen. Google and app image marks are omitted rather than redrawn as letter-like art.

Case keeps the previous-question arrow and removes the duplicate lower subject-back arrow as requested in Round 2. Redundant controls retained: schedule individual done/missed controls and Edit schedule; jump number field/Go and grid plus Next unanswered/First wrong; report Copy it instead alongside Send. The profile image upload input remains hidden behind Upload a photo. State templates preserve mutually exclusive branches without putting incompatible controls on the same screen. Open a listed #state URL to inspect that source state; no extra state-picker feature is added.

## Round 2

Source checks only; all output awaits human review. Layout and cropping still need render review.

1. `build_shell.py` converts every source inline style to a deterministic class in `source-styles.css`, with legacy colours mapped to loaded tokens. `shell.css` sizes jump/schedule swatches and flagged row dots. Schedule done/missed buttons retain distinct check/cross icons and now use correct/wrong colours, including selected borders, on laptop, iPad and light pages.
2. Profile Delete receives wrong-state fill, border and text through its replacement class; Cancel keeps neutral styling.
3. All eight `ref/av/*.jpg` portraits are referenced in profile-edit, including the five newly supplied files. The checker rejects missing portraits.
4. `shell.css` anchors the profile preview beside the heading, gives Upload its source bottom spacing, and makes all four frame tiles 80 by 88 pixels.
5. `.entrance.ipad-port` positions the harbour background at the right edge to retain the lighthouse in the portrait crop.
6. `source_states.js` uses 1st/2nd semester specimen names, matching `ref/theory.js` termChips; termName returns that supplied name.
7. `build_shell.py` adapts all case states into reading content, a right action card and footer. `shell.css` follows the approved question layout's 224px action column and 48px gap; portrait stacks the card. The duplicate lower back control is removed; previous-question remains.
8. Session empty cards now fill the same available width as setup cards in `shell.css`.
9. Moved states use lining, tabular numerals in `shell.css`.
10. `toast-laptop.html` keeps the approved backdrop without an overlay or scrim. The first brief's dimming request is superseded.

`check_shell.py` checks inline-style replacement classes and declarations for every captured state, all eight portrait references, no toast scrim, case structure and one back arrow, and semantic keys/marks. No rendering performed.

## motion / figure, decided at build

No Clepsydra at any corner, session heading, minutes statistics, or empty-session illustration. No other ico() figures are drawn. Gate video, orb field, stagger animation and splash artwork are omitted. The source Clepsydra wording stays verbatim. Session timing is a frozen specimen, with its simple progress ring retained. Layer roles: figure 150, gate 200, confetti 250, modal 300, toast 400; omitted figure/confetti roles remain reserved tokens. No animation, transition or timeout runs in delivered pages.

## Specimen values

Nour, Omar, Salma; profile IDs and PIN 1234; Year 1–6 option range (TERMS is not supplied), Year 4 / semester 2 selection; 38 due; four flags chosen from sample-data resultsWrong; schedule dates 1–4 Jan 2027, two study items on 1 Jan and the catch-up allocation, marks and counts; timer 18:00, 12 answers, 7 focus minutes; log date/time and 50 minutes, 2 blocks, 40 questions, 75% accuracy; jump 20 questions with current 8, example correctness and flags; saved-paper running and expired deadlines. Module names and flagged stems come unchanged from ../exam/ref/sample-data.json. Otalgia and Maculopapular exanthems are supplied reference names. All other plan text is labelled specimen text.

sample-question.json has no free-text case: case stem, answer and rubric are the literal neutral “specimen text”; chapter is Specimen case. No clinical facts are invented. Previous-attempt scores, all verdict states and confidence controls are specimens. Empty-term page uses an unpublished specimen semester. Toast “Flagged” is the real toggleFlag message, frozen without its usual 2500 ms expiry.

## Contrast and source-check limits

<!-- CONTRAST -->

All controls have a 48px minimum height and width (including iPad), nowrap labels, and wrapping control groups. Long report choices use a full-width 14px row. Long flagged stems use 14px in a full-width laptop row. Checker measures button text with local Arial where available and uses conservative per-layout width budgets; this is source evidence, not a rendered-layout assertion. Neutral control boundaries, action fills, focus outlines and selected borders are checked separately. Decorative separators are not control boundaries. Portrait artwork is not UI text and is excluded from contrast pairs. The approved iframe is referenced unchanged and is outside this round's stylesheet changes.

## Page and source-state inventory

The default state appears first; alternatives live in template elements and are reachable by the stated URL fragment. All text below is extracted from the source-function output after icon/art omission, not independently rewritten copy.
'''
 for name,(_,state,variants) in PAGES.items():
  notes+='\n### '+name+'.html\n\nDefault: `'+state+'`. Alternatives: '+(', '.join('`#'+v+'`' for v in variants) or 'none')+'.\n'
  for key in [state]+variants:
   inv=inventory(states[key]);notes+='\n**'+key+'**\n\nControls: '+('; '.join(inv.controls) or 'none')+'.\n\nWording: '+' | '.join(inv.words)+'\n'
 (ROOT/'NOTES.md').write_text(notes,encoding='utf-8')
 print('Built 20 pages and source-state inventory; no rendering performed.')
if __name__=='__main__':main()
