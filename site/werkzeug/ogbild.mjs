// Vorschaubilder für geteilte Links (og:image), 1200 × 630, aus der echten Szene der Startseite.
//
//   python3 site/dienen.py            (oder ein anderer Server auf site/out)
//   PLAYWRIGHT=<pfad>/playwright/index.mjs node site/werkzeug/ogbild.mjs http://127.0.0.1:4399
//
// Schreibt site/statisch/og-start.jpg, og-seite.jpg, og-gesetz.jpg, og-befund.jpg, og-beitrag.jpg und je Beitrag og-P….jpg.
// Die Szene wird einmal aufgenommen (Säulen gewachsen, Bedienung ausgeblendet), der Text kommt in den Schriften der Startseite dazu.
// Nach einem neuen Datenstand neu laufen lassen, wenn sich die große Zahl oder ein Beitragstitel geändert hat.
import { readFileSync, readdirSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const { chromium } = await import(process.env.PLAYWRIGHT || 'playwright');
const basis = (process.argv[2] || 'http://127.0.0.1:4399').replace(/\/$/, '');
const hier = dirname(fileURLToPath(import.meta.url)), ziel = join(hier, '..', 'statisch');
const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

const browser = await chromium.launch({ channel: 'chromium', args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'] }).catch(() => chromium.launch());
const page = await (await browser.newContext({ viewport: { width: 1500, height: 1000 }, deviceScaleFactor: 1 })).newPage();
await page.goto(basis + '/', { waitUntil: 'load' });
await page.waitForSelector('#buehne.da', { timeout: 60000 });
await page.waitForTimeout(4000);  // Säulen wachsen aus
const zahl = await page.evaluate(() => document.querySelector('.buehne h1 em').textContent.trim());
await page.addStyleTag({ content: '.kopf, .buehne-text, .pult, .info, .tipp, .skip, .buehne-quelle, .schilder { display: none !important } .buehne::before { content: none !important } .buehne { min-height: 1000px !important }' });
await page.waitForTimeout(400);
const szene = (await page.locator('#welt').screenshot({ type: 'png' })).toString('base64');

const ART = { aenderung: 'Änderung', streichung: 'Streichung', kommentar: 'Kommentar' };
const karten = [
  ['start', `<p class="zahl">${esc(zahl)}</p><p class="gross">Gesetze und Verordnungen.</p><p class="klein">Deutschland, gebaut aus seinem Recht.<br>Jede Säule ist ein Regelwerk des Bundes.</p>`],
  ['seite', `<p class="gross eins">Das geltende Recht, gelesen wie Quellcode.</p><p class="klein">Jede Stelle mit Adresse. Jeder Verweis geprüft.<br>Jeder Fund mit Beleg.</p>`],
  ['gesetz', `<p class="schild">Bundesrecht</p><p class="gross eins">Jede Stelle hat eine Adresse.</p><p class="mono">bund/bgb/823/abs1</p>`],
  ['befund', `<p class="schild rot">Befund</p><p class="gross eins">Jeder Fund mit Beleg.</p><p class="klein">Kandidat. Gelesen. Bestätigt.<br>Als Fehler gilt nur, was zwei Lesungen übersteht.</p>`],
  ['beitrag', `<p class="schild">Beiträge</p><p class="gross eins">Vorschläge zum geltenden Recht.</p><p class="klein">Mit Wortvergleich und fertigem Änderungsbefehl.</p>`],
];
const bd = join(hier, '..', 'beitraege');
for (const f of readdirSync(bd).filter(f => f.endsWith('.json')).sort()) {
  const p = JSON.parse(readFileSync(join(bd, f), 'utf8'));
  karten.push([p.id, `<p class="schild">${esc(ART[p.art] || 'Beitrag')} · ${esc(p.id)}</p><p class="gross titel">${esc(p.titel)}</p><p class="mono">${esc(p.stelle)}</p>`]);
}

const s = n => `${basis}/start/schrift/${n}.woff2`;
await page.setViewportSize({ width: 1200, height: 630 });
for (const [name, text] of karten) {
  await page.setContent(`<!doctype html><meta charset="utf-8"><style>
@font-face { font-family: "BC"; font-weight: 600; src: url(${s('barlow-condensed-latin-600-normal')}); }
@font-face { font-family: "BC"; font-weight: 700; src: url(${s('barlow-condensed-latin-700-normal')}); }
@font-face { font-family: "BS"; font-weight: 500; src: url(${s('barlow-semi-condensed-latin-500-normal')}); }
@font-face { font-family: "BS"; font-weight: 600; src: url(${s('barlow-semi-condensed-latin-600-normal')}); }
* { margin: 0; box-sizing: border-box; }
body { width: 1200px; height: 630px; overflow: hidden; position: relative; background: #040405; color: #fff; font-family: "BS"; }
.bild { position: absolute; right: -200px; top: -205px; width: 1500px; height: 1000px; }
.dunkel { position: absolute; inset: 0; background: linear-gradient(90deg, #040405 0, rgba(4,4,5,.96) 34%, rgba(4,4,5,.55) 50%, rgba(4,4,5,0) 66%), linear-gradient(0deg, rgba(4,4,5,.9) 0, rgba(4,4,5,0) 22%); }
.farben { position: absolute; left: 0; top: 0; bottom: 0; width: 14px; display: flex; flex-direction: column; }
.farben i { flex: 1; } .farben i:nth-child(1) { background: #1b1b1f; } .farben i:nth-child(2) { background: #dd0000; } .farben i:nth-child(3) { background: #ffcc00; }
.text { position: absolute; left: 70px; top: 58px; width: 640px; }
.zahl { font: 700 236px/.8 "BC"; color: #ffcc00; letter-spacing: -.01em; margin: 6px 0 26px -6px; }
.gross { font: 600 64px/1 "BC"; }
.gross.eins { font-size: 92px; line-height: .98; margin-top: 18px; }
.gross.titel { font-size: 70px; line-height: 1.02; margin-top: 22px; }
.klein { margin-top: 20px; font: 500 34px/1.22 "BS"; color: #c9c6bd; }
.mono { margin-top: 26px; font: 600 34px/1 ui-monospace, Menlo, monospace; color: #ffcc00; }
.schild { display: inline-block; padding: 9px 16px 8px; font: 600 28px/1 "BS"; letter-spacing: .1em; text-transform: uppercase; color: #0a0a0a; background: #ffcc00; }
.schild.rot { background: #dd0000; color: #fff; }
.marke { position: absolute; left: 70px; bottom: 44px; font: 600 40px/1 "BS"; display: flex; align-items: baseline; gap: 14px; }
.marke b { color: #ffcc00; font-weight: 600; } .marke span { color: #8e8b83; font-weight: 500; font-size: 30px; margin-left: 10px; }
</style><img class="bild" src="data:image/png;base64,${szene}"><div class="dunkel"></div><div class="farben"><i></i><i></i><i></i></div>
<div class="text">${text}</div><p class="marke"><b>§</b>offenes Recht<span>offenesrecht.de</span></p>`, { waitUntil: 'load' });
  await page.evaluate(() => document.fonts.ready);
  // lange Beitragstitel verkleinern, bis sie über der Marke Platz haben
  await page.evaluate(() => { const t = document.querySelector('.titel'), x = document.querySelector('.text'); let g = 70; while (t && x.getBoundingClientRect().bottom > 520 && g > 40) t.style.fontSize = (g -= 3) + 'px'; });
  const jpg = await page.screenshot({ type: 'jpeg', quality: 86 });
  writeFileSync(join(ziel, `og-${name}.jpg`), jpg);
  console.log(`og-${name}.jpg`, Math.round(jpg.length / 1024) + ' KB');
}
await browser.close();
