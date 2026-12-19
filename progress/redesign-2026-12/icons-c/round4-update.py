from pathlib import Path
import hashlib, runpy

p=Path('build-assets.py')
if 'id="bloom"' in p.read_text(encoding='utf-8'):
    raise SystemExit('Round 4 is already applied; use build-assets.py to regenerate.')
s=p.read_text(encoding='utf-8')
before={str(f):hashlib.sha256(f.read_bytes()).hexdigest() for f in [*Path('svg').glob('*.svg'),Path('preview.html')]}
old=s[s.index("'ent':"):s.index("\n'ophtho':")]
s=s.replace(old,''' 'ent':'<path fill="#273039" stroke="none" fill-rule="evenodd" d="M34 29C31 27 30 24 31 22C32 18 36 17 41 17C48 17 52 21 51 27C50 32 46 34 44 38C42 42 36 41 35 37L35 33Q39 34 39 31Q38 28 34 29Z M35 24C34 21 38 19 42 20C47 20 49 23 48 27C47 30 44 32 42 35L40 37L39 35C41 32 44 30 45 27C46 24 44 22 41 22L39 25L38 24L39 21Q36 21 35 24Z M39 26C42 24 44 26 43 29Q42 31 40 32Q41 28 37 27Z"/>','''.lstrip())
s=s.replace('stop-opacity=".32"','stop-opacity=".82"').replace('offset=".5" stop-color="#CDA853" stop-opacity=".12"','offset=".45" stop-color="#CDA853" stop-opacity=".38"')
anchor='    b=defs+'
pos=s.index(anchor)
s=s[:pos]+'''    if level:
        defs=defs.replace('</defs>', '<filter id="bloom" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="3"/></filter><radialGradient id="opening"><stop stop-color="#FFF0C9"/><stop offset=".4" stop-color="#E9B866"/><stop offset="1" stop-color="#CDA853" stop-opacity=".2"/></radialGradient></defs>')
'''+s[pos:]
anchor='    if level:\n        cut='
s=s.replace(anchor,'''    if level:
        strength={1:.32,2:.5,3:.72,4:1}[level]
        # Halo sits behind the architecture; extent stays within the original canvas.
        halo=f'<ellipse cx="60" cy="39" rx="{40+level*4.75}" ry="38" fill="url(#halo)" opacity="{strength}"/>'
        b=b.replace('<!-- Square limestone',halo+'<!-- Square limestone')
        cut=''')
start=s.index('    if level: b+=')
end=s.index("\n    b+='''<path d=",start)
s=s[:start]+'''    if level: b+=f'<g opacity="{ {1:.45,2:.62,3:.8,4:1}[level] }"><ellipse cx="61" cy="37" rx="17" ry="17" fill="url(#halo)"/><path d="M56 46C49 39 60 35 59 26C67 32 62 35 67 39C70 44 64 48 56 46Z" fill="url(#flame)"/><path d="M59 45Q56 41 62 36Q61 41 64 44Z" fill="#FFF3D5"/></g>'
'''+s[end:]
anchor='    return b'
s=s.replace(anchor,'''    if level:
        b+=f'<g opacity="{strength}">'
        # A soft spill follows only the already-lit courses and fire-facing edges.
        for left,right,top,bottom in [(21,87,176,316),(39,77,99,163),(49,68,56,87)]:
            start=max(cut,top)
            if start<bottom:
                b+=f'<path d="M{right-4} {start+3}L{right} {bottom-2}" stroke="#E9B866" stroke-width="7" opacity=".45" filter="url(#bloom)"/><path d="M{left+8} {start+6}L{right-7} {start+6}" stroke="#E9B866" stroke-width="9" opacity=".25" filter="url(#bloom)"/>'
        openings=[(283,'M54 315V295Q54 286 60 283Q66 286 66 295V315Z'),(207,'M56 223V211Q59 207 62 211V223Z'),(129,'M56 143V132Q59 129 62 132V143Z'),(63,'M57 78V66Q60 63 63 66V78Z')]
        for top,path in openings:
            if top>=cut:
                b+=f'<path d="{path}" fill="#E9B866" filter="url(#bloom)" opacity=".8"/><path d="{path}" fill="url(#opening)" opacity=".9"/>'
        b+='<ellipse cx="60" cy="328" rx="56" ry="10" fill="url(#halo)"/><ellipse cx="60" cy="323" rx="34" ry="5" fill="url(#halo)"/></g>'
    return b''')
p.write_text(s,encoding='utf-8')
runpy.run_path(str(p))
changed=[f for f,h in before.items() if hashlib.sha256(Path(f).read_bytes()).hexdigest()!=h]
print('Changed exports:',changed)
assert set(changed)=={'svg\\ship-ent.svg','svg\\pharos.svg',*(f'svg\\pharos-lit-{i}.svg' for i in range(1,5))}
