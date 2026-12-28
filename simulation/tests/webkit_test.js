// Die schlanke Seite in WebKit, dem Unterbau von Safari (WebKitGTK über WebDriver): Bewegungen, Zahlenfelder, Zahlen, Anordnung.
// Ersetzt keinen Test am iPhone (kein Touch, keine Bildschirmtastatur), findet aber Unterschiede zu Chromium.
// Voraussetzung einmalig: apt-get install -y --no-install-recommends webkit2gtk-driver libwebkit2gtk-4.1-0 xvfb
// Aufruf: node simulation/tests/webkit_test.js [DATEI]
const http = require('http');
const fs = require('fs');
const path = require('path');
const { spawn } = require('child_process');

const DATEI = process.argv[2] || path.join(__dirname, '../minimal/Kaffee_Simulation_schlank.html');
const PORT = 4460 + (process.pid % 200);
const erg = [];
const pruefe = (name, ok, info) => erg.push([name, !!ok, info === undefined ? '' : JSON.stringify(info)]);
const warte = ms => new Promise(r => setTimeout(r, ms));

function ruf(art, pfad, daten) {
  return new Promise((gut, schlecht) => {
    const r = http.request({ host: '127.0.0.1', port: PORT, path: pfad, method: art, headers: { 'content-type': 'application/json' } }, a => {
      let s = ''; a.on('data', x => { s += x; });
      a.on('end', () => { const v = JSON.parse(s).value; if (v && v.error) schlecht(new Error(v.error + ': ' + String(v.message).slice(0, 200))); else gut(v); });
    });
    r.on('error', schlecht); if (daten) r.write(JSON.stringify(daten)); r.end();
  });
}

