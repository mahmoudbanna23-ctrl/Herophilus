"""Offline source assertions, WCAG sRGB calculations and PNG pixel audit. No rendering."""
from pathlib import Path
from html.parser import HTMLParser
import json
import re
import xml.etree.ElementTree as ET
from PIL import Image

BASE = Path(__file__).resolve().parent
CSS = (BASE / 'warm.css').read_text(encoding='utf-8-sig')
SYSTEM = (BASE.parents[2] / 'system/tokens.css').read_text(encoding='utf-8-sig')
WARM = (BASE / 'tokens-warm.css').read_text(encoding='utf-8-sig')

def declarations(text):
    return dict(re.findall(r'(--[\w-]+)\s*:\s*([^;{}]+);', text))

def themes(text):
    blocks = re.findall(r'([^{}]+)\{([^{}]*)\}', text)
    dark, light = {}, {}
    for selector, content in blocks:
        if 'data-theme' in selector:
            light.update(declarations(content))
        elif ':root' in selector and 'motion-reduced' not in content:
            dark.update(declarations(content))
    return dark, {**dark, **light}

def rgb(value):
    assert re.fullmatch(r'#[\da-fA-F]{6}(?:[\da-fA-F]{2})?', value), value
    return tuple(int(value[i:i+2], 16) for i in (1, 3, 5))

def luminance(color):
    channels = [v / 255 for v in color]
    channels = [v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4 for v in channels]
    return sum(a*b for a,b in zip(channels, (.2126,.7152,.0722)))

def contrast(a, b):
    x,y = sorted((luminance(a), luminance(b)))
    return (y+.05)/(x+.05)

class Page(HTMLParser):
    def __init__(self, source):
        super().__init__(convert_charrefs=True)
        self.stack=[]; self.ids=[]; self.chapters=[]; self.buttons=[]; self.images=[]; self.groups=0
        self.current=None; self.feed(source); assert not self.stack, self.stack
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if tag not in ('meta','link','img','br','hr','input'):
            self.stack.append(tag)
        if 'id' in a: self.ids.append(a['id'])
        if a.get('class') == 'group': self.groups+=1
        if tag == 'button':
            self.current={'id':a.get('data-chapter'), 'text':'', 'class':a.get('class',''), 'images':[], 'disabled':'disabled' in a}
        if tag == 'img':
            self.images.append(a)
            if self.current: self.current['images'].append(a)
        if tag in ('img','link'):
            path=a.get('src', a.get('href'))
            if path:
                assert not re.match(r'\w+://',path)
        assert tag != 'script'
    def handle_endtag(self, tag):
        assert self.stack and self.stack.pop() == tag, tag
        if tag == 'button':
            self.current['text']=' '.join(self.current['text'].split())
            self.buttons.append(self.current)
            if self.current['id']: self.chapters.append(self.current)
            self.current=None
    def handle_data(self, text):
        if self.current: self.current['text'] += text

