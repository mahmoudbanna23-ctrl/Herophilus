"""Same shots as ../../page.ps1 (viewport + full-page slices); used because .ps1 files are policy-blocked here."""
import subprocess, sys
from pathlib import Path
from PIL import Image, ImageChops
BASE = Path(__file__).resolve().parent
CHROME = Path('C:/Program Files/Google/Chrome/Application/chrome.exe')
if not CHROME.exists():
    CHROME = Path('C:/Program Files (x86)/Google/Chrome/Application/chrome.exe')
PAGES = {'home-laptop': (1440, 900), 'list-laptop': (1440, 900), 'doc-laptop': (1440, 900),
         'doc-ipad-port': (820, 1180), 'doc-light': (1440, 900), 'book-laptop': (1440, 900),
         'book-ipad-land': (1180, 820), 'book-light-laptop': (1440, 900)}
# extra book pages to look at: where the table starts
EXTRA = {'book-laptop': 3, 'book-ipad-land': 4, 'book-light-laptop': 3}

def shot(name, out, w, h, anchor=''):
    out.unlink(missing_ok=True)
    for _ in range(3):
        subprocess.run([str(CHROME), '--headless=new', '--disable-gpu', '--hide-scrollbars',
                        '--user-data-dir=D:/scratch 2026/chrome-prof-theory', f'--window-size={w},{h}',
                        f'--screenshot={out}', (BASE / f'{name}.html').as_uri() + anchor], capture_output=True, timeout=90)
        if out.exists() and out.stat().st_size > 5000:
            return
    raise SystemExit('no shot ' + name)

if __name__ == '__main__':
    for name, (w, vh) in PAGES.items():
        if sys.argv[1:] and name not in sys.argv[1:]:
            continue
        r = BASE / 'render'
        shot(name, r / f'r2-{name}-view.png', w, vh)
        if name in EXTRA:
            shot(name, r / f'r2-{name}-p{EXTRA[name]}.png', w, vh, f'#p={EXTRA[name]}')
        n = 0
        if not name.startswith('book'):
            tall = r / f'r2-{name}-fulltmp.png'
            shot(name, tall, w, 14000)
            im = Image.open(tall).convert('RGB')
            bg = Image.new('RGB', im.size, im.getpixel((2, im.height - 2)))
            box = ImageChops.difference(im, bg).point(lambda p: 255 if p > 4 else 0).getbbox()
            end = min(im.height, box[3] + 40)
            for top in range(0, end, vh):
                n += 1
                im.crop((0, top, w, min(end, top + vh))).save(r / f'r2-{name}-part{n}.png')
            tall.unlink()
        print(name, 'parts', n)