(async () => {
  const srv = http.createServer((q, r) => { r.writeHead(200, { 'content-type': 'text/html; charset=utf-8' }); r.end(fs.readFileSync(DATEI)); }).listen(0);
  const treiber = spawn('xvfb-run', ['-a', '-s', '-screen 0 1600x1200x24', 'WebKitWebDriver', '--port=' + PORT], { env: { ...process.env, LIBGL_ALWAYS_SOFTWARE: '1', NO_AT_BRIDGE: '1' }, stdio: 'ignore', detached: true });
  let S = '';
  try {
    for (let i = 0; i < 40; i++) { try { await ruf('GET', '/status'); break; } catch (e) { await warte(150); } }
    const s = await ruf('POST', '/session', { capabilities: { alwaysMatch: { 'webkitgtk:browserOptions': { binary: '/usr/lib/x86_64-linux-gnu/webkit2gtk-4.1/MiniBrowser', args: ['--automation'] } } } });
    S = '/session/' + s.sessionId;
    const js = (f, ...a) => ruf('POST', S + '/execute/sync', { script: 'return (' + f + ').apply(null, arguments);', args: a });
    const klick = async q => ruf('POST', S + '/element/' + Object.values(await ruf('POST', S + '/element', { using: 'css selector', value: q }))[0] + '/click', {});
    const taste = t => ruf('POST', S + '/actions', { actions: [{ type: 'key', id: 'k', actions: [...t].flatMap(c => [{ type: 'keyDown', value: c }, { type: 'keyUp', value: c }]) }] });
    const fenster = async (b, h) => { await ruf('POST', S + '/window/rect', { width: b, height: h + 38 }); await warte(300); };      // 38 px: Leiste des MiniBrowsers
    const text = id => js(i => document.getElementById(i).textContent, id), feld = id => js(i => document.getElementById('rf-' + i).value, id);

    await fenster(1366, 768);
    await ruf('POST', S + '/url', { url: 'http://127.0.0.1:' + srv.address().port + '/' }); await warte(500);
    await js(() => { window.__fehler = []; addEventListener('error', e => window.__fehler.push(e.message)); });
    const kern = await text('kern'); pruefe('Werte des Blatts', ['43,01', '36,31', '6,69'].every(z => kern.includes(z)), kern);
    for (const [b, h] of [[1366, 768], [1280, 720]]) {
      await fenster(b, h);
      const l = await js(() => ({ innen: innerWidth + ' × ' + innerHeight, unten: Math.round(document.getElementById('regler-vergleich').getBoundingClientRect().bottom), hoehe: innerHeight, knoepfe: [...document.querySelectorAll('.knoepfe .knopf')].map(k => Math.round(k.getBoundingClientRect().top)) }));
      pruefe(b + ' × ' + h + ': alle Regler ohne Bildlauf, beide Knöpfe in einer Zeile', l.unten <= l.hoehe && l.knoepfe[0] === l.knoepfe[1], l);
    }
    // Bewegung in der Mitte anhalten und die Zwischenlage lesen (unabhängig davon, wie viele Bilder der Rechner schafft)
    const mitten = (wahl, los, lies) => js((wahl, los, lies) => {
      const el = document.querySelector(wahl), wert = () => (lies === 'clip' ? getComputedStyle(el).clipPath : Math.round(el.getBoundingClientRect().left)), vorher = wert();
      if (los === 'sprache') document.getElementById('sprache').click(); else { const e = document.getElementById('rr-kA'); e.value = 300; e.dispatchEvent(new Event('input')); }
      const l = document.getAnimations().filter(a => a.effect.target === el); l.forEach(a => { a.pause(); a.currentTime = 60; });
      const mitte = wert(); l.forEach(a => a.finish()); return { n: l.length, vorher, mitte, nachher: wert() };
    }, wahl, los, lies);
    const strich = await mitten('.sp-text i', 'sprache', 'clip');
    pruefe('Sprachknopf: Strich gleitet zur anderen Sprache', strich.n > 0 && strich.mitte !== strich.vorher && strich.mitte !== strich.nachher && /71\.43%\)$/.test(strich.nachher), strich);
    pruefe('Englisch mit Punkt', (await text('kern')).includes('43.01')); await klick('#sprache');
    const band = await mitten('#rband-kA i', 'band', 'links');
    pruefe('Band: Marke gleitet, Name stimmt', band.n > 0 && band.mitte < band.vorher && band.mitte > band.nachher && (await text('rbl-kA')) === 'Isolierflasche, Thermobecher', band); await klick('#knopf-blatt');
    await klick('#abspielen'); await warte(1500);
    const a = await js(() => { const k = document.getElementById('abspielen'); return { t: document.getElementById('kern-zeit').textContent, p: parseFloat(k.style.getPropertyValue('--p')), text: k.textContent, oben: getComputedStyle(k, '::after').content, schleier: document.querySelectorAll('#dia .zukunft').length }; });
    pruefe('Abspielen: Füllung folgt der Zeit', Math.abs(a.p - 100 * parseFloat(a.t.replace(/[^\d,]/g, '').replace(',', '.')) / 45) < 0.4 && a.text === 'Anhalten' && a.oben === '"Anhalten"' && a.schleier === 1, a);
    await klick('#abspielen'); const t1 = await text('kern-zeit'); await warte(200);
    pruefe('Anhalten: Zeit bleibt stehen', t1 === await text('kern-zeit'), t1); await klick('#knopf-blatt');
    for (const [id, v] of [['thM', '63,2'], ['QW', '5,98'], ['t', '17,4'], ['kA', '0,0997']]) {
      await klick('#rf-' + id);
      const alles = await js(i => { const f = document.getElementById('rf-' + i); return f.selectionStart === 0 && f.selectionEnd === f.value.length; }, id);
      await taste(v + '\uE007'); const nachEnter = await feld(id); await klick('#kern');
      pruefe('Feld ' + id + ': Anklicken markiert, „' + v + '“ bleibt', alles && nachEnter === v && (await feld(id)) === v, [alles, nachEnter, await feld(id)]);
    }
    await klick('#knopf-blatt'); await klick('#rf-thM'); await klick('#kern'); await klick('#rf-thM'); await taste('63,2\uE007');
    pruefe('Feld zweimal betreten, dann 63,2 tippen: Differenz 0,00 K', (await feld('thM')) === '63,2' && (await text('wd')) === '0,00 K', [await feld('thM'), await text('wd')]);
    await js(() => { document.getElementById('rr-kA').focus(); }); await taste('\uE011' + '\uE014'.repeat(40));
    pruefe('kA-Schieber läuft mit den Pfeiltasten', Number((await feld('kA')).replace(',', '.')) > 0.0115, await feld('kA'));
    await klick('#knopf-blatt'); await fenster(500, 900);
    pruefe('500 px: kein Querscrollen', await js(() => document.documentElement.scrollWidth <= innerWidth));
    pruefe('keine Skriptfehler', (await js(() => window.__fehler)).length === 0, await js(() => window.__fehler));
  } catch (e) { pruefe('Abbruch', false, e.message); }
  try { if (S) await ruf('DELETE', S); } catch (e) { /* schon beendet */ }
  try { process.kill(-treiber.pid); } catch (e) { /* schon beendet */ }
  srv.close();
  let ok = 0;
  for (const [name, gut, info] of erg) { console.log((gut ? 'bestanden   ' : 'FEHLER      ') + name + (gut || !info ? '' : '  [' + info + ']')); ok += gut; }
  console.log('\n' + ok + ' von ' + erg.length + ' bestanden');
  process.exit(ok === erg.length ? 0 : 1);
})();