def main():
    report={'kind':'Source calculations only; awaiting human check','pages':{},'contrast':{},'painting':{}}
    required=['tokens-warm.css','warm.css','build_warm.py','check_warm.py','NOTES.md','laptop.html','ipad-landscape.html','ipad-portrait.html']
    for f in required: assert (BASE/f).is_file(), f
    assert not declarations(CSS), 'Component CSS must not declare tokens'
    assert 'var(' not in WARM, 'Warm tokens must contain values only'
    defined=set(declarations(SYSTEM+WARM))
    assert not set(re.findall(r'var\((--[\w-]+)', CSS+WARM))-defined
    assert not re.search(r'#[\da-fA-F]{3,8}\b|\b(?:rgb|hsl)a?\(',CSS)
    assert not re.search(r'\b(?:animation|transition)\s*:',CSS)
    assert '.touch button{min-height:48px;min-width:44px}' in CSS
    assert '.group{border-top:var(--line-thin) solid var(--line-subtle);padding-top:24px;margin-top:24px}' in CSS
    assert not re.search(r'border-radius:\s*(?!var\()[^;}]+',CSS)
    old_report=json.loads((BASE.parent/'source-checks.json').read_text(encoding='utf-8-sig'))
    for filename in ('laptop.html','ipad-landscape.html','ipad-portrait.html'):
        source=(BASE/filename).read_text(encoding='utf-8')
        old=Page((BASE.parent/filename).read_text(encoding='utf-8-sig')); new=Page(source)
        assert '<head><meta charset="utf-8">' in source
        assert len(new.ids)==len(set(new.ids))
        assert len(new.chapters)==old_report[filename]['chapters']==60
        assert [b['id'] for b in new.chapters]==[b['id'] for b in old.chapters]
        assert [b['text'] for b in new.buttons]==[b['text'] for b in old.buttons], filename
        assert new.groups==22 and source.count('class="group-index"')==22
        assert source.count('Theory · Locked for all chapters')==1
        assert source.count('class="lamp-legend"')==1
        assert not re.search(r'#[\da-fA-F]{3,8}\b|\b(?:rgb|hsl)a?\(',source)
        assert source.index('../../../system/tokens.css')<source.index('tokens-warm.css')<source.index('warm.css')
        for image in new.images: assert (BASE/image['src']).is_file()
        totals=[0,0]; states={'new':0,'started':0,'finished':0,'empty':0}
        for b in new.chapters:
            if b['disabled']:
                assert not b['images']; states['empty']+=1; continue
            match=re.search(r'(\d+) / (\d+) answered',b['text']); assert match
            done,count=map(int,match.groups()); totals[0]+=done; totals[1]+=count
            state='finished' if done==count else 'started' if done else 'new'
            assert state in b['class'].split()
            assert b['images'][0]['alt']==state.title()
            states[state]+=1
        assert totals==[1206,2879] and states['finished']==4
        report['pages'][filename]={'chapters':60,'groups':22,'all_button_labels_and_numbers_match_round_2':True,'states':states,'touch_minimum_css_px':[44,48] if 'ipad' in filename else None}
    for path in (BASE/'svg').glob('*.svg'):
        root=ET.parse(path).getroot()
        assert not any(e.tag.split('}')[-1] in ('text','filter','animate','animateTransform') for e in root.iter())
    lamp_roots={state:ET.parse(BASE/f'svg/lamp-{state}.svg').getroot() for state in ('new','started','finished')}
    for state,root in lamp_roots.items():
        assert root.attrib['viewBox']=='0 0 36 36'
        assert len(root.findall('{http://www.w3.org/2000/svg}ellipse'))==1, 'Filling hole required'
        circles=root.findall('{http://www.w3.org/2000/svg}circle')
        assert len(circles)==(4 if state=='finished' else 2), 'Ring handle, wick hole, and finished halo'
        flames=[e for e in root if e.attrib.get('fill')=='#E1BC65']
        assert len(flames)==(0 if state=='new' else 1)
    assert 'header{position:relative;background:var(--clear)' in CSS
    assert 'padding:16px;background:var(--clear)' in CSS
    # Parse the orthogonal path numerically, including the adjacent tile join.
    root=ET.parse(BASE/'svg/meander.svg').getroot()
    path=root.find('{http://www.w3.org/2000/svg}path')
    width,height=map(float,root.attrib['viewBox'].split()[2:])
    commands=re.findall(r'([MHV])([\d .-]+)',path.attrib['d'])
    points=[]; x=y=0
    for command,args in commands:
        values=list(map(float,args.split()))
        if command=='M': x,y=values
        elif command=='H': x=values[0]
        else: y=values[0]
        points.append((x,y))
    assert points[0][0]==0 and points[-1][0]==width
    assert points[0][1]==points[-1][1], 'Tile join y mismatch'
    assert points[0][1]==points[1][1] and points[-2][1]==points[-1][1]
    assert all(x%2==0 and y%2==0 for x,y in points)
    assert all(0<=x<=width and 0<=y<=height for x,y in points)
    segments=list(zip(points,points[1:]))
    for i,(a,b) in enumerate(segments):
        for c,d in segments[i+2:]:
            if a[1]==b[1] and c[0]==d[0]:
                assert not (min(a[0],b[0])<=c[0]<=max(a[0],b[0]) and min(c[1],d[1])<=a[1]<=max(c[1],d[1]))
            if a[0]==b[0] and c[1]==d[1]:
                assert not (min(c[0],d[0])<=a[0]<=max(c[0],d[0]) and min(a[1],b[1])<=c[1]<=max(a[1],b[1]))
    assert path.attrib['stroke-width']=='1'
    assert 'mask:' not in CSS and 'background-image:url(svg/meander.svg)' in CSS
    report['meander']={'tile_width':width,'entry_y':points[0][1],'exit_y':points[-1][1],'grid_px':2,'self_intersections':0}
    sys_themes=themes(SYSTEM); warm_themes=themes(WARM)
    for index, name in enumerate(('dark','light')):
        tokens={**sys_themes[index],**warm_themes[index]}
        fills=['--bg','--fill-surface','--fill-hover','--fill-pressed','--fill-disabled','--fill-finished','--fill-endpoint','--fill-house','--fill-grade','--fill-self']
        rows=[]
        for fill in fills:
            for ink in ('--tx-primary','--tx-muted','--tx-accent'):
                value=contrast(rgb(tokens[ink]),rgb(tokens[fill]))
                threshold=5 if name=='dark' and ink=='--tx-muted' and fill in fills[-4:] else 4.5
                assert value>=threshold,(name,ink,fill,value)
                rows.append([ink,fill,round(value,3),threshold])
        for fill in ('--gold','--fill-gold-hover','--fill-gold-pressed'):
            value=contrast(rgb(tokens['--tx-on-brand']),rgb(tokens[fill])); assert value>=4.5
            rows.append(['--tx-on-brand',fill,round(value,3),4.5])
        for fill in fills:
            for line in ('--line-control','--line-focus'):
                value=contrast(rgb(tokens[line]),rgb(tokens[fill])); assert value>=3,(name,line,fill,value)
                rows.append([line,fill,round(value,3),3])
        for ink,fill in [('--fill-progress','--fill-track'),('--hero-gold','--hero-track')]:
            value=contrast(rgb(tokens[ink]),rgb(tokens[fill])); assert value>=3,(name,ink,fill,value)
            rows.append([ink,fill,round(value,3),3])
        boundary='--gold' if name=='dark' else '--tx-on-brand'
        for fill in ('--bg','--fill-surface'):
            value=contrast(rgb(tokens[boundary]),rgb(tokens[fill])); assert value>=3
            rows.append([boundary,fill,round(value,3),3])
        report['contrast'][name]=rows
    # Conservative PNG bound at the minimum scrim opacity behind text.
    # Desktop text occupies the left 50%; portrait header occupies the top 20%.
    # Portrait title starts below the fade (80% of 690px); desktop title
    # continues on the solid page background after the painting ends.
    assert 'var(--hero-scrim) 50%,var(--clear) 80%' in CSS
    assert 'var(--hero-scrim) 20%,var(--clear) 29%' in CSS
    assert 'var(--bg) 80%' in CSS
    image=Image.open(BASE/'art/harbour-dusk.png').convert('RGB')
    colors=image.getcolors(image.width*image.height); assert colors
    hero_ratios={}
    for theme,tokens in zip(('dark','light'),warm_themes):
        scrim=rgb(tokens['--hero-scrim']); alpha=int(tokens['--hero-scrim'][-2:],16)/255
        composite=lambda pixel:tuple(alpha*a+(1-alpha)*b for a,b in zip(scrim,pixel))
        # Both extrema bound the full image and the continuous bottom fade.
        extrema=[min((c for _,c in colors),key=lambda c:luminance(composite(c))),max((c for _,c in colors),key=lambda c:luminance(composite(c)))]
        backgrounds=[composite(c) for c in extrema]+[rgb(tokens['--bg'])]
        ratios={ink:round(min(contrast(rgb(tokens[ink]),c) for c in backgrounds),3) for ink in ('--hero-ink','--hero-muted','--hero-gold')}
        assert min(ratios.values())>=4.5,(theme,ratios)
        hero_ratios[theme]=ratios
    report['painting']={'image_size':image.size,'scrim_alpha':alpha,'worst_text_contrast_including_fade':hero_ratios,'crops':{}}
    for name,width,height,position,panel_right in [('laptop',1440,440,.5,724),('landscape',1180,420,.5,600),('portrait',820,690,.66,None)]:
        assert f'width:{width}px;height:{height}px' in CSS
        assert 'object-position:66% 50%' in CSS and 'object-position:50% 50%' in CSS
        scale=max(width/image.width,height/image.height)
        dx=(image.width*scale-width)*position; dy=(image.height*scale-height)/2
        box=[1215*scale-dx,215*scale-dy,1495*scale-dx,470*scale-dy]
        assert box[0]>=0 and box[2]<=width and box[1]>=0 and box[3]<=height
        if panel_right: assert panel_right<box[0],(name,box)
        else: assert box[1]>188 and box[3]<548
        report['painting']['crops'][name]={'ship_bbox_css_px':[round(v,2) for v in box],'object_position_percent':position*100,'strip_height_px':height}
    (BASE/'source-checks.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    lines=['# Calculated contrast','', 'Source calculations, not a rendered inspection.','', '| Theme | Foreground | Background | Ratio | Minimum |','|---|---|---|---:|---:|']
    for theme,rows in report['contrast'].items():
        lines += [f'| {theme} | {a} | {b} | {v:.3f}:1 | {minimum}:1 |' for a,b,v,minimum in rows]
    lines+=['','Painted-area whole-image pixel bound, including both fade endpoints:']+[f'- {theme} {k}: {v:.3f}:1' for theme,ratios in hero_ratios.items() for k,v in ratios.items()]
    (BASE/'CONTRAST.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    print('PASS: three pages, exact round-2 button/data parity, defined variables, contrast, crop geometry and declared iPad targets. No rendering.')
    print(json.dumps({'painting':report['painting'],'minimum_text':{t:min(r[2] for r in rows if r[3]>=4.5) for t,rows in report['contrast'].items()}},indent=2))

if __name__=='__main__': main()
