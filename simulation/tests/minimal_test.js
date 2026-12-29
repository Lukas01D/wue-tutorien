// Browsertest der schlanken Seite (simulation/minimal/Kaffee_Simulation_schlank.html), Chromium über Playwright, axe-core wie browsertest.js.
// Aufruf: node simulation/tests/minimal_test.js   (vorher einmal: cd simulation/tests && npm ci)
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

const DATEI = 'file://' + path.join(__dirname, '../minimal/Kaffee_Simulation_schlank.html');
const AXE = fs.readFileSync(require.resolve('axe-core/axe.min.js'), 'utf8');
const erg = [];
const pruefe = (name, ok, info) => erg.push([name, !!ok, info || '']);
const setze = (p, id, v) => p.$eval('#rr-' + id, (e, v) => { e.value = v; e.dispatchEvent(new Event('input')); }, v);
// „Standardwerte“ mit der Tastatur; den einfachen Klick prüft bewegung_test.js
const standard = async p => { await p.focus('#knopf-blatt'); await p.keyboard.press('Enter'); };
const zahlen = s => (s.match(/−?\d+,\d+/g) || []).map(z => Number(z.replace('−', '-').replace(',', '.')));

(async () => {
  const b = await chromium.launch();
  for (const [w, h] of [[1366, 768], [390, 844]]) {
    const ctx = await b.newContext({ viewport: { width: w, height: h }, bypassCSP: true });
    const p = await ctx.newPage();
    const fehler = [], anfragen = [];
    p.on('pageerror', e => fehler.push(e.message));
    p.on('console', m => { if (m.type() === 'error') fehler.push(m.text()); });
    p.on('request', r => { if (!r.url().startsWith('file:') && !r.url().startsWith('data:')) anfragen.push(r.url()); });
    await p.goto(DATEI);
    await p.evaluate(() => document.fonts.ready);
    const n = w + ' px: ';
    const kern = () => p.textContent('#kern'), saeulen = () => p.textContent('#saeulen');
    const k0 = await kern(), s0 = await saeulen();
    pruefe(n + 'Kasten mit Werten des Blatts (43,01 / 36,31 / 6,69 K)', ['43,01', '36,31', '6,69'].every(z => k0.includes(z)), k0);
    pruefe(n + 'Kasten: Tasse 1 (Milch zu Beginn), Tasse 2 (Milch später), Temperaturdifferenz', k0.includes('Milch zu Beginn') && k0.includes('Milch später') && k0.includes('Temperatur­differenz'));
    pruefe(n + 'Säulen 15,50 und 23,82 kJ, Unterschied 8,31 kJ', ['15,50', '23,82', '8,31'].every(z => s0.includes(z)), s0);
    pruefe(n + 'keine Fragen, kein Ausklappen, keine Hinweistexte', (await p.$$('textarea, select, fieldset, details, input[type=radio], input[type=checkbox]')).length === 0 && (await p.$$eval('.regler .hinweis', l => l.filter(x => x.textContent.trim()).length)) === 0);
    pruefe(n + 'zehn Regler mit − und + (mit Kaffeemenge, Tassenwärmer und Wärmekapazität)', (await p.$$('.regler')).length === 10 && (await p.$$('.pm')).length === 20 && !!(await p.$('#rr-QW')) && !!(await p.$('#rr-VK_ml')) && !!(await p.$('#rr-CT')));
    pruefe(n + 'keine waagerechte Bildlaufleiste', await p.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth));
    pruefe(n + 'Säulen neben oder direkt unter dem Diagramm', await p.evaluate(() => {
      const d = document.getElementById('dia').getBoundingClientRect(), s = document.getElementById('saeulen').getBoundingClientRect();
      return d.height > 150 && s.height > 100 && (s.left >= d.right - 1 || s.top - d.bottom < 80);
    }));
    // Zeit bis 180 min, Zugabe höchstens t
    await setze(p, 't', 90);
    const k90 = await kern(), s90 = await saeulen(), d90 = zahlen(k90)[2], q90 = zahlen((await p.$$eval('#saeulen text.zahl', l => l.map(x => x.textContent))).join(' '));   // Säulentext: Q₂ − Q₁, Q₁, Q₂
    pruefe(n + 't = 90 min, Zugabe 45: Temperaturdifferenz 4,34 K, Q₂ − Q₁ = C_G · Δϑ', Math.abs(d90 - 4.34) < 0.006 && Math.abs(1241.8 * d90 / 1000 - q90[0]) < 0.011 && Math.abs(q90[2] - q90[1] - q90[0]) < 0.011, k90 + ' | ' + s90);
    pruefe(n + 'Zeit bis 180 min, Zugabe-Regler bis t', (await p.$eval('#rr-t', e => e.max)) === '180' && (await p.$eval('#rr-tZ', e => e.max)) === '90');
    await setze(p, 'QW', 5);
    const kw = await kern(), dw = zahlen(kw)[2], qw = zahlen((await p.$$eval('#saeulen text.zahl', l => l.map(x => x.textContent))).join(' '));
    pruefe(n + 'Tassenwärmer 5 W bei t = 90 min: wärmer als ohne, Q₂ − Q₁ = C_G · Δϑ', zahlen(kw)[0] > 34.91 && Math.abs(1241.8 * dw / 1000 - qw[0]) < 0.011 && Math.abs(qw[2] - qw[1] - qw[0]) < 0.011, kw);
    await p.fill('#rf-kA', '0,012'); await p.press('#rf-kA', 'Enter');
    pruefe(n + 'Tassenwärmer höchstens bis 95 °C: bei kA 0,012 W/K Obergrenze 0,5 W', (await p.$eval('#rr-QW', e => e.max)) === '0.5' && (await p.$eval('#rf-QW', e => e.value)) === '0,5');
    await p.fill('#rf-kA', '0,1994'); await p.press('#rf-kA', 'Enter');
    pruefe(n + 'Tassenwärmer bei kA des Blatts höchstens 14,5 W (95 °C), bei kA 1 W/K bis 35 W', (await p.$eval('#rr-QW', e => e.max)) === '14.5' && await (async () => { await setze(p, 'kA', 1000); return (await p.$eval('#rr-QW', e => e.max)) === '35'; })());
    await p.fill('#rf-kA', '0,1994'); await p.press('#rf-kA', 'Enter');
    await setze(p, 'QW', 0);
    await setze(p, 'tZ', 90);
    pruefe(n + 'Zugabe nicht über t', (await p.$eval('#rr-tZ', e => e.value)) === '90');
    await setze(p, 't', 20);
    pruefe(n + 't kleiner als Zugabe: Zugabe folgt auf 20 min', (await p.$eval('#rf-tZ', e => e.value)) === '20' && (await p.$eval('#rr-tZ', e => e.max)) === '20');
    await setze(p, 't', 180);
    pruefe(n + 't wieder größer: Zugabe kehrt zum selbst gewählten Wert zurück (90 min)', (await p.$eval('#rf-tZ', e => e.value)) === '90');
    await standard(p); await setze(p, 't', 15); await setze(p, 't', 45);
    pruefe(n + 'Zeit auf 15 min und zurück auf 45: wieder 6,69 K', (await kern()).includes('6,69') && (await p.$eval('#rf-tZ', e => e.value)) === '45', await kern());
    await setze(p, 't', 20); await setze(p, 'tZ', 10); await setze(p, 't', 60);
    pruefe(n + 'Zugabe bei t = 20 min selbst auf 10 gestellt: bleibt 10', (await p.$eval('#rf-tZ', e => e.value)) === '10');
    await standard(p);
    pruefe(n + 'Standardwerte stellt zurück, Knopf heißt „Standardwerte“', (await kern()).includes('43,01') && (await p.textContent('#knopf-blatt')) === 'Standardwerte');
    pruefe(n + 'Säulen: Bildschirmleser hört Werte bis t (45 min), kein Hinweis auf negative Wärme', (await p.$eval('#saeulen', s => s.getAttribute('aria-label'))).includes('bis 45 min') &&
      await p.$eval('#saeulen-hinweis', x => x.hidden));
    // Befund A-01 (Aufarbeitung 12.11.2026): alles Gezeichnete bleibt zwischen den Achsen
    const imDiagramm = () => p.evaluate(() => {
      const a = [...document.querySelectorAll('#dia line.achse')];
      const unten = Number(a.find(l => l.getAttribute('y1') === l.getAttribute('y2')).getAttribute('y1'));
      const oben = Number(a.find(l => l.getAttribute('x1') === l.getAttribute('x2')).getAttribute('y2'));
      const ys = [];
      document.querySelectorAll('#dia polyline.kurve').forEach(l => l.getAttribute('points').split(' ').forEach(q => ys.push(Number(q.split(',')[1]))));
      document.querySelectorAll('#dia line.abfall').forEach(l => ys.push(Number(l.getAttribute('y1')), Number(l.getAttribute('y2'))));
      document.querySelectorAll('#dia circle.ende').forEach(c => { const r = c.getBBox(); ys.push(r.y, r.y + r.height); });
      return ys.every(y => y >= oben - 1 && y <= unten + 1);
    });
    await setze(p, 'VK_ml', 50); await setze(p, 'VM_ml', 200); await setze(p, 'thM', 2); await setze(p, 't', 180); await setze(p, 'tZ', 180);
    const tief = await imDiagramm();
    await standard(p);
    await p.fill('#rf-kA', '0,3'); await p.press('#rf-kA', 'Enter'); await setze(p, 'thU', 30); await setze(p, 't', 180); await setze(p, 'QW', 19.5);
    const hoch = await imDiagramm(), k_hoch = await kern();
    pruefe(n + 'Diagramm: Kurven, Sprünge und Endpunkte zwischen den Achsen (kalte Mischung 5,69 °C; Tassenwärmer 92,09 °C)', tief && hoch && k_hoch.includes('92,09'), k_hoch);
    // Befund A-02: Mischung kälter als der Raum, Tasse 1 nimmt Wärme auf
    await standard(p);
    await setze(p, 'VK_ml', 50); await setze(p, 'thK0', 60); await setze(p, 'thM', 2); await setze(p, 'thU', 30);
    const neg = await p.evaluate(() => {
      const r1 = document.querySelector('#saeulen rect.saeule1'), r2 = document.querySelector('#saeulen rect.saeule2');
      const null_ = Number(document.querySelector('#saeulen line.achse').getAttribute('y1'));
      const d = document.querySelector('#saeulen path.klammer').getAttribute('d').match(/M162 ([\d.]+) h8 V([\d.]+)/);
      return { unter: Math.abs(Number(r1.getAttribute('y')) - null_) < 0.01, h1: Number(r1.getAttribute('height')), h2: Number(r2.getAttribute('height')),
               klammer: Number(d[2]) - Number(d[1]), zahlen: [...document.querySelectorAll('#saeulen text.zahl')].map(x => x.textContent).join(' | '),
               hinweis: !document.getElementById('saeulen-hinweis').hidden };
    });
    pruefe(n + 'Säulen: negative Wärme (−2,97 kJ) zeigt nach unten, Klammer so lang wie beide Säulen (8,76 kJ), Hinweis sichtbar',
      neg.unter && neg.h1 > 5 && Math.abs(neg.klammer - neg.h1 - neg.h2) < 0.5 && neg.zahlen.includes('−2,97') && neg.zahlen.includes('8,76') && neg.hinweis, JSON.stringify(neg));
    await standard(p);
    // Zahlenfeld: getippte Zwischenwerte bleiben (Teil h des Blatts: 5,98 W und 17,4 min), Zeiten mit Komma, Meldung verschwindet
    const tippe = async (id, v) => { await p.fill('#rf-' + id, v); await p.press('#rf-' + id, 'Enter'); await p.focus('#abspielen'); };
    await tippe('QW', '5,98');
    pruefe(n + 'Zahlenfeld: 5,98 W bleibt nach dem Verlassen des Felds, Tasse 1 bei 53,56 °C', (await p.$eval('#rf-QW', e => e.value)) === '5,98' && (await kern()).includes('53,56'), await kern());
    await standard(p); await tippe('t', '17,4');
    pruefe(n + 'Zahlenfeld: 17,4 min bleibt, Diagramm und Bildbeschreibung mit Komma', (await p.$eval('#rf-t', e => e.value)) === '17,4' && (await kern()).includes('50,01') && (await p.textContent('#dia')).includes('Milch nach 17,4 min') && !/\d\.\d/.test(await p.textContent('#dia-beschreibung')), await p.textContent('#dia-beschreibung'));
    await standard(p); await p.click('#rf-thM');
    pruefe(n + 'Zahlenfeld: Antippen markiert den alten Wert', await p.$eval('#rf-thM', e => e.selectionStart === 0 && e.selectionEnd === e.value.length));
    // sofort nach dem Antippen tippen, auch bei gebremster Rechnung: keine Ziffer geht verloren (Fehler vom 28.12.2026 beim Bau: „63,2“ wurde „3,2“)
    const bremse = await ctx.newCDPSession(p); await bremse.send('Emulation.setCPUThrottlingRate', { rate: 6 });
    const getippt = []; await p.focus('#abspielen');
    for (const v of ['63,2', '71,5', '70', '63,5', '12,5', '63,2']) { await p.click('#abspielen', { trial: true }); await p.click('#rf-thM'); await p.keyboard.type(v); await p.keyboard.press('Enter'); getippt.push([v, await p.$eval('#rf-thM', e => e.value)]); if (v !== '70') await p.focus('#abspielen'); }      // nach „70“ bleibt der Fokus im Feld
    await bremse.send('Emulation.setCPUThrottlingRate', { rate: 1 });
    pruefe(n + 'Zahlenfeld: antippen und sofort tippen ergibt genau die getippte Zahl', getippt.every(([a, b]) => Number(a.replace(',', '.')) === Number(b.replace(',', '.'))), JSON.stringify(getippt));
    await tippe('thM', '999');
    const gemeldet = await p.textContent('#rm-thM');
    await standard(p);
    pruefe(n + 'Zahlenfeld: Meldung bei 999 °C, nach „Standardwerte“ wieder weg', gemeldet.includes('zwischen') && (await p.textContent('#rm-thM')) === '' && (await p.$eval('#rf-thM', e => e.value + e.hasAttribute('aria-invalid'))) === '5,0false', gemeldet);
    // Regler, die von anderen abhängen, kehren zum selbst gewählten Wert zurück
    await setze(p, 'QW', 10); await tippe('kA', '0,02'); const klein = await p.$eval('#rf-QW', e => e.value); await tippe('kA', '0,1994');
    pruefe(n + 'Tassenwärmer 10 W: bei kleinem kA begrenzt, danach wieder 10 W', klein === '1,5' && (await p.$eval('#rf-QW', e => e.value)) === '10,0', klein);
    await standard(p);
    await setze(p, 't', 20); await tippe('tZ', '20'); await setze(p, 't', 60);
    pruefe(n + 'Zugabe bei t = 20 min auf genau 20 getippt: bleibt 20', (await p.$eval('#rf-tZ', e => e.value)) === '20');
    await tippe('t', '17,6'); await tippe('tZ', '18');
    pruefe(n + 'Grenze bei gebrochener Zeit: Meldung und Skala nennen 17,6', (await p.textContent('#rm-tZ')).includes('1 und 17,6') && (await p.textContent('#rs-tZ')).endsWith('17,6'), await p.textContent('#rm-tZ') + ' | ' + await p.textContent('#rs-tZ'));
    await standard(p); await p.focus('#rf-thM'); await p.keyboard.type('634'); await p.click('#rf-thM');
    pruefe(n + 'Zahlenfeld: Klick in den eigenen getippten Text markiert ihn nicht', await p.$eval('#rf-thM', e => e.selectionStart === e.selectionEnd), await p.$eval('#rf-thM', e => e.value + ' ' + e.selectionStart + '-' + e.selectionEnd));
    await standard(p);
    if (w > 900) {
      const f = await p.locator('#rf-thK0').boundingBox();      // letzte Ziffer mit der Maus markieren, 5 tippen: 80,5
      await p.mouse.move(f.x + f.width - 1, f.y + f.height / 2); await p.mouse.down(); await p.mouse.move(f.x + f.width - 15, f.y + f.height / 2, { steps: 4 }); await p.mouse.up(); await p.keyboard.type('5'); await p.keyboard.press('Enter');
      pruefe(n + 'Zahlenfeld: eigene Markierung mit der Maus bleibt (80,0 wird 80,5)', (await p.$eval('#rf-thK0', e => e.value)) === '80,5', await p.$eval('#rf-thK0', e => e.value)); await standard(p);
    }
    pruefe(n + 'Differenz an den Säulen rotorange, Seite bleibt hell', JSON.stringify(await p.evaluate(() => [[...document.querySelectorAll('#saeulen .diff-text')].every(t => getComputedStyle(t).fill === 'rgb(201, 60, 12)'), getComputedStyle(document.documentElement).colorScheme.includes('only')])) === '[true,true]');
    // kA-Schieber mit den Pfeiltasten: kein Hängenbleiben bei kleinen Werten
    await p.focus('#rr-kA'); await p.keyboard.press('Home');
    for (let i = 0; i < 60; i++) await p.keyboard.press('ArrowRight');
    const auf = await p.$eval('#rf-kA', e => e.value); for (let i = 0; i < 60; i++) await p.keyboard.press('ArrowLeft');
    pruefe(n + 'kA-Schieber: 60 Pfeiltasten hinauf und wieder hinab auf 0,0100', Number(auf.replace(',', '.')) > 0.0125 && (await p.$eval('#rf-kA', e => e.value)) === '0,0100', auf);
    // Knöpfe am Anschlag: als gesperrt erkennbar, Fokus bleibt
    await standard(p); await tippe('thU', '29,5'); await p.focus('#rplus-thU'); await p.keyboard.press('Enter'); await p.keyboard.press('Enter');
    pruefe(n + 'Plus am Anschlag: 30,0 °C, gesperrt gekennzeichnet, Fokus bleibt', (await p.$eval('#rf-thU', e => e.value)) === '30,0' && await p.evaluate(() => document.activeElement.id === 'rplus-thU' && document.activeElement.getAttribute('aria-disabled') === 'true'));
    pruefe(n + 'Schieber stellt der Browser nach einem Neustart nicht um (autocomplete aus)', await p.$$eval('input[type=range]', l => l.every(x => x.autocomplete === 'off')));
    // Beschriftung im Diagramm: kein Name liegt auf einer Kurve oder auf einem anderen Text
    const belegt = [];
    for (const [t, thM] of [[45, 5], [45, 63.2], [45, 70], [120, 5]]) for (const tZ of [2, 5, 10, 15, 20, 25, 30, 38, 45]) {
      await p.evaluate(([t, thM, tZ]) => { for (const [id, v] of [['t', t], ['thM', thM], ['tZ', tZ]]) { const f = document.getElementById('rf-' + id); f.value = String(v).replace('.', ','); f.dispatchEvent(new Event('change')); } }, [t, thM, tZ]);
      const treffer = await p.evaluate(() => {
        const k = [...document.querySelectorAll('#dia text.kbeschr, #dia text.leise-text')].map(x => { const b = x.getBBox(); return { t: x.textContent, l: b.x, r: b.x + b.width, o: b.y + b.height * 0.2, u: b.y + b.height * 0.8 }; });
        let n = 0; const wo = [];
        document.querySelectorAll('#dia polyline.kurve').forEach(q => { const l = q.points; for (let i = 1; i < l.length; i++) for (let j = 0; j < 4; j++) { const x = l[i - 1].x + (l[i].x - l[i - 1].x) * j / 4, y = l[i - 1].y + (l[i].y - l[i - 1].y) * j / 4; for (const b of k) if (x > b.l && x < b.r && y > b.o && y < b.u) { n++; wo.push(b.t); } } });
        for (let i = 0; i < k.length; i++) for (let j = i + 1; j < k.length; j++) if (k[i].l < k[j].r && k[j].l < k[i].r && k[i].o < k[j].u && k[j].o < k[i].u) { n++; wo.push(k[i].t + ' auf ' + k[j].t); }
        return n ? [...new Set(wo)].join(', ') : '';
      });
      if (treffer) belegt.push(`t ${t}, Zugabe ${tZ}, Milch ${thM}: ${treffer}`);
    }
    pruefe(n + 'Diagramm: alle Namen frei lesbar in 36 Einstellungen (t 45 und 120 min, Zugabe 2 bis 45 min, Milch 5, 63,2 und 70 °C)', belegt.length === 0, belegt.length + ': ' + belegt.slice(0, 4).join(' | '));
    await standard(p);
    // Abspielen
    await p.click('#abspielen');
    await p.waitForTimeout(1500);
    const mitten = await kern();
    pruefe(n + 'Abspielen: Zwischenstand mit verdeckter Zukunft', !mitten.includes('nach 45 min') && (await p.$$('#dia .zukunft')).length === 1, mitten);
    await p.waitForTimeout(6500);
    pruefe(n + 'Abspielen läuft bis t', (await kern()).includes('43,01') && (await saeulen()).includes('23,82') && (await p.textContent('#abspielen')) === 'Abspielen' && (await p.$$('#dia .zukunft')).length === 0);
    // Milch 95 °C, Wärmekapazität, Kaffeemenge
    await setze(p, 'thM', 95);
    pruefe(n + 'Milch 95 °C: Tasse 2 wärmer (−3,65 K), Bildbeschreibung „steigt“', (await kern()).includes('−3,65') && (await p.textContent('#dia-beschreibung')).includes('steigt'));
    await standard(p);
    await setze(p, 'CT', 255);
    const dCT = zahlen(await kern())[2];
    pruefe(n + 'Wärmekapazität 255 J/K: Unterschied kleiner als ohne Tasse', dCT > 3 && dCT < 6.69, String(dCT));
    pruefe(n + 'Vergleich Wärmekapazität 255 J/K: Porzellantasse, Einmachglas', (await p.textContent('#rbl-CT')) === 'Porzellantasse, Einmachglas' && (await p.$eval('#rr-CT', e => e.getAttribute('aria-valuetext'))).includes('Porzellantasse'));
    await standard(p);
    pruefe(n + 'Vergleiche bei Standardwerten: Tasse mit Deckel, Blatt ohne Wärmekapazität', (await p.textContent('#rbl-kA')) === 'Tasse mit Deckel' && (await p.textContent('#rbl-CT')).startsWith('Blatt') && (await p.$$('#rband-kA i')).length === 1 && (await p.$$('#rband-kA span')).length === 4 && (await p.$$('#rband-CT span')).length === 5);
    await p.fill('#rf-kA', '0,012'); await p.press('#rf-kA', 'Enter');
    pruefe(n + 'kA 0,012 W/K: sehr gute Isolierflasche, Schieber logarithmisch', (await p.textContent('#rbl-kA')) === 'sehr gute Isolierflasche' && Math.abs(Number(await p.$eval('#rr-kA', e => e.value)) - 1000 * Math.log(1.2) / Math.log(100)) < 1.5);
    await setze(p, 'kA', 1000);
    pruefe(n + 'kA-Schieber ganz rechts: 1 W/K, offene Tasse', (await p.$eval('#rf-kA', e => e.value)) === '1,0000' && (await p.textContent('#rbl-kA')).includes('offene Tasse'));
    pruefe(n + 'Regler mit Vergleich stehen unten nebeneinander', await p.evaluate(() => {
      const a = document.querySelector('[data-r=kA]').getBoundingClientRect(), b = document.querySelector('[data-r=CT]').getBoundingClientRect(), t = document.querySelector('[data-r=thU]').getBoundingClientRect();
      return a.top >= t.bottom - 1 && (innerWidth < 700 ? b.top >= a.bottom - 1 : Math.abs(a.top - b.top) < 2);
    }));
    await standard(p);
    await setze(p, 'VK_ml', 300);
    const dVK = zahlen(await kern())[2];
    pruefe(n + 'Kaffeemenge 300 ml: Unterschied kleiner als bei 200 ml', dVK > 0 && dVK < 6.69, String(dVK));
    await standard(p);
    await p.click('#sprache');
    pruefe(n + 'Englisch: Kasten und Knopf', (await kern()).includes('43.01') && (await kern()).includes('milk at the start') && (await p.textContent('#abspielen')) === 'Play');
    await p.click('#sprache');
    await p.addScriptTag({ content: AXE });
    const ax = await p.evaluate(async () => (await axe.run(document, { runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'] } })).violations.map(x => x.id + ' (' + x.nodes.length + ')'));
    pruefe(n + 'axe-core ohne Verstöße', ax.length === 0, ax.join(', '));
    pruefe(n + 'keine Fehler, keine Netzanfragen', fehler.length === 0 && anfragen.length === 0, fehler.concat(anfragen).join('; '));
    await ctx.close();
  }
  const ctx = await b.newContext();
  const p = await ctx.newPage();
  await p.goto(DATEI);
  pruefe('CSP: Seite läuft mit eigener CSP', (await p.textContent('#kern')).includes('43,01'));
  await b.close();
  let ok = 0;
  for (const [name, gut, info] of erg) { console.log((gut ? 'bestanden   ' : 'FEHLER      ') + name + (gut || !info ? '' : '  [' + info + ']')); ok += gut; }
  console.log('\n' + ok + ' von ' + erg.length + ' bestanden');
  process.exit(ok === erg.length ? 0 : 1);
})();
