// Browsertest der Bewegungen auf der schlanken Seite (Auftrag der TL vom 28.12.2026), Chromium über Playwright.
// Fortschritt im Knopf „Abspielen“, gleitende Marke im Band der Vergleiche, Strich im Sprachknopf; dazu reduzierte Bewegung,
// Tastatur, Touch, feste Anordnung, axe-core in den Zwischenzuständen. Die Proben (Halten, Menü) prüft minimal/probe/probe_test.js.
// Aufruf: node simulation/tests/bewegung_test.js   (vorher einmal: cd simulation/tests && npm ci)
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

const DATEI = 'file://' + path.join(__dirname, '../minimal/Kaffee_Simulation_schlank.html');
const AXE = fs.readFileSync(require.resolve('axe-core/axe.min.js'), 'utf8');
const erg = [];
const pruefe = (name, ok, info) => erg.push([name, !!ok, info === undefined ? '' : String(info)]);
const text = (p, s) => p.textContent(s);
const wert = (p, id) => p.$eval('#rf-' + id, e => e.value);
const feld = async (p, id, v) => { await p.fill('#rf-' + id, v); await p.press('#rf-' + id, 'Enter'); };
const kasten = (p, s) => p.$eval(s, e => { const r = e.getBoundingClientRect(); return { l: r.left, r: r.right, o: r.top, u: r.bottom, b: r.width, h: r.height }; });
const ruhe = p => p.evaluate(() => Promise.all(document.getAnimations().map(a => a.finished.catch(() => 0))).then(() => 0));
const axe = async p => {
  if (!await p.evaluate(() => !!window.axe)) await p.addScriptTag({ content: AXE });
  return p.evaluate(async () => (await axe.run(document, { runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'] } })).violations.map(x => x.id + ' (' + x.nodes.map(n => n.target).join(' ') + ')'));
};

(async () => {
  const b = await chromium.launch();
  const seite = async (o, f) => {
    const ctx = await b.newContext({ bypassCSP: true, ...o }), p = await ctx.newPage(), fehler = [];
    p.on('pageerror', e => fehler.push(e.message));
    p.on('console', m => { if (m.type() === 'error') fehler.push(m.text()); });
    await p.goto(DATEI); await p.evaluate(() => document.fonts.ready);
    await f(p, ctx);
    pruefe((o.name || '') + 'keine Skriptfehler', fehler.length === 0, fehler.join('; '));
    await ctx.close();
  };
  const LAPTOP = { viewport: { width: 1366, height: 768 } }, HANDY = { viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true };

  const abspielen = (o, n) => seite({ ...o, name: n }, async p => {
    await p.evaluate(() => { window.__sprung = 0; new PerformanceObserver(l => l.getEntries().forEach(e => { window.__sprung += e.value; })).observe({ type: 'layout-shift', buffered: false }); });
    // Start: nie eine negative Zeit, der Hinweis zu negativer Wärme blitzt nicht auf (Fehler bis 28.12.2026: 55 von 148 Starts)
    await p.evaluate(() => { window.__start = []; const z = document.getElementById('kern-zeit'), h = document.getElementById('saeulen-hinweis');
      new MutationObserver(() => window.__start.push(z.textContent + (h.hidden ? '' : ' HINWEIS'))).observe(document.getElementById('buehne'), { subtree: true, childList: true, characterData: true, attributes: true }); });
    for (let i = 0; i < 12; i++) { await p.click('#abspielen'); await p.waitForTimeout(25); await p.click('#abspielen'); await p.$eval('#rr-thM', e => e.dispatchEvent(new Event('input'))); }
    const start = await p.evaluate(() => window.__start.filter(x => /−|HINWEIS/.test(x)));
    pruefe(n + 'Abspielen: zwölf Starts ohne negative Zeit und ohne aufblitzenden Hinweis', start.length === 0, start.slice(0, 3).join(' | '));
    // zwei Klicks vor dem nächsten Bild: Knopf, Kasten und Diagramm zeigen dieselbe Zeit
    const doppelt = await p.evaluate(() => { const k = document.getElementById('abspielen'); k.click(); k.click(); return [document.getElementById('kern-zeit').textContent, k.style.getPropertyValue('--p'), document.querySelectorAll('#dia .zukunft').length]; });
    pruefe(n + 'Zwei Klicks im selben Augenblick: Knopf und Bild zeigen beide 0 min', String(doppelt) === 'nach 0 min,0.0%,1', String(doppelt)); await p.click('#knopf-blatt');
    // negative Wärme: Der Hinweis bleibt beim Abspielen stehen, nichts springt
    for (const [id, v] of [['VK_ml', '50'], ['VM_ml', '200'], ['thU', '25']]) await feld(p, id, v);
    const lage0 = (await kasten(p, '#abspielen')).o; let spruenge = 0; await p.click('#abspielen');
    for (let i = 0; i < 8; i++) { spruenge = Math.max(spruenge, Math.abs((await kasten(p, '#abspielen')).o - lage0)); await p.waitForTimeout(25); }
    pruefe(n + 'Negative Wärme: Hinweis bleibt beim Start stehen, Knopf springt nicht', spruenge < 0.5 && !(await p.$eval('#saeulen-hinweis', x => x.hidden)), spruenge); await p.click('#knopf-blatt');
    await p.evaluate(() => scrollTo(0, 0)); await p.waitForTimeout(50); await p.evaluate(() => { window.__sprung = 0; });
    const breite = (await kasten(p, '#abspielen')).b, x1 = (await kasten(p, '#w1')).l, xs = (await kasten(p, '#saeulen')).o;
    await p.click('#abspielen');
    await p.waitForTimeout(1500);
    const lage = await p.evaluate(() => { const k = document.getElementById('abspielen'), t = document.getElementById('kern-zeit').textContent.match(/[\d,]+/)[0].replace(',', '.');
      return { klasse: k.classList.contains('fortschritt'), p: parseFloat(k.style.getPropertyValue('--p')), soll: 100 * t / 45, text: k.textContent, aria: k.getAttribute('aria-label') }; });
    pruefe(n + 'Abspielen: Knopf zeigt den Fortschritt (Füllung = Zeit / t), heißt „Anhalten“', lage.klasse && lage.soll > 5 && Math.abs(lage.p - lage.soll) < 0.3 && lage.text === 'Anhalten' && lage.aria === 'Anhalten', JSON.stringify(lage));
    pruefe(n + 'Abspielen: Knopf, Kasten und Säulen springen nicht', Math.abs((await kasten(p, '#abspielen')).b - breite) < 0.1 && Math.abs((await kasten(p, '#w1')).l - x1) < 0.1 && Math.abs((await kasten(p, '#saeulen')).o - xs) < 0.1 && (await p.evaluate(() => window.__sprung)) < 0.002, await p.evaluate(() => window.__sprung));      // unter 0,002: nur das Wort „min“ hinter der wachsenden Zahl
    pruefe(n + 'Abspielen: Namen der Kurven liegen über dem Schleier', await p.evaluate(() => { const k = [...document.getElementById('dia').children], z = k.findIndex(x => x.classList.contains('zukunft')); return z > 0 && k.slice(z).filter(x => /^(Tasse|Cup) \d/.test(x.textContent)).length === 2; }));
    pruefe(n + 'axe-core beim Abspielen ohne Verstoß', (await axe(p)).length === 0, (await axe(p)).join(', '));
    // Was man sieht, muss sich bewegen: Füllung (rechter Rand im clip-path), Zeitlinie und Säulen, nicht nur die Zahl dahinter
    const bild = () => p.evaluate(() => { const k = document.getElementById('abspielen'), s = getComputedStyle(k, '::after'); return { frei: parseFloat(s.clipPath.split(' ')[1]), p: parseFloat(k.style.getPropertyValue('--p')), schrift: s.content, sichtbar: s.display !== 'none',
      linie: Number(document.querySelector('#dia .jetzt').getAttribute('x1')), schleier: Number(document.querySelector('#dia .zukunft').getAttribute('x')), punkt: Number(document.querySelector('#dia .punkt.k1').getAttribute('cx')), saeule: Number(document.querySelector('#saeulen .saeule1').getAttribute('height')) }; });
    const b1 = await bild(); await p.waitForTimeout(500); const b2 = await bild();
    pruefe(n + 'Abspielen: Füllung, Schleier, Zeitlinie, Punkte und Säulen wandern sichtbar mit', [b1, b2].every(x => Math.abs(x.frei + x.p - 100) < 0.2 && x.schrift === '"Anhalten"' && x.sichtbar && x.linie === x.punkt && Math.abs(x.schleier - x.linie - 1) < 0.1) && b2.frei < b1.frei - 3 && b2.linie > b1.linie + 5 && b2.saeule > b1.saeule + 2, JSON.stringify([b1, b2]));
    await p.click('#abspielen');
    const t1 = await text(p, '#kern-zeit'), p1 = await p.$eval('#abspielen', k => parseFloat(k.style.getPropertyValue('--p')));
    await p.waitForTimeout(250);
    pruefe(n + 'Anhalten: Ansage nennt die angehaltene Zeit', (await text(p, '#ansage')).startsWith('Nach ' + t1.match(/[\d,]+/)[0] + ' min'), await text(p, '#ansage') + ' / ' + t1);
    pruefe(n + 'Anhalten: Zeit und Füllung bleiben stehen, Knopf heißt „Abspielen“', (await text(p, '#kern-zeit')) === t1 && (await text(p, '#abspielen')) === 'Abspielen' && await p.$eval('#abspielen', k => k.classList.contains('fortschritt')) && p1 > 5 && p1 < 95, t1 + ' ' + p1);
    await p.click('#abspielen');
    await p.waitForTimeout(120);
    const z = s => Number(s.match(/[\d,]+/)[0].replace(',', '.'));
    pruefe(n + 'Weiter: läuft von der angehaltenen Zeit weiter', z(await text(p, '#kern-zeit')) >= z(t1), t1 + ' -> ' + await text(p, '#kern-zeit'));
    await p.waitForFunction(() => !document.getElementById('abspielen').classList.contains('fortschritt'), null, { timeout: 9000 });
    pruefe(n + 'Ende: Kasten bei 45 min, Knopf im Ruhezustand, nichts verdeckt', (await text(p, '#kern')).includes('43,01') && (await text(p, '#abspielen')) === 'Abspielen' && (await p.$$('#dia .zukunft, #dia .jetzt, #dia .punkt')).length === 0);
    await p.waitForTimeout(120);
    pruefe(n + 'Ende: Ansage mit den Endwerten', (await text(p, '#ansage')).includes('43,01'), await text(p, '#ansage'));
    await p.click('#abspielen'); await p.waitForTimeout(400); await p.$eval('#rplus-tZ', k => k.click()); await p.waitForTimeout(60);
    pruefe(n + 'Gesperrtes Plus bei der Zugabe unterbricht das Abspielen nicht', (await text(p, '#abspielen')) === 'Anhalten' && z(await text(p, '#kern-zeit')) < 20, await text(p, '#kern-zeit')); await p.click('#knopf-blatt');
    // Sprache in der Pause: Zeit und Füllung bleiben, nur die Texte wechseln
    await p.click('#abspielen'); await p.waitForTimeout(700); await p.click('#abspielen'); await p.waitForTimeout(100);
    const deZeit = await text(p, '#kern-zeit'), deFuell = await p.$eval('#abspielen', k => k.style.getPropertyValue('--p'));
    await p.click('#sprache');
    pruefe(n + 'Sprache in der Pause: Zeit und Füllung bleiben, Texte und Ansage wechseln', (await text(p, '#kern-zeit')) === deZeit.replace('nach', 'after').replace(',', '.') && (await p.$eval('#abspielen', k => k.style.getPropertyValue('--p'))) === deFuell && (await text(p, '#abspielen')) === 'Play' && (await text(p, '#ansage')) === '', deZeit + ' -> ' + await text(p, '#kern-zeit'));
    await p.click('#sprache'); await p.click('#knopf-blatt');
    await p.focus('#abspielen'); await p.evaluate(() => { window.__wechsel = 0; new MutationObserver(() => window.__wechsel++).observe(document.getElementById('abspielen'), { childList: true }); });
    await p.keyboard.down('Enter'); for (let i = 0; i < 8; i++) await p.keyboard.down('Enter'); await p.keyboard.up('Enter');
    pruefe(n + 'Gehaltene Eingabetaste startet genau einmal', (await p.evaluate(() => window.__wechsel)) === 1 && (await text(p, '#abspielen')) === 'Anhalten', await p.evaluate(() => window.__wechsel));
    await p.keyboard.press('Enter');
    await p.click('#abspielen'); await p.waitForTimeout(300); await p.locator('#rplus-t').click();
    pruefe(n + 'Regler während des Abspielens: hält an und zeigt die neue Zeit', (await text(p, '#kern-zeit')).includes('46') && (await text(p, '#abspielen')) === 'Abspielen' && !(await p.$eval('#abspielen', k => k.classList.contains('fortschritt'))));
  });

  const band = (o, n) => seite({ ...o, name: n }, async p => {
    const passt = async id => p.evaluate(id => {
      const g = { kA: [0.01, 0.02, 0.06, 0.12, 0.4, 1], CT: [0, 1, 50, 110, 200, 350, 600] }[id], v = Number(document.getElementById('rf-' + id).value.replace(',', '.'));
      let k = 0; for (let i = 0; i < g.length - 1; i++) if (v >= g[i] - 1e-9) k = i;
      const l = x => id === 'kA' ? Math.log(x / 0.01) / Math.log(100) : x / 600, a = document.getElementById('rband-' + id).getBoundingClientRect(), m = document.querySelector('#rband-' + id + ' i').getBoundingClientRect();
      return Math.abs(m.left - a.left - l(g[k]) * a.width) < 1 && Math.abs(m.width - Math.max((l(g[k + 1]) - l(g[k])) * a.width, 7)) < 1;
    }, id);
    pruefe(n + 'Band: beim Laden gleitet nichts, Marke liegt auf dem aktiven Bereich, auch bei C_T = 0 sichtbar', (await p.evaluate(() => document.getAnimations().length)) === 0 && await passt('kA') && await passt('CT'));
    const gleitet = v => p.evaluate(v => { const f = document.getElementById('rf-kA'); f.value = v; f.dispatchEvent(new Event('change')); document.body.offsetWidth; return document.getAnimations().filter(a => a.effect.target.matches && a.effect.target.matches('.band i')).length; }, v);
    pruefe(n + 'Band: im selben Bereich bewegt sich nichts', (await gleitet('0,25')) === 0 && await passt('kA'));
    const unterwegs = await gleitet('0,0997');
    pruefe(n + 'Band: neuer Name steht sofort da (halbes kA: einfacher Thermobecher)', (await text(p, '#rbl-kA')) === 'einfacher Thermobecher', await text(p, '#rbl-kA'));
    await ruhe(p);
    pruefe(n + 'Band: Marke gleitet zum neuen Bereich und liegt dort genau', unterwegs > 0 && await passt('kA'), unterwegs);
    // sieben Bereichswechsel kurz hintereinander: Endlage stimmt, ein einziges blaues Element
    for (const v of [0, 400, 700, 100, 900, 300, 1000]) { await p.$eval('#rr-kA', (e, v) => { e.value = v; e.dispatchEvent(new Event('input')); }, v); await p.waitForTimeout(40); }
    await ruhe(p);
    pruefe(n + 'Band: schnelles Ziehen über alle Bereiche endet richtig, nur eine Marke', await passt('kA') && (await text(p, '#rbl-kA')) === 'offene Tasse (grob)' && (await p.$$('#rband-kA i')).length === 1);
    await p.click('#knopf-blatt'); await ruhe(p);
    pruefe(n + 'Standardwerte: ein einfacher Klick setzt zurück, Marke und Name kehren zurück', (await text(p, '#kern')).includes('43,01') && await passt('kA') && (await text(p, '#rbl-kA')) === 'Tasse mit Deckel');
    const a = await kasten(p, '#abspielen'), k = await kasten(p, '#knopf-blatt');
    pruefe(n + 'Abstand zwischen „Abspielen“ und „Standardwerte“: am Handy mindestens 24 px, in einer Zeile', o.isMobile ? k.l - a.r >= 24 && Math.abs(k.o - a.o) < 1 : k.l - a.r >= 8, k.l - a.r);
  });

  // Wischen zum Scrollen verstellt keinen Regler (Befund B-01), waagerechtes Ziehen schon; Zahlenfeld ohne Zoom am iPhone
  const wischen = seite({ ...HANDY, viewport: { width: 390, height: 664 }, name: 'Handy: ' }, async (p, ctx) => {
    const c = await ctx.newCDPSession(p), n = 'Handy: ';
    const finger = async (x0, y0, x1, y1) => {
      await c.send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: [{ x: x0, y: y0 }] });
      for (let i = 1; i <= 8; i++) { await c.send('Input.dispatchTouchEvent', { type: 'touchMove', touchPoints: [{ x: x0 + (x1 - x0) * i / 8, y: y0 + (y1 - y0) * i / 8 }] }); await p.waitForTimeout(12); }
      await c.send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] }); await p.waitForTimeout(60);
    };
    const werte = () => p.$$eval('.regler .feld', l => l.map(x => x.value).join(' '));
    const vorher = await werte(); let gescrollt = 0;
    for (const id of ['t', 'thM', 'VK_ml', 'QW', 'kA', 'CT']) {
      await p.evaluate(id => document.getElementById('rr-' + id).scrollIntoView({ block: 'center' }), id);
      const b = await p.locator('#rr-' + id).boundingBox(), y0 = await p.evaluate(() => scrollY);
      await finger(b.x + b.width * 0.8, b.y + b.height / 2, b.x + b.width * 0.8 + 6, b.y + b.height / 2 - 220);
      gescrollt += Math.abs((await p.evaluate(() => scrollY)) - y0);
    }
    pruefe(n + 'Wischen über sechs Schieber scrollt die Seite und verstellt nichts', (await werte()) === vorher && gescrollt > 300, gescrollt + ' px; ' + await werte());
    // Wischen über einen begrenzten Regler: der gemerkte Wunsch bleibt (t 45 auf 15 und zurück, dazwischen über die Zugabe gewischt)
    const wische = async id => { await p.evaluate(id => document.getElementById('rr-' + id).scrollIntoView({ block: 'center' }), id); const q = await p.locator('#rr-' + id).boundingBox(); await finger(q.x + q.width * 0.3, q.y + q.height / 2, q.x + q.width * 0.3 + 5, q.y + q.height / 2 - 220); };
    await feld(p, 't', '15'); await wische('tZ'); await feld(p, 't', '45');
    pruefe(n + 'Wischen über die begrenzte Zugabe: danach wieder 45 min und 6,69 K', (await wert(p, 'tZ')) === '45' && (await text(p, '#wd')) === '6,69 K', await wert(p, 'tZ') + ' ' + await text(p, '#wd'));
    await p.tap('#rf-t'); await p.keyboard.type('60'); await wische('thM');
    pruefe(n + 'Wischen übernimmt eine getippte, noch offene Zahl (Zeit 60)', (await wert(p, 't')) === '60' && (await text(p, '#kern-zeit')) === 'nach 60 min', await wert(p, 't') + ' ' + await text(p, '#kern-zeit')); await p.$eval('#knopf-blatt', k => k.click());
    await p.$eval('#abspielen', k => k.click()); await p.waitForTimeout(900); await wische('thM');
    pruefe(n + 'Wischen beim Abspielen: läuft weiter, Milch bleibt 5,0 °C', (await text(p, '#abspielen')) === 'Anhalten' && (await wert(p, 'thM')) === '5,0' && !(await text(p, '#kern-zeit')).includes('45'), await text(p, '#kern-zeit'));
    await p.$eval('#knopf-blatt', k => k.click());
    await p.evaluate(() => document.getElementById('rr-t').scrollIntoView({ block: 'center' }));
    const b = await p.locator('#rr-t').boundingBox(), x = b.x + 11 + (b.width - 22) * 44 / 179;
    await finger(x, b.y + b.height / 2, x + 60, b.y + b.height / 2 + 2);
    pruefe(n + 'waagerechtes Ziehen am Griff verstellt den Regler', Number(await wert(p, 't')) > 80, await wert(p, 't'));
    pruefe(n + 'Zahlenfelder mit mindestens 16 px Schrift (sonst vergrößert das iPhone die Seite)', await p.$$eval('.regler .feld', l => l.every(e => parseFloat(getComputedStyle(e).fontSize) >= 16)));
  });

  // Eigene Inhaltssicherheitsrichtlinie wirksam (kein bypassCSP): die ganze Bedienung ohne eine einzige Meldung
  const richtlinie = seite({ ...LAPTOP, bypassCSP: false, name: 'Mit eigener CSP: ' }, async p => {
    await feld(p, 'kA', '0,03'); await p.click('#sprache'); await p.click('#abspielen'); await p.waitForTimeout(300); await p.click('#abspielen'); await p.click('#rplus-t'); await feld(p, 'thM', '999'); await p.click('#knopf-blatt'); await p.setViewportSize({ width: 500, height: 800 }); await p.waitForTimeout(100);
    pruefe('Mit eigener CSP: Bedienung führt zu den Werten des Blatts', (await text(p, '#kern')).includes('43.01'));
  });

  // Kasten bleibt am Handy oben (E1): Differenz und jeder Regler zugleich im Bild, Fokus nie unter dem Kasten, am Laptop unverändert
  const kasten_oben = Promise.all([[320, 568], [350, 640], [360, 640], [480, 800], [390, 664], [390, 844], [844, 390], [932, 430], [320, 180], [1366, 768]].map(([w, h]) => seite({ viewport: { width: w, height: h }, name: w + ' × ' + h + ': ' }, async p => {
    const n = w + ' × ' + h + ': ';
    const zurueck = async () => { await p.focus('#rf-CT'); let zahl = 0; for (let i = 0; i < 40; i++) { await p.keyboard.press('Shift+Tab'); zahl += await p.evaluate(() => { const a = document.activeElement, r = a.getBoundingClientRect(), k = document.getElementById('kern').getBoundingClientRect(); return a.closest('.regler') && r.top < k.bottom - 2 && r.bottom > k.top + 2 ? 1 : 0; }); } return zahl; };
    if (h <= 300) { pruefe(n + 'sehr niedriges Fenster (400 % Zoom): Kasten steht nicht fest, Fokus frei', (await p.$eval('#kern', k => getComputedStyle(k).position)) === 'static' && (await zurueck()) === 0); return; }
    if (w > 1023) { pruefe(n + 'Kasten am Laptop unverändert', (await p.$eval('#kern', k => getComputedStyle(k).position)) === 'static'); return; }
    const weg = await p.evaluate(async () => { const l = []; for (const r of document.querySelectorAll('.regler')) { r.scrollIntoView({ block: 'center' }); await new Promise(f => requestAnimationFrame(f)); const w = document.getElementById('wd').getBoundingClientRect(), q = r.querySelector('input[type=range]').getBoundingClientRect(), k = document.getElementById('kern').getBoundingClientRect(); if (!(w.top >= 0 && w.bottom <= innerHeight && q.top >= k.bottom - 1 && q.bottom <= innerHeight)) l.push(r.dataset.r); } return l; });
    pruefe(n + 'Temperaturdifferenz bei allen zehn Reglern im Bild', weg.length === 0, weg.join(', '));
    const verdeckt = await zurueck(); await p.click('#sprache'); const englisch = await zurueck();
    pruefe(n + 'Fokus beim Zurücktabben nie unter dem Kasten, deutsch und englisch (WCAG 2.4.11)', verdeckt === 0 && englisch === 0, verdeckt + ' ' + englisch);
  })));

  // Dunkler Kontrastmodus: Diagramm und Säulen auf hellem Grund, sonst wäre Tasse 2 unsichtbar (Befund B-10)
  const kontrast = seite({ ...LAPTOP, forcedColors: 'active', colorScheme: 'dark', name: 'Kontrastmodus: ' }, async p => {
    pruefe('Kontrastmodus dunkel: Diagramm und Säulen auf hellem Grund, Fortschritt ohne doppelte Schrift', await p.evaluate(() => ['dia', 'saeulen'].every(id => (h => 'rgb(' + [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16)).join(', ') + ')')(getComputedStyle(document.documentElement).getPropertyValue('--karte').trim()) === getComputedStyle(document.getElementById(id)).backgroundColor)) && (await p.$eval('#abspielen', k => getComputedStyle(k, '::after').display)) === 'none');
  });

  const schalter = (o, n) => seite({ ...o, name: n }, async p => {
    const rand = () => p.$eval('.sp-text i', m => getComputedStyle(m).clipPath);
    const zahlen = s => s.match(/[\d.]+/g).map(Number);          // oben, rechts, unten, links
    const de = zahlen(await rand());
    const [x, y] = await p.$eval('#sprache', k => { const r = k.getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; });
    if (!o.hasTouch) {
      await p.mouse.move(x, y); await p.mouse.down(); await ruhe(p);
      const druck = zahlen(await rand());
      pruefe(n + 'Sprachknopf: Drücken streckt den Strich zur anderen Sprache', druck[1] < de[1] - 5 && (await p.evaluate(() => document.documentElement.lang)) === 'de', de + ' | ' + druck);
      await p.mouse.move(x, y + 200); await p.mouse.up(); await ruhe(p);
      pruefe(n + 'Sprachknopf: Wegziehen bricht ab', (await p.evaluate(() => document.documentElement.lang)) === 'de' && String(zahlen(await rand())) === String(de));
    }
    await p.$eval('#sprache', k => k.click());
    const mitten = await p.evaluate(() => { const l = document.getAnimations().filter(a => a.effect.target.matches('.sp-text i')); l.forEach(a => { a.pause(); a.currentTime = 45; }); const r = getComputedStyle(document.querySelector('.sp-text i')).clipPath; l.forEach(a => a.play()); return [l.length, r]; });
    await ruhe(p);
    const en = zahlen(await rand()), m = zahlen(mitten[1]);
    pruefe(n + 'Sprachknopf: Strich streckt sich, wird dünner und liegt danach unter EN', mitten[0] > 0 && m[1] + m[3] < de[1] + de[3] - 8 && m[0] > de[0] + 0.3 && en[3] > 60 && en[1] < 1 && en[0] < 0.1 && (await p.evaluate(() => document.documentElement.lang)) === 'en', de + ' | ' + m + ' | ' + en);
    await p.click('#sprache'); await p.click('#sprache'); await ruhe(p);
    pruefe(n + 'Sprachknopf: nach echtem Klick ist nichts mehr gedrückt, Strich genau unter EN', !(await p.$eval('#sprache', k => k.classList.contains('drueckt'))) && String(zahlen(await rand())) === String(en), await rand());
    pruefe(n + 'Englisch: Knöpfe und Vergleich übersetzt', (await text(p, '#abspielen')) === 'Play' && (await text(p, '#knopf-blatt')) === 'Default values' && (await text(p, '#rbl-kA')) === 'cup with lid');
    pruefe(n + 'axe-core Englisch ohne Verstoß', (await axe(p)).length === 0, (await axe(p)).join(', '));
    // längste Zeitangabe auf Englisch: Säulen und Knopf rutschen beim Abspielen nicht
    await feld(p, 't', '180');
    const vorher = (await kasten(p, '#abspielen')).o; let hoechst = 0;
    await p.click('#abspielen');
    for (let i = 0; i < 6; i++) { await p.waitForTimeout(60); hoechst = Math.max(hoechst, Math.abs((await kasten(p, '#abspielen')).o - vorher)); }
    await p.evaluate(() => { const z = document.getElementById('saeulen-zeit'); z.textContent = '179.9'; });
    hoechst = Math.max(hoechst, Math.abs((await kasten(p, '#abspielen')).o - vorher));
    pruefe(n + 'Englisch, 180 min: Knopf bleibt beim Abspielen auf seiner Höhe', hoechst < 0.5, hoechst);
  });

  const reduziert = seite({ ...LAPTOP, reducedMotion: 'reduce', name: 'Bewegung reduziert: ' }, async p => {
    const n = 'Bewegung reduziert: ';
    await feld(p, 'kA', '0,03'); await p.$eval('#sprache', k => k.click()); await p.$eval('#sprache', k => k.click());
    pruefe(n + 'kein Gleiten (Marke im Band, Strich im Sprachknopf)', (await p.evaluate(() => document.getAnimations().length)) === 0, await p.evaluate(() => document.getAnimations().map(a => a.animationName || a.transitionProperty).join(', ')));
    await p.click('#knopf-blatt');
    await p.click('#abspielen');
    const zeiten = await p.evaluate(() => new Promise(f => { const s = new Set(), i = setInterval(() => s.add(document.getElementById('kern-zeit').textContent), 20); setTimeout(() => { clearInterval(i); f([...s]); }, 2100); }));
    pruefe(n + 'Abspielen läuft in Stufen (0 / 4,5 / 9 min …), Knopf zeigt den Stand', zeiten.length >= 3 && zeiten.length <= 5 && zeiten.includes('nach 4,5 min') && zeiten.includes('nach 9 min') && await p.$eval('#abspielen', k => k.classList.contains('fortschritt')), zeiten.join(' | '));
    await p.waitForFunction(() => !document.getElementById('abspielen').classList.contains('fortschritt'), null, { timeout: 9000 });
    pruefe(n + 'Abspielen endet bei 45 min', (await text(p, '#kern')).includes('43,01'));
  });

  const raum = Promise.all([[1280, 720], [1366, 768], [1920, 1080], [1024, 768], [768, 1024], [600, 900], [500, 900], [360, 740], [320, 640]].map(([w, h]) => seite({ viewport: { width: w, height: h }, name: w + ' × ' + h + ': ' }, async p => {
    const quer = await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth), u = await p.$eval('#regler-vergleich', e => Math.round(e.getBoundingClientRect().bottom));
    pruefe(w + ' × ' + h + ': kein Querscrollen' + (w >= 1280 ? ', alle Regler ohne Bildlauf' : ''), quer && (w < 1280 || u <= h), 'Unterkante ' + u);
    pruefe(w + ' × ' + h + ': Zahlen im Kasten passen in ihre Spalten', await p.$$eval('#w1, #w2, #wd', l => l.every(x => x.scrollWidth <= x.clientWidth + 1)), await p.$$eval('#w1, #w2, #wd', l => l.map(x => x.scrollWidth + '/' + x.clientWidth).join(' ')));
  })));

  await Promise.all([abspielen(LAPTOP, 'Laptop: '), abspielen(HANDY, 'Handy: '), band(LAPTOP, 'Laptop: '), band(HANDY, 'Handy: '), schalter(LAPTOP, 'Laptop: '), schalter(HANDY, 'Handy: '), reduziert, raum, wischen, kontrast, richtlinie, kasten_oben]);
  await b.close();
  let ok = 0;
  for (const [name, gut, info] of erg) { console.log((gut ? 'bestanden   ' : 'FEHLER      ') + name + (gut || !info ? '' : '  [' + info + ']')); ok += gut; }
  console.log('\n' + ok + ' von ' + erg.length + ' bestanden');
  process.exit(ok === erg.length ? 0 : 1);
})();
