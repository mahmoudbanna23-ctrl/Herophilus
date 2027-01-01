// Light/dark check for the S4b pages. Run: node check-light.js
const fs = require('fs');
const path = require('path');
const dir = __dirname;
const read = f => fs.readFileSync(path.join(dir, f), 'utf8');
const strip = s => s.replace(/\/\*[\s\S]*?\*\//g, '');
const fails = [];
const pairs = [['tx-primary', 'bg'], ['tx-muted', 'fill-surface']];
const ratios = {};

// Flat rule list; at-rule bodies (font-face, media) carry no palette tokens we rely on.
const rules = css => [...strip(css).replace(/@[\w-]+[^{]*\{(?:[^{}]*\{[^{}]*\})*[^{}]*\}/g, '')
  .matchAll(/([^{}]+)\{([^{}]*)\}/g)].map(m => ({ sel: m[1].trim(), body: m[2] }));

function tokens(all, warm, light) {
  const want = [':root'];
  if (light) want.push(':root[data-theme="light"]');
  if (warm) want.push('body.warm');
  if (warm && light) want.push(':root[data-theme="light"] body.warm');
  const out = {};
  // Applied in the order of `want`, which is rising cascade strength.
  for (const w of want) for (const r of all) {
    if (!r.sel.split(',').map(s => s.trim()).includes(w)) continue;
    for (const m of r.body.matchAll(/--([\w-]+)\s*:\s*([^;]+)/g)) out[m[1]] = m[2].trim();
  }
  return out;
}

const lum = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16) / 255)
  .map(c => c <= 0.04045 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4)
  .reduce((s, c, i) => s + c * [0.2126, 0.7152, 0.0722][i], 0);
const ratio = (a, b) => { const [x, y] = [lum(a), lum(b)].sort((p, q) => q - p); return (x + 0.05) / (y + 0.05); };

const pages = fs.readdirSync(dir).filter(f => f.endsWith('-laptop.html'));
for (const f of pages) {
  const h = read(f);
  const firstCss = h.indexOf('<link rel="stylesheet"');
  if ((h.match(/class="button [^"]*theme-switch"/g) || []).length !== 1) fails.push(f + ': switch');
  if (!h.includes('src="theme.js"')) fails.push(f + ': theme.js');
  const head = h.indexOf("localStorage.getItem('wardround.theme')");
  if (head < 0 || head > firstCss) fails.push(f + ': head script');
  if (h.includes('Light theme')) fails.push(f + ': old button');

  const links = [...h.matchAll(/<link rel="stylesheet" href="([^"]+)"/g)].map(m => m[1]);
  const inline = [...h.matchAll(/<style>([\s\S]*?)<\/style>/g)].map(m => m[1]);
  const attrs = [...h.matchAll(/(?:style|fill|stroke|stop-color)="([^"]*)"/g)].map(m => m[1]);
  for (const s of [...inline, ...attrs]) {
    if (/#[0-9a-f]{3,8}\b|rgba?\(|hsla?\(/i.test(s)) fails.push(f + ': loose colour ' + s.slice(0, 60));
  }

  const all = [...links.map(read), ...inline].flatMap(rules);
  const warm = /<body[^>]*class="[^"]*\bwarm\b/.test(h);
  const local = new Set();
  for (const r of all) if (!/^(:root|body\.warm|\.theme)/.test(r.sel))
    for (const m of r.body.matchAll(/--([\w-]+)\s*:/g)) local.add(m[1]);
  for (const s of attrs) for (const m of s.matchAll(/--([\w-]+)\s*:/g)) local.add(m[1]);

  // Only the sheets the screens own: the two token files are shared and not audited here.
  const used = [...links.filter(l => !l.includes('/')).map(read), ...inline, ...attrs].map(strip).join('\n');
  for (const light of [false, true]) {
    const t = tokens(all, warm, light);
    const name = (warm ? 'warm ' : 'marble ') + (light ? 'light' : 'dark');
    for (const m of used.matchAll(/var\(\s*--([\w-]+)\s*(,)?/g)) {
      if (!t[m[1]] && !local.has(m[1]) && !m[2]) fails.push(`${f}: --${m[1]} undefined in ${name}`);
    }
    ratios[name] = pairs.map(([a, b]) => {
      const r = ratio(t[a], t[b]);
      if (r < 4.5) fails.push(`${name}: ${a}/${b} ${r.toFixed(2)}`);
      return r.toFixed(2);
    });
  }
}

for (const f of fs.readdirSync(dir).filter(f => f.endsWith('.css'))) {
  for (const r of rules(read(f))) {
    const rest = r.body.replace(/--[\w-]+\s*:\s*[^;]+;?/g, '');
    if (/#[0-9a-f]{3,8}\b|rgba?\(|hsla?\(/i.test(rest)) fails.push(`${f}: loose colour in ${r.sel}`);
  }
}

console.log('pages', pages.length);
console.log('contrast (tx-primary/bg, tx-muted/fill-surface)', ratios);
console.log(fails.length ? [...new Set(fails)].join('\n') : 'PASS');
process.exitCode = fails.length ? 1 : 0;
