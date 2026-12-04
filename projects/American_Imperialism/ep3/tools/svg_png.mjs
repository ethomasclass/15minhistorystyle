// node svg_png.mjs in.svg out.png   (Ep 3, owner B1, Dec 2, 2026: NEW, nothing else changed)
// One SVG (with width/height attributes) -> a transparent PNG, through the same Playwright Chromium the vector kit's
// anim_render.mjs uses (Hawaii_Samples/node_modules) and the series fonts (Inter 800 for the badges' type).
// Used by desk_b1.py to set Ep 1's vector badges (vec_test.badge) onto the raster desk as cards.
import {createRequire} from 'module';
import fs from 'fs';
import path from 'path';
import {pathToFileURL, fileURLToPath} from 'url';

const here = path.dirname(fileURLToPath(import.meta.url));
const hs = path.resolve(here, '..', '..', '..', 'Hawaii_Samples');
const {chromium} = createRequire(path.join(hs, 'package.json'))('playwright');
const [src, out] = process.argv.slice(2);
const svg = fs.readFileSync(src, 'utf8');
const w = +svg.match(/width="(\d+)"/)[1], h = +svg.match(/height="(\d+)"/)[1];
const f = (n) => pathToFileURL(path.join(hs, 'fonts', n)).href;
const b = await chromium.launch();
const p = await b.newPage({viewport: {width: w, height: h}});
await p.setContent(`<style>@font-face{font-family:'Inter8';src:url('${f('Inter-800-full.ttf')}')}` +
  `html,body{margin:0;background:transparent}svg{display:block}</style>${svg}`);
await p.evaluate(() => document.fonts.ready);
await p.screenshot({path: out, omitBackground: true});
await b.close();
