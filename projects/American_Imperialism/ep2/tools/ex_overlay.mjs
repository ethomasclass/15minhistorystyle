// node ep2/tools/ex_overlay.mjs <build_dir>
// The kit's frame renderer (Hawaii_Samples/tools/anim_render.mjs) for a TRANSPARENT overlay: opens <dir>/base.html, applies
// each line of frames.ndjson and screenshots with no background into <dir>/ov/NNNN.png, for laying 2D type over 3D frames.
import {createRequire} from 'module';
import fs from 'fs';
import path from 'path';
import readline from 'readline';
import {pathToFileURL, fileURLToPath} from 'url';

const here = path.dirname(fileURLToPath(import.meta.url));
const kitReq = createRequire(path.join(here, '..', '..', '..', 'Hawaii_Samples', 'tools', 'anim_render.mjs'));
const {chromium} = kitReq('playwright');
const dir = path.resolve(process.argv[2]);
const b = await chromium.launch();
const page = await b.newPage({viewport: {width: 1920, height: 1080}});
await page.goto(pathToFileURL(path.join(dir, 'base.html')).href);
const bad = await page.evaluate(async () => {
  await Promise.all([...document.fonts].map((f) => f.load().catch(() => 0)));
  return [...document.fonts].filter((f) => f.status !== 'loaded').map((f) => f.family);
});
if (bad.length) console.log('FONTS NOT LOADED', bad.join(','));
fs.mkdirSync(path.join(dir, 'ov'), {recursive: true});
const rl = readline.createInterface({input: fs.createReadStream(path.join(dir, 'frames.ndjson'))});
let i = 0;
for await (const line of rl) {
  await page.evaluate((fr) => {
    for (const id in (fr.t || {})) document.getElementById(id).setAttribute('transform', fr.t[id]);
    for (const id in (fr.h || {})) document.getElementById(id).innerHTML = fr.h[id];
    for (const id in (fr.o || {})) document.getElementById(id).setAttribute('opacity', fr.o[id]);
  }, JSON.parse(line));
  await page.screenshot({path: path.join(dir, 'ov', String(i).padStart(4, '0') + '.png'), omitBackground: true});
  i++;
}
await b.close();
console.log('overlay frames', i);
