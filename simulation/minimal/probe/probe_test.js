// Browsertest der Proben „Halten“ und „Menü“ (nicht in der Seite, siehe LIESMICH.md). Baut die Probe in den Ordner für
// vorübergehende Dateien und prüft sie in Chromium. Aufruf: node simulation/minimal/probe/probe_test.js
const path = require('path');
const fs = require('fs');
const os = require('os');
const { execFileSync } = require('child_process');
const TESTS = path.join(__dirname, '../../tests');
const { chromium } = require(require.resolve('playwright', { paths: [TESTS, __dirname] }));

const ZIEL = path.join(fs.mkdtempSync(path.join(os.tmpdir(), 'kaffee-probe-')), 'probe.html');
execFileSync('python3', [path.join(__dirname, '../bauen_minimal.py'), '--mit', 'halten,menue', '--ziel', ZIEL]);
const DATEI = 'file://' + ZIEL;
const AXE = fs.readFileSync(require.resolve('axe-core/axe.min.js', { paths: [TESTS] }), 'utf8');
const erg = [];
const pruefe = (name, ok, info) => erg.push([name, !!ok, info === undefined ? '' : String(info)]);
const text = (p, s) => p.textContent(s);
const wert = (p, id) => p.$eval('#rf-' + id, e => e.value);
const feld = async (p, id, v) => { await p.fill('#rf-' + id, v); await p.press('#rf-' + id, 'Enter'); };
const mitte = async (p, s) => { const b = await p.locator(s).boundingBox(); return [b.x + b.width / 2, b.y + b.height / 2]; };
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

  const halten = (o, n) => seite({ ...o, name: n }, async (p, ctx) => {
    const breite = (await kasten(p, '#knopf-blatt')).b, c = o.hasTouch ? await ctx.newCDPSession(p) : null;
    let x, y;
    const runter = async () => {
      await p.locator('#knopf-blatt').scrollIntoViewIfNeeded(); [x, y] = await mitte(p, '#knopf-blatt');
      if (c) await c.send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: [{ x, y }] }); else { await p.mouse.move(x, y); await p.mouse.down(); }
    };
    const hoch = () => c ? c.send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] }) : p.mouse.up();
    const druck = async ms => { await runter(); await p.waitForTimeout(ms); await hoch(); await p.waitForTimeout(40); };
    const anders = async () => { await feld(p, 'thM', '60'); await p.evaluate(() => document.activeElement.blur()); };
    await anders();
    await druck(60);
    pruefe(n + 'Standardwerte: kurzes Tippen setzt nicht zurück, zeigt „Länger halten“, Knopf bleibt gleich breit', (await wert(p, 'thM')) === '60,0' && (await text(p, '#knopf-blatt')) === 'Länger halten' && Math.abs((await kasten(p, '#knopf-blatt')).b - breite) < 0.1, (await kasten(p, '#knopf-blatt')).b + ' statt ' + breite);
    await p.waitForTimeout(100);
    pruefe(n + 'Standardwerte: Ansage erklärt das Halten', (await text(p, '#ansage')).includes('gedrückt halten'), await text(p, '#ansage'));
    pruefe(n + 'axe-core mit Hinweis ohne Verstoß', (await axe(p)).length === 0, (await axe(p)).join(', '));
    await p.waitForFunction(() => document.getElementById('knopf-blatt').textContent === 'Standardwerte', null, { timeout: 4000 });
    await druck(350);
    pruefe(n + 'Standardwerte: zu früh losgelassen, Werte bleiben', (await wert(p, 'thM')) === '60,0');
    await p.waitForFunction(() => document.getElementById('knopf-blatt').textContent === 'Standardwerte', null, { timeout: 4000 });
    await runter(); await p.waitForTimeout(850);
    pruefe(n + 'Standardwerte: nach 0,7 s ist der Knopf voll, ausgelöst wird erst beim Loslassen (WCAG 2.5.2)', (await wert(p, 'thM')) === '60,0' && (await p.$eval('#knopf-blatt', k => getComputedStyle(k, '::after').clipPath)) === 'inset(0px)', await p.$eval('#knopf-blatt', k => getComputedStyle(k, '::after').clipPath));
    await hoch(); await p.waitForTimeout(120);
    pruefe(n + 'Standardwerte: Loslassen setzt zurück, der Klick danach löst nichts mehr aus', (await wert(p, 'thM')) === '5,0' && (await text(p, '#kern')).includes('43,01') && (await text(p, '#knopf-blatt')) === 'Standardwerte' && (await text(p, '#ansage')).includes('Standardwerte'), await text(p, '#knopf-blatt'));
    await anders(); await druck(60); await druck(60);
    pruefe(n + 'Standardwerte: zweimal Tippen setzt ebenfalls zurück (Ausweg ohne Halten)', (await wert(p, 'thM')) === '5,0');
    await anders(); await p.focus('#knopf-blatt'); await p.keyboard.press('Enter');
    pruefe(n + 'Standardwerte: Tastatur setzt sofort zurück', (await wert(p, 'thM')) === '5,0');
    await anders(); await p.$eval('#knopf-blatt', k => k.click());
    pruefe(n + 'Standardwerte: Hilfstechnik (Klick ohne Zeiger) setzt sofort zurück', (await wert(p, 'thM')) === '5,0');
    if (!c) {
      await anders(); await runter(); await p.waitForTimeout(200); await p.mouse.move(x, y + 200); await p.waitForTimeout(800); await p.mouse.up();
      pruefe(n + 'Standardwerte: Zeiger verlässt den Knopf, Abbruch', (await wert(p, 'thM')) === '60,0' && !(await p.$eval('#knopf-blatt', k => k.classList.contains('haelt'))));
    }
  });

  const menue = (o, n) => seite({ ...o, name: n }, async p => {
    const passt = async id => p.evaluate(id => {
      const g = { kA: [0.01, 0.02, 0.06, 0.12, 0.4, 1], CT: [0, 1, 50, 110, 200, 350, 600] }[id], v = Number(document.getElementById('rf-' + id).value.replace(',', '.'));
      let k = 0; for (let i = 0; i < g.length - 1; i++) if (v >= g[i] - 1e-9) k = i;
      const l = x => id === 'kA' ? Math.log(x / 0.01) / Math.log(100) : x / 600, a = document.getElementById('rband-' + id).getBoundingClientRect(), m = document.querySelector('#rband-' + id + ' i').getBoundingClientRect();
      return Math.abs(m.left - a.left - l(g[k]) * a.width) < 1 && Math.abs(m.width - Math.max((l(g[k + 1]) - l(g[k])) * a.width, 7)) < 1;
    }, id);
    // Menü: jede Zeile setzt einen Wert, der zu ihrem Namen passt
    for (const [id, anzahl] of [['kA', 5], ['CT', 6]]) {
      let gut = true; const info = [];
      for (let i = 0; i < anzahl; i++) {
        await p.click('#rbm-' + id);
        const zeile = p.locator('.menue:not(.zu) [role=menuitemradio]').nth(i), name = await zeile.locator('span').first().textContent(), w = (await zeile.locator('.wert').textContent()).split(' ')[0];
        await zeile.click(); await ruhe(p); await p.waitForTimeout(130);
        const v = await wert(p, id), ok = (await text(p, '#rbm-' + id)) === name && Number(v.replace(',', '.')) === Number(w.replace(',', '.')) && await passt(id) && (await p.$$('.menue')).length === 0;
        if (!ok) gut = false; info.push(name + ' ' + w + '/' + v);
      }
      pruefe(n + 'Menü ' + id + ': jede der ' + anzahl + ' Zeilen setzt den Wert ihres Bereichs', gut && await p.locator('#rf-' + id).count() === 1, info.join(', '));
    }
    await p.focus('#knopf-blatt'); await p.keyboard.press('Enter');
    pruefe(n + 'Menü „Tasse mit Deckel“ ist genau der Wert des Blatts', await (async () => { await p.click('#rbm-kA'); await p.locator('.menue [role=menuitemradio]').nth(3).click(); return (await text(p, '#kern')).includes('43,01') && (await text(p, '#kern')).includes('36,31'); })());
    await p.waitForTimeout(130);
    // Ursprung am Knopf, ganz im Bild
    for (const id of ['kA', 'CT']) {
      await p.locator('#rbm-' + id).scrollIntoViewIfNeeded();
      await p.click('#rbm-' + id); await ruhe(p);
      const g = await p.evaluate(id => { const m = document.querySelector('.menue:not(.zu)'), a = m.getBoundingClientRect(), k = document.getElementById('rbm-' + id).getBoundingClientRect(), u = getComputedStyle(m).transformOrigin.split(' ').map(parseFloat);
        return { im: a.top >= 0 && a.bottom <= innerHeight && a.left >= 0 && a.right <= innerWidth, dx: a.left + u[0] - (k.left + k.width / 2), dy: Math.min(Math.abs(a.top + u[1] - k.bottom), Math.abs(a.top + u[1] - k.top)), offen: document.getElementById('rbm-' + id).getAttribute('aria-expanded') }; }, id);
      pruefe(n + 'Menü ' + id + ': wächst aus seinem Knopf (Ursprung), liegt ganz im Bild', g.im && Math.abs(g.dx) < 1 && g.dy < 6 && g.offen === 'true', JSON.stringify(g));
      if (id === 'kA') pruefe(n + 'axe-core mit offenem Menü ohne Verstoß', (await axe(p)).length === 0, (await axe(p)).join(', '));
      await p.keyboard.press('Escape'); await p.waitForTimeout(130);
      pruefe(n + 'Menü ' + id + ': Esc schließt, Fokus zurück am Knopf', (await p.$$('.menue')).length === 0 && await p.evaluate(id => document.activeElement.id === 'rbm-' + id && document.activeElement.getAttribute('aria-expanded') === 'false', id));
    }
    await p.focus('#rbm-kA'); await p.keyboard.press('ArrowDown');
    const a0 = await p.evaluate(() => document.activeElement.textContent); await p.keyboard.press('ArrowDown');
    const a1 = await p.evaluate(() => document.activeElement.textContent); await p.keyboard.press('ArrowDown');
    const a2 = await p.evaluate(() => document.activeElement.textContent); await p.keyboard.press('Enter');
    pruefe(n + 'Menü: Pfeile wandern im Kreis, Enter wählt', a0.startsWith('Tasse mit Deckel') && a1.startsWith('offene Tasse') && a2.startsWith('sehr gute') && (await text(p, '#rbm-kA')) === 'sehr gute Isolierflasche', [a0, a1, a2].join(' | '));
    await p.click('#rbm-kA'); await p.mouse.click(5, 5); await p.waitForTimeout(130);
    pruefe(n + 'Menü: Tippen daneben schließt', (await p.$$('.menue')).length === 0);
    await p.click('#rbm-kA'); await p.keyboard.press('Tab'); await p.waitForTimeout(130);
    pruefe(n + 'Menü: Tab schließt', (await p.$$('.menue')).length === 0);
  });

  const schmal = Promise.all([[1280, 720], [1366, 768], [360, 740], [320, 640]].map(([w, h]) => seite({ viewport: { width: w, height: h }, name: w + ' × ' + h + ': ' }, async p => {
    const quer = () => p.evaluate(() => document.documentElement.scrollWidth <= innerWidth), u = await p.$eval('#regler-vergleich', e => Math.round(e.getBoundingClientRect().bottom));
    pruefe(w + ' × ' + h + ': kein Querscrollen' + (w >= 1280 ? ', alle Regler ohne Bildlauf' : ''), await quer() && (w < 1280 || u <= h), 'Unterkante ' + u);
    await feld(p, 'CT', '255');
    pruefe(w + ' × ' + h + ': Plus und Zahlenfeld liegen über dem langen Namen', await quer() && await p.evaluate(() => ['rplus-CT', 'rf-CT', 'rplus-kA', 'rf-kA'].every(id => { const k = document.getElementById(id); k.scrollIntoView({ block: 'center' }); const r = k.getBoundingClientRect(); return [r.top + 2, r.top + r.height / 2, r.bottom - 2].every(y => [r.left + 2, r.right - 2].every(x => k.contains(document.elementFromPoint(x, y)))); })));
  })));
  await Promise.all([halten(LAPTOP, 'Laptop: '), halten(HANDY, 'Handy: '), menue(LAPTOP, 'Laptop: '), menue(HANDY, 'Handy: '), schmal]);
  await b.close();
  fs.rmSync(path.dirname(ZIEL), { recursive: true });
  let ok = 0;
  for (const [name, gut, info] of erg) { console.log((gut ? 'bestanden   ' : 'FEHLER      ') + name + (gut || !info ? '' : '  [' + info + ']')); ok += gut; }
  console.log('\n' + ok + ' von ' + erg.length + ' bestanden');
  process.exit(ok === erg.length ? 0 : 1);
})();
