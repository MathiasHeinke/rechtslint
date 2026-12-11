// Kurzfilm der Startseite für einen Beitrag: Anflug aus dem All auf Deutschland, erst die 16 Länder, dann der Bund,
// Ende auf einer Säule mit ihrem Fund.
//
//   python3 site/dienen.py 4399 &
//   PLAYWRIGHT=<pfad>/playwright/index.mjs node site/werkzeug/film.mjs http://127.0.0.1:4399 lngg <zielordner>
//
// Schreibt <zielordner>/bilder/b0001.jpg … (1920 × 1080) und, wenn ffmpeg da ist, <zielordner>/startseite-<gesetz>.mp4 (ohne Ton).
// Die Aufnahme ist bildgenau: Die Uhr der Seite läuft hier in festen Schritten, jedes Bild wird einzeln gerendert.
// Der Anflug läuft im Film anderthalbfach schnell. Die große Schriftzeile am Ende gehört zum Film, nicht zur Seite;
// ihr Text kommt aus der Infotafel der Säule.
import { mkdirSync } from 'node:fs';
import { join } from 'node:path';
import { spawnSync } from 'node:child_process';

const { chromium } = await import(process.env.PLAYWRIGHT || 'playwright');
const basis = (process.argv[2] || 'http://127.0.0.1:4399').replace(/\/$/, ''), gesetz = process.argv[3] || 'lngg', ziel = process.argv[4] || '.';
const bilder = join(ziel, 'bilder');
mkdirSync(bilder, { recursive: true });

const BPS = 30, TAKT = 1000 / 60;           // 30 Bilder je Sekunde, die Seite rechnet in Sechzigsteln
// Sekunden im Film: Flug zu Ende, Säule gewählt, Schriftzeile, Schluss. Nach dem Flug zeigt die Seite 2,6 s die Länder
// und schaltet dann selbst auf den Bund um; die Säulen stehen rund 2,5 s später. Erst danach wird die Säule gewählt.
const FLUG = 6.3, WAHL = 11.5, SCHRIFT = 13.2, ENDE = 17.0;

const browser = await chromium.launch({ channel: 'chromium', args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'] }).catch(() => chromium.launch());
const page = await (await browser.newContext({ viewport: { width: 1440, height: 810 }, deviceScaleFactor: 4 / 3 })).newPage();
await page.addInitScript(() => {
  let jetzt = 0, schlange = [], nr = 0;
  performance.now = () => jetzt;
  window.requestAnimationFrame = f => { schlange.push([++nr, f]); return nr; };
  window.cancelAnimationFrame = i => { schlange = schlange.filter(x => x[0] !== i); };
  window.__schritt = dt => {
    jetzt += dt;
    const dran = schlange; schlange = [];
    for (const [, f] of dran) f(jetzt);
    for (const a of document.getAnimations()) {  // Übergänge aus dem Stylesheet laufen mit derselben Uhr
      if (a.playState !== 'paused') a.pause();
      a.currentTime = Math.min((a.currentTime || 0) + dt, a.effect.getComputedTiming().endTime);
    }
  };
});
await page.goto(basis + '/', { waitUntil: 'load' });
await page.waitForSelector('#buehne.laeuft', { timeout: 60000 });
await page.addStyleTag({ content: `
.skip { display: none !important; }
.buehne-text, .pult, .buehne-quelle { transition: opacity .6s ease !important; }
.film .buehne-text, .film .pult, .film .buehne-quelle { opacity: 0 !important; }
.filmzeile { position: absolute; z-index: 4; left: clamp(20px, 6vw, 96px); bottom: 56px; max-width: 800px; opacity: 0; transform: translateY(14px); transition: opacity .7s ease, transform .7s ease; }
.film .filmzeile { opacity: 1; transform: none; }
.filmzeile small { display: inline-block; padding: 6px 12px 5px; font: 600 17px/1 var(--halb); letter-spacing: .12em; text-transform: uppercase; background: var(--rot); color: #fff; }
.filmzeile b { display: block; margin: 16px 0 10px; font: 700 112px/.92 var(--eng); color: #fff; text-shadow: 0 2px 30px #000; white-space: nowrap; }
.filmzeile span { display: block; font: 500 29px/1.25 var(--halb); color: var(--ink); text-shadow: 0 1px 12px #000; }
.filmzeile em { display: block; margin-top: 18px; font: 600 26px/1 var(--halb); font-style: normal; color: var(--gold); }` });

let n = 0;
const bild = async () => { await page.screenshot({ path: join(bilder, `b${String(++n).padStart(4, '0')}.jpg`), type: 'jpeg', quality: 93 }); };
const schritte = k => page.evaluate(([k, dt]) => { for (let i = 0; i < k; i++) window.__schritt(dt); }, [k, TAKT]);

let gewaehlt = false, zeile = false;
for (let b = 0; b < ENDE * BPS; b++) {
  const s = b / BPS;
  await schritte(s < FLUG ? 3 : 2);
  if (!gewaehlt && s >= WAHL) {
    gewaehlt = true;
    await page.evaluate(g => { location.hash = '#' + g; }, gesetz);
    await page.waitForSelector('#info .fundk', { timeout: 5000 });
  }
  if (!zeile && s >= SCHRIFT) {
    zeile = true;
    await page.evaluate(() => {
      const B = document.getElementById('buehne'), f = B.querySelector('#info .fundk'), ort = f.querySelector('span').textContent.split(' · ')[0];
      B.insertAdjacentHTML('beforeend', `<p class="filmzeile"><small>Bestätigter Fund · ${ort}</small><b>${f.querySelector('b').textContent}</b><span>Den 31. Juni gibt es nicht. Der Satz steht so im geltenden Gesetz.</span><em>offenesrecht.de</em></p>`);
      B.getBoundingClientRect();
      B.classList.add('film');
    });
  }
  await bild();
}
await browser.close();
console.log(n, 'Bilder in', bilder);
const aus = join(ziel, `startseite-${gesetz}.mp4`);
const r = spawnSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', String(BPS), '-i', join(bilder, 'b%04d.jpg'), '-c:v', 'libx264', '-preset', 'slow', '-crf', '19',
  '-pix_fmt', 'yuv420p', '-vf', 'scale=1920:1080:flags=lanczos', '-movflags', '+faststart', '-an', aus], { stdio: 'inherit' });
console.log(r.status === 0 ? aus : 'ffmpeg fehlt oder schlug fehl; die Bilder liegen bereit');
