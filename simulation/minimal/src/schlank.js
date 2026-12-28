// Schlanke Kaffee-Simulation (Aufträge der TL vom 11.11.2026): Kasten mit den Werten zum angezeigten Zeitpunkt, Diagramm,
// Säulen der an den Raum abgegebenen Wärme, „Abspielen“ und Regler im Stil der Hauptseite. Keine Fragen, keine Aufträge.
// Bausteine mit „// aus oberflaeche.js“ setzt bauen_minimal.py unverändert aus simulation/site/src/oberflaeche.js ein.
// Gegenüber der Hauptseite: Zeit t bis 180 min unabhängig von der Zugabe (Zugabe höchstens t), Tasse 2 kühlt nach der Milch
// weiter ab, dazu Kaffeemenge und Wärmekapazität der Tasse. Bei C_T = 0 und t = t_Z rechnet die Seite genau wie die Hauptseite.
// Bewegung (Auftrag der TL vom 28.12.2026): Fortschritt im Knopf „Abspielen“, gleitende Marke im Band der Vergleiche, Strich im
// Sprachknopf. Gründe und Maße: simulation/AENDERUNG_2026-12-28.md.
(function () {
  "use strict";
  const SVGNS = "http://www.w3.org/2000/svg";
  const $ = id => document.getElementById(id);
  const KA_BLATT = kABlatt();
  const REGLER = [
    { id: "t", t: "schlank_r_t", einheit: "min", min: 1, max: 180, schritt: 1, stellen: 0, marken: [1, 45, 90, 135, 180] },
    { id: "tZ", t: "r_tZ", einheit: "min", min: 1, max: 180, schritt: 1, stellen: 0, marken: [1, 45, 90, 135, 180] },
    { id: "thM", t: "r_thM", einheit: "°C", min: 2, max: 95, schritt: 0.5, stellen: 1, marken: [2, 25, 50, 75, 95] },
    { id: "VM_ml", t: "r_VM", einheit: "ml", min: 10, max: 200, schritt: 5, stellen: 0, marken: [10, 50, 100, 150, 200] },
    { id: "thK0", t: "r_thK0", einheit: "°C", min: 60, max: 95, schritt: 0.5, stellen: 1, marken: [60, 70, 80, 95] },
    { id: "VK_ml", t: "schlank_r_VK", einheit: "ml", min: 50, max: 400, schritt: 10, stellen: 0, marken: [100, 200, 300, 400] },
    { id: "thU", t: "r_thU", einheit: "°C", min: 10, max: 30, schritt: 0.5, stellen: 1, marken: [10, 20, 30] },
    { id: "QW", t: "schlank_r_QW", einheit: "W", min: 0, max: 35, schritt: 0.5, stellen: 1, marken: [0, 10, 20, 35] },
    { id: "kA", t: "r_kA", einheit: "W/K", min: 0.01, max: 1, schritt: 0.05, stellen: 4, marken: [0.01, 0.03, 0.1, 0.3, 1], log: true, vergleich: true },
    { id: "CT", t: "schlank_r_CT", einheit: "J/K", min: 0, max: 600, schritt: 5, stellen: 0, marken: [0, 150, 300, 450, 600], vergleich: true }
  ];
  // Alltagsvergleiche je Bereich (ab Untergrenze), belegt in minimal/QUELLEN_Vergleichswerte.md, geprüft mit minimal/vergleichswerte.py.
  // kA gilt für etwa 200 bis 400 ml mit Deckel; „offene Tasse“ ist nur ein grober Ersatz, weil das Modell keine Verdunstung kennt.
  const VERGLEICH = {
    kA: [
      [0.01, "vgl_kA_1"], [0.02, "vgl_kA_2"], [0.06, "vgl_kA_3"], [0.12, "vgl_kA_4"], [0.4, "vgl_kA_5"]
    ],
    CT: [
      [0, "vgl_CT_0"], [1, "vgl_CT_1"], [50, "vgl_CT_2"], [110, "vgl_CT_3"], [200, "vgl_CT_4"], [350, "vgl_CT_5"]
    ]
  };
  function bereichNr(r, v) { let n = -1; (VERGLEICH[r.id] || []).forEach(([g], i) => { if (v >= g - 1e-9) n = i; }); return n; }
  function vergleich(r, v) { const n = bereichNr(r, v); return n < 0 ? "" : T(VERGLEICH[r.id][n][1]); }
  // Spanne eines Bereichs als Text, zum Beispiel „0,12 bis 0,4 W/K“, „bis 50 J/K“, „ab 350 J/K“
  function spanne(r, n) {
    const b = VERGLEICH[r.id], von = b[n][0], bis = n + 1 < b.length ? b[n + 1][0] : null, z = x => (r.log && x < 1 ? zahl(x, 2).replace(/(,\d)0$/, "$1") : zahl(x, 0));
    if (bis === null) return T("schlank_ab") + " " + z(von) + " " + r.einheit;
    if (von === 1 && r.id === "CT") return T("schlank_bis") + " " + z(bis) + " " + r.einheit;
    if (von === 0 && bis === 1) return "0 " + r.einheit;
    return z(von) + " " + T("schlank_bis") + " " + z(bis) + " " + r.einheit;
  }
  const lage = (r, v, max) => (r.log ? zuLog(r, v) / 10 : 100 * (v - r.min) / (max - r.min));   // Lage auf der Skala in %
  // Logarithmischer Regler (kA): Schieber 0 bis 1000, Wert min · (max/min)^(s/1000); − und + ändern um 5 %
  const zuLog = (r, v) => 1000 * Math.log(v / r.min) / Math.log(r.max / r.min);
  const ausLog = (r, s) => r.min * Math.pow(r.max / r.min, s / 1000);
  const runde = (r, v) => Number(v.toFixed(r.stellen));
  // Zahl im Feld: getippte Zwischenwerte (5,98 W oder 17,4 min) mit bis zu zwei Stellen mehr. Stünde dort der gerundete Wert,
  // würde die Seite beim Verlassen des Felds mit ihm weiterrechnen. kA zeigt immer vier Stellen wie das Blatt.
  function feldText(r, v) {
    let n = r.stellen;
    while (!r.log && n < r.stellen + 2 && Math.abs(Number(v.toFixed(n)) - v) > 1e-9) n++;
    return zahl(v, n);
  }
  const blatt = () => ({ t: STANDARD.tZ, tZ: STANDARD.tZ, thM: STANDARD.thM, VM_ml: STANDARD.VM_ml, thK0: STANDARD.thK0, VK_ml: STANDARD.VK_ml, QW: 0,
                         thU: STANDARD.thU, kA: KA_BLATT, CT: 0 });
  // Zustand in der Form, die die übernommenen Bausteine erwarten (Säulen mit Zahlen)
  const S = { z: 2, e: blatt(), warumFest: true };
  let L = new URLSearchParams(location.search).get("lang") === "en" ? "en" : "de";
  let tJetzt = S.e.t;      // angezeigter Zeitpunkt in min (0 bis t); beim Abspielen läuft er von 0 bis t
  let lauf = 0;            // laufende Wiedergabe (requestAnimationFrame), 0 = keine
  let wunsch = { tZ: S.e.tZ, QW: S.e.QW }, gezeigt = Object.assign({}, wunsch);      // selbst gewählt und angezeigt; beide hängen von anderen Reglern ab
  let D = null;            // Maßstab und bewegliche Teile des gezeichneten Diagramms
  const ruhig = () => !!window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  // Beschriftung eines Knopfs mit Füllung: data-text steht noch einmal weiß auf der Füllung (CSS ::after), vorgelesen wird aria-label
  function beschrifte(k, text) { if (k.dataset.text !== text) { k.textContent = k.dataset.text = text; k.setAttribute("aria-label", text); } }

  //@@BAUSTEINE@@

  // ------------------------------------------------------------ Rechnung
  // Rechenkern der Hauptseite (rechne aus modell.js) für Stoffwerte und kA; dazu die Tasse mit Wärmekapazität C_T, immer so
  // warm wie ihr Inhalt (wie kaffee_modell.zwei_tassen), und die Abkühlung von Tasse 2 nach der Zugabe. Zeiten in min.
  function modell(e) {
    const p = Object.assign({}, P, { V_K: e.VK_ml * 1e-6, V_M: e.VM_ml * 1e-6, th_K0: e.thK0, th_M: e.thM, th_U: e.thU, t_end: e.tZ * 60.0 });
    p.th_mess = e.thU + (e.thK0 - e.thU) * Math.exp(-e.kA * p.t_mess / (p.rho_K * p.V_K * p.cp_K));   // gleichwertiger Messwert für dieses kA
    const r = rechne(p), u = e.thU;
    const CK = r.C_K + e.CT, CG = r.C_G + e.CT, aK = r.kA / CK, aG = r.kA / CG;
    const th10 = (CK * e.thK0 + r.C_M * e.thM) / CG;
    // Tassenwärmer: gleicher Wärmestrom Q_W in beide Tassen; die Temperatur strebt gegen u + Q_W/kA statt gegen u
    const inf = u + e.QW / r.kA;
    const thK = t => inf + (e.thK0 - inf) * Math.exp(-aK * t * 60);
    const th2K = thK(e.tZ), th2Z = (CK * th2K + r.C_M * e.thM) / CG;
    const th1 = t => inf + (th10 - inf) * Math.exp(-aG * t * 60);
    const th2 = t => (t < e.tZ ? thK(t) : inf + (th2Z - inf) * Math.exp(-aG * (t - e.tZ) * 60));
    // an den Raum abgegebene Wärme = zugeführte Wärme des Wärmers + Abnahme der inneren Energie
    const Q1 = t => e.QW * t * 60 + CG * (th10 - th1(t));
    const Q2 = t => e.QW * t * 60 + (t < e.tZ ? CK * (e.thK0 - thK(t)) : CK * (e.thK0 - th2K) + CG * (th2Z - th2(t)));
    return { kA: r.kA, CK: CK, CG: CG, th10: th10, th2K: th2K, th2Z: th2Z, thK: thK, th1: th1, th2: th2, Q1: Q1, Q2: Q2 };
  }

  // ------------------------------------------------------------ Regler (Aufbau wie reglerBauen der Hauptseite, dazu Logarithmus und Vergleich)
  // Zugabe höchstens bis t; der Tassenwärmer höchstens so stark, dass der Kaffee nicht über 95 °C gehalten wird (u + Q_W/kA ≤ 95 °C)
  function obergrenze(r) {
    if (r.id === "tZ") return S.e.t;
    if (r.id === "QW") return Math.max(0, Math.min(r.max, Math.floor(S.e.kA * (95 - S.e.thU) / r.schritt + 1e-9) * r.schritt));
    return r.max;
  }
  function reglerBauen() {
    for (const r of REGLER) {
      const d = document.createElement("div");
      d.className = "regler" + (r.vergleich && DESIGN === "1" ? " mit-etikett" : ""); d.dataset.r = r.id;
      d.innerHTML = '<p class="name" id="rn-' + r.id + '"></p>' +
        (r.vergleich && DESIGN === "1" ? '<p class="vergleich" id="rv-' + r.id + '" aria-hidden="true"></p><span class="umbruch"></span>' : "") +
        '<button type="button" class="pm" id="rminus-' + r.id + '">−</button>' +
        '<div class="lineal"><input type="range" autocomplete="off" id="rr-' + r.id + '" aria-labelledby="rn-' + r.id + '"' + (r.vergleich && DESIGN === "2" ? ' aria-describedby="rbx-' + r.id + '"' : "") + '>' +
        '<div class="skala" aria-hidden="true" id="rs-' + r.id + '"></div>' +
        (r.vergleich && DESIGN === "3" ? '<div class="band" aria-hidden="true" id="rband-' + r.id + '"><i></i></div><p class="band-text" aria-hidden="true" id="rbl-' + r.id + '"><span></span></p>' : "") + '</div>' +
        '<button type="button" class="pm" id="rplus-' + r.id + '">+</button>' +
        '<input class="feld" id="rf-' + r.id + '" inputmode="decimal" autocomplete="off">' +
        (r.vergleich && DESIGN === "2" ? '<div class="bereich" id="rb-' + r.id + '"><p class="bereich-kopf"><b id="rbt-' + r.id + '"></b><span class="zahl" id="rbz-' + r.id + '"></span></p><p class="bereich-text" id="rbx-' + r.id + '"></p></div>' : "") +
        '<p class="hinweis" id="rh-' + r.id + '"></p><p class="meldung" id="rm-' + r.id + '" role="alert"></p>';
      $(r.vergleich ? "regler-vergleich" : "regler-sichtbar").appendChild(d);
      const ein = $("rr-" + r.id), feld = $("rf-" + r.id);
      if (r.log) { ein.min = 0; ein.max = 1000; ein.step = 1; } else { ein.min = r.min; ein.step = r.schritt; }
      ein.addEventListener("input", () => setze(r, r.log ? runde(r, ausLog(r, Number(ein.value))) : Number(ein.value), false));
      ein.addEventListener("change", () => ansage());
      // Wer mit dem Finger über einen Schieber scrollt, verstellt ihn, bevor der Browser das Scrollen erkennt (pointercancel).
      // Dann alles zurückstellen: den Wert, die gemerkten Wünsche und beim Abspielen auch die Stelle
      let vorher = null;
      ein.addEventListener("pointerdown", () => {
        if (document.activeElement && document.activeElement.classList.contains("feld")) document.activeElement.blur();      // getippte, noch offene Zahl zuerst übernehmen
        vorher = { wert: S.e[r.id], wunsch: Object.assign({}, wunsch), t: tJetzt, lief: lauf > 0 };
      });
      ein.addEventListener("pointercancel", () => {
        const a = vorher;
        vorher = null;
        if (!a || a.wert === S.e[r.id]) return;
        setze(r, a.wert, false);
        wunsch = a.wunsch; aktualisiere();
        if (a.t < S.e.t) { tJetzt = a.t; if (a.lief) abspielen(); else { knopfZeigen(); zeigen(); } }
      });
      const schritt = (v, vz) => r.log ? runde(r, v * Math.pow(1.05, vz)) : v + vz * r.schritt;
      for (const [k, vz] of [[$("rminus-" + r.id), -1], [$("rplus-" + r.id), 1]]) k.addEventListener("click", () => {
        if (k.getAttribute("aria-disabled") !== "true") setze(r, schritt(S.e[r.id], vz), true);
      });
      let frisch = false;                    // Feld gerade betreten oder Eingabe gerade übernommen
      const ausFeld = () => {
        const x = liesZahl(feld.value);
        if (isNaN(x) || x < r.min || x > obergrenze(r)) {
          feld.setAttribute("aria-invalid", "true");
          $("rm-" + r.id).textContent = F("r_falsch", { min: zahl(r.min, r.stellen > 1 ? 2 : r.stellen), max: r.log ? zahl(r.max, 2) : feldText(r, obergrenze(r)) });
          return;
        }
        feld.removeAttribute("aria-invalid"); $("rm-" + r.id).textContent = "";
        frisch = true;
        if (r.id in wunsch) wunsch[r.id] = x;      // auch wenn genau der gerade angezeigte, begrenzte Wert getippt wurde
        setze(r, x, true);
      };
      feld.addEventListener("change", ausFeld);
      // Das erste Antippen markiert den alten Wert, Tippen ersetzt ihn; ein zweites setzt die Schreibmarke. Ohne Zeitgeber:
      // Ein verspätetes Markieren träfe sonst schon getippte Ziffern („63,2“ würde zu „3,2“).
      feld.addEventListener("focus", () => { frisch = true; });
      feld.addEventListener("input", () => { frisch = false; });
      let x0 = 0;
      feld.addEventListener("pointerdown", ev => { x0 = ev.clientX; });
      feld.addEventListener("click", ev => {
        if (frisch && Math.abs(ev.clientX - x0) < 4) {      // wer mit der Maus selbst etwas markiert hat, behält es
          feld.setSelectionRange(0, 0);                      // erst aufheben: Chromium hält eine gemerkte Markierung sonst für noch gültig
          feld.select();
        }
        frisch = false;
      });
      feld.addEventListener("keydown", ev => { if (ev.key === "Enter") { ev.preventDefault(); ausFeld(); } });
      if (r.vergleich && DESIGN === "3") for (let n = 1; n < VERGLEICH[r.id].length; n++) {      // Grenzen der Bereiche, bleiben stehen
        const s = document.createElement("span");
        s.style.left = bandVon(r, n).toFixed(2) + "%";
        $("rband-" + r.id).appendChild(s);
      }
    }
  }
  // Band der Vergleiche: Lage der Bereiche in %. Es gibt nur eine Marke, sie gleitet zum aktiven Bereich (Stil in schlank.css);
  // der Name darunter wechselt sofort. Bei C_T = 0 ist der Bereich schmaler als ein Bildpunkt, dort hält min-width sie sichtbar.
  const bandVon = (r, n) => lage(r, Math.max(VERGLEICH[r.id][n][0], r.min), r.max);
  const bandBis = (r, n) => (n + 1 < VERGLEICH[r.id].length ? lage(r, VERGLEICH[r.id][n + 1][0], r.max) : 100);
  function bandZeigen(r, nr, titel) {
    const von = bandVon(r, nr), bis = bandBis(r, nr), mitte = (von + bis) / 2, marke = $("rband-" + r.id).firstChild, name = $("rbl-" + r.id).firstChild;
    marke.style.left = von.toFixed(2) + "%"; marke.style.width = (bis - von).toFixed(2) + "%";
    name.textContent = titel;
    name.className = mitte < 22 ? "links" : (mitte > 78 ? "rechts" : "");
    name.style.left = (mitte < 22 ? von : mitte > 78 ? bis : mitte).toFixed(2) + "%";
  }
  function reglerAnzeigen() {
    for (const r of REGLER) {
      const ein = $("rr-" + r.id), max = obergrenze(r), v = S.e[r.id], vg = vergleich(r, v);
      if (!r.log) { ein.max = max; ein.value = v; }
      else if (runde(r, ausLog(r, Number(ein.value))) !== v) ein.value = zuLog(r, v);      // sonst stehen lassen: Ein Schritt der Pfeiltasten ist bei kleinem kA feiner als vier Stellen
      ein.setAttribute("aria-valuetext", feldText(r, v) + " " + r.einheit + (vg ? ", " + vg : ""));
      if (r.vergleich) {
        const nr = bereichNr(r, v), titel = vg.replace(/^≈ /, "");
        if (DESIGN === "1") $("rv-" + r.id).textContent = vg;
        if (DESIGN === "2") {
          $("rbt-" + r.id).textContent = titel;
          $("rbz-" + r.id).textContent = spanne(r, nr);
          $("rbx-" + r.id).textContent = T(VERGLEICH[r.id][nr][1] + "_text");
        }
        if (DESIGN === "3") bandZeigen(r, nr, titel);
      }
      const feld = $("rf-" + r.id);
      if (document.activeElement !== feld || feld.getAttribute("aria-invalid") !== "true") {
        feld.value = feldText(r, v);
        feld.removeAttribute("aria-invalid"); $("rm-" + r.id).textContent = "";
      }
      let marken = r.marken.filter(m => m <= max);
      const mitGrenze = r.id === "tZ" || r.id === "QW";
      if (mitGrenze && max - marken[marken.length - 1] > (max - r.min) * 0.12) marken.push(max);
      else if (mitGrenze && marken[marken.length - 1] < max) marken[marken.length - 1] = max;
      const sk = $("rs-" + r.id);
      sk.textContent = "";
      if (max > r.min) for (const m of marken) {
        const sp = document.createElement("span");
        sp.textContent = zahl(m, r.id === "kA" ? (m < 0.1 ? 2 : (m < 1 ? 1 : 0)) : (mitGrenze && m % 1 ? 1 : 0));
        sp.style.left = (r.log ? zuLog(r, m) / 10 : 100 * (m - r.min) / (max - r.min)).toFixed(2) + "%";
        sk.appendChild(sp);
      }
      $("rminus-" + r.id).setAttribute("aria-disabled", v <= r.min);      // nicht disabled, sonst geht der Fokus am Anschlag verloren
      $("rplus-" + r.id).setAttribute("aria-disabled", v >= max);
    }
  }

  // ------------------------------------------------------------ Diagramm (Aufbau und Zeichen wie zeichne der Hauptseite)
  function diagrammHoehe(W) {
    if (window.innerWidth < 1024) return Math.round(Math.min(360, W * (W < 500 ? 0.82 : 0.68)));
    return Math.round(Math.max(window.innerHeight < 700 ? 200 : 240, Math.min(W * 0.45, window.innerHeight - 430)));   // niedrige Fenster: Diagramm etwas flacher
  }
  function zeichne(m) {
    const e = S.e, tE = e.t, svg = $("dia");
    const W = Math.max(260, Math.round(svg.getBoundingClientRect().width || 600));
    const H = diagrammHoehe(W);
    svg.setAttribute("viewBox", "0 0 " + W + " " + H);
    svg.setAttribute("height", H);
    svg.textContent = "";
    const fs = W >= 600 ? 13 : 12, dick = W >= 600 ? 3 : 2.5;
    const xmax = Math.max(60, Math.ceil(tE / 10) * 10);
    // Grenzen aus allen Werten, die gezeichnet werden (Befund A-01). Die Kurven nähern sich ihrem Ziel ohne Umkehr,
    // Extremwerte liegen also an den Enden der Stücke: Start, Zugabe, t.
    const werte = [e.thK0, m.th10, m.th1(tE), m.th2K, m.th2Z, m.th2(tE)];
    const ymax = Math.max(90, Math.ceil((Math.max(...werte) + 3) / 10) * 10);
    const ymin = Math.min(10, Math.floor((e.thU - 5) / 10) * 10, Math.floor((Math.min(...werte) - 2) / 10) * 10);
    const Lr = 46, R = 24, Tr = 12, B = 38, P = 12;
    const X = t => Lr + P + (W - Lr - P - R) * t / xmax, Y = v => Tr + (H - Tr - B) * (ymax - v) / (ymax - ymin);
    const fein = xmax <= 90 ? 5 : 10, grob = xmax <= 90 ? 10 : 30;
    for (let t = 0; t <= xmax + 1e-9; t += fein) svg.appendChild(el("line", { x1: X(t), x2: X(t), y1: Y(ymax), y2: Y(ymin), class: t % grob ? "gitter" : "gitter-haupt" }));
    for (let v = ymin; v <= ymax; v += 5) svg.appendChild(el("line", { x1: Lr, x2: X(xmax), y1: Y(v), y2: Y(v), class: v % 10 ? "gitter" : "gitter-haupt" }));
    svg.appendChild(el("line", { x1: Lr, x2: X(xmax), y1: Y(ymin), y2: Y(ymin), class: "achse" }));
    svg.appendChild(el("line", { x1: Lr, x2: Lr, y1: Y(ymin), y2: Y(ymax), class: "achse" }));
    for (let t = 0; t <= xmax; t += grob) svg.appendChild(el("text", { x: X(t), y: Y(ymin) + 15, "text-anchor": "middle", "font-size": fs, class: "ax" }, String(t)));
    for (let v = ymin; v <= ymax; v += 20) svg.appendChild(el("text", { x: Lr - 6, y: Y(v) + 4, "text-anchor": "end", "font-size": fs, class: "ax" }, String(v)));
    svg.appendChild(el("text", { x: (X(0) + X(xmax)) / 2, y: H - 5, "text-anchor": "middle", "font-size": fs, class: "beschr" }, T("dia_zeit")));
    const ym = (Y(ymin) + Y(ymax)) / 2;
    svg.appendChild(el("text", { x: 12, y: ym, "text-anchor": "middle", "font-size": fs, class: "beschr", transform: "rotate(-90 12 " + ym + ")" }, T("dia_temp")));
    svg.appendChild(el("line", { x1: Lr, x2: X(xmax), y1: Y(e.thU), y2: Y(e.thU), class: "raum" }));
    // Kurven (beide durchgezogen, Tasse 1 hellbraun, Tasse 2 dunkelbraun): Tasse 1 bis t; Tasse 2 als schwarzer Kaffee bis zur Zugabe, danach mit Milch bis t
    const linie = (f, von, bis) => { const p = []; for (let i = 0; i <= 160; i++) { const t = von + (bis - von) * i / 160; p.push(X(t).toFixed(1) + "," + Y(f(t)).toFixed(1)); } return p.join(" "); };
    svg.appendChild(el("polyline", { points: linie(m.th1, 0, tE), class: "kurve k1", "stroke-width": dick }));
    svg.appendChild(el("polyline", { points: linie(m.thK, 0, e.tZ), class: "kurve k2", "stroke-width": dick }));
    if (tE > e.tZ) svg.appendChild(el("polyline", { points: linie(m.th2, e.tZ, tE), class: "kurve k2", "stroke-width": dick }));
    // Sprung durch die Milch (wie Hauptseite); liegt die Zugabe am Ende, endet die Spitze von Tasse 2 am Rand ihres Endpunkts
    const abf = [[0, e.thK0, m.th10, "k1", 0], [e.tZ, m.th2K, m.th2Z, "k2", e.tZ >= tE ? 6 : 0]].map(([t, o, u, k, l]) => {
      const r = Y(u) >= Y(o) ? 1 : -1, x = X(t), y1 = Y(o), y2 = Y(u) - r * l, lang = r * (y2 - y1);
      return { t: t, x: x, y1: y1, y2: y2, r: r, k: k, sp: Math.min(W >= 600 ? 9 : 7, lang / 2), ok: lang > 2 };
    });
    for (const a of abf) if (a.ok) svg.appendChild(el("line", { x1: a.x, x2: a.x, y1: a.y1, y2: a.y2 - a.r * a.sp, class: "abfall " + a.k, "stroke-width": dick }));
    svg.appendChild(el("circle", { cx: X(tE), cy: Y(m.th1(tE)), r: 4.5, class: "ende k1" }));
    svg.appendChild(el("circle", { cx: X(tE), cy: Y(m.th2(tE)), r: 4.5, class: "ende k2" }));
    // Beschriftung: Jeder Text hat einen gewohnten Platz. Liegt dort eine Kurve, ein Sprung oder ein anderer Text, bekommt er den
    // nächsten freien Platz an seiner Kurve. punkte: alles Gezeichnete, belegt: schon gesetzte Texte.
    const punkte = [], belegt = [];
    const merke = (f, von, bis) => { const n = Math.ceil((X(bis) - X(von)) / 4) + 1; for (let i = 0; i <= n; i++) { const t = von + (bis - von) * i / n; punkte.push([X(t), Y(f(t))]); } };
    merke(m.th1, 0, tE); merke(m.thK, 0, e.tZ); if (tE > e.tZ) merke(m.th2, e.tZ, tE);
    for (const a of abf) if (a.ok) for (let y = Math.min(a.y1, a.y2); y <= Math.max(a.y1, a.y2); y += 4) punkte.push([a.x, y]);
    for (const f of [m.th1, m.th2]) for (const [dx, dy] of [[-5, 0], [5, 0], [0, -5], [0, 5]]) punkte.push([X(tE) + dx, Y(f(tE)) + dy]);
    const stoert = (x, y, w) => {
      const o = y - fs * 0.85, u = y + fs * 0.3;
      let n = x < Lr + 2 || x + w > W - 4 || o < 0 || u > Y(ymin) - 2 ? 1000 : 0;
      for (const [a, b] of punkte) if (a > x - 3 && a < x + w + 3 && b > o - 2 && b < u + 2) n++;
      for (const k of belegt) if (k.x < x + w + 5 && k.x + k.w > x - 5 && k.o < u + 1 && k.u > o - 1) n += k.x < x + w && k.x + k.w > x && k.o < u && k.u > o ? 100 : 3;      // übereinander oder nur sehr nah
      return n;
    };
    const setzeText = (txt, klasse, plaetze) => {      // plaetze(Breite) liefert Orte [x links, y Grundlinie], der gewohnte zuerst
      const n = svg.appendChild(el("text", { x: 0, y: 0, "font-size": fs, class: klasse }, txt)), w = n.getComputedTextLength();
      let best = null;
      for (const [x, y] of plaetze(w)) {
        const s = stoert(x, y, w), weit = best ? Math.abs(x - best.x0) + 2 * Math.abs(y - best.y0) : 0;
        if (!best) best = { s: s, x: x, y: y, weit: Infinity, x0: x, y0: y };
        else if (s < best.s || (s === best.s && weit < best.weit)) { best.s = s; best.x = x; best.y = y; best.weit = weit; }
        if (best.weit === Infinity && !best.s) break;      // gewohnter Platz ist frei
      }
      n.setAttribute("x", best.x.toFixed(1)); n.setAttribute("y", best.y.toFixed(1));
      belegt.push({ x: best.x, w: w, o: best.y - fs * 0.85, u: best.y + fs * 0.3 });
      return n;
    };
    for (const a of abf) {
      if (!a.ok) continue;
      const ecken = [[a.x - a.sp * 0.7, a.y2 - a.r * a.sp], [a.x + a.sp * 0.7, a.y2 - a.r * a.sp], [a.x, a.y2]];
      svg.appendChild(el("polygon", { points: ecken.map(q => q[0].toFixed(1) + "," + q[1].toFixed(1)).join(" "), class: "pfeil " + a.k }));
      if (a.r * (a.y2 - a.y1) > 2.2 * fs) setzeText(T("dia_milch"), "kbeschr " + a.k + "-text", w => {
        const x = Math.min(a.x + 8, W - 4 - w), orte = [[x, a.t === 0 || a.r < 0 ? (a.y1 + a.y2) / 2 + fs * 0.35 : a.y1 + fs * 1.1]];
        for (const q of [0.2, 0.35, 0.5, 0.65, 0.8, 0.95]) for (const l of a.t > 0 ? [x, a.x - 8 - w] : [x]) orte.push([l, a.y1 + (a.y2 - a.y1) * q + fs * 0.35]);
        return orte;
      });
    }
    setzeText(F("dia_raum", { th: zahl(e.thU, 1) }), "leise-text", w => [[X(xmax) - 2 - w, Y(e.thU) - 6], [X(xmax) - 2 - w, Y(e.thU) + fs + 3], [Lr + 6, Y(e.thU) - 6], [Lr + 6, Y(e.thU) + fs + 3]]);
    // Direktbeschriftung wie Hauptseite: Tasse 2 im ersten, Tasse 1 im zweiten Zeitfenster vor der Zugabe
    const tZs = e.tZ * 60, k1 = s => m.th1(s / 60), k2 = s => m.thK(s / 60);
    const abstand = s => Math.abs(k1(s) - k2(s));
    const Xinv = x => (x - Lr - P) / (W - Lr - P - R) * xmax * 60;
    const beste = (von, bis) => { let tb = tZs * von, ab = -1; for (let i = 0; i <= 24; i++) { const s = tZs * (von + (bis - von) * i / 24); if (abstand(s) > ab) { ab = abstand(s); tb = s; } } return tb; };
    const namen = [[2, 0.08, 0.45], [1, 0.5, 0.92]].map(([n, von, bis]) => {
      const k = n === 1 ? k1 : k2, anders = n === 1 ? k2 : k1, f = n === 1 ? m.th1 : m.th2;
      return setzeText(n === 1 ? T("dia_t1") : F("dia_t2", { t: zeitText(e.tZ) }), n === 1 ? "kbeschr k1-text" : "kbeschr k2-text", w => {
        const s = beste(von, bis), oben = k(s) >= anders(s), orte = [];
        if (oben) { const x = Math.max(Lr + 4, Math.min(X(s / 60), W - R - w, n === 1 ? X(e.tZ) - 8 - w : W)); orte.push([x, Y(k(Math.max(0, Xinv(x)))) - 10]); }
        else { const x = Math.min(W - R, n === 1 ? X(e.tZ) - 12 : W, Math.max(X(s / 60), Lr + w + 4)); orte.push([x - w, Y(k(Math.min(tZs, Math.max(0, Xinv(x))))) + 22]); }
        // weitere Plätze über und unter der ganzen Kurve, der Text liegt frei über oder unter ihrem höchsten oder tiefsten Punkt auf seiner Breite
        const links = Lr + 4, rechts = Math.min(W - R - w, X(tE) - w * 0.5);
        for (const auf of [true, false]) for (let i = 0; i <= 28; i++) {
          const x = links + (rechts - links) * i / 28, ys = [];
          for (let j = 0; j <= 8; j++) ys.push(Y(f(Math.min(tE, Math.max(0, Xinv(x + w * j / 8) / 60)))));
          orte.push([x, auf ? Math.min(...ys) - 8 : Math.max(...ys) + fs + 5]);
        }
        return orte;
      });
    });
    D = { X: X, Y: Y, oben: Y(ymax), unten: Y(ymin), rand: X(xmax) + R, namen: namen[0], teile: null };
    $("dia-beschreibung").textContent = F("schlank_dia_beschreibung", { a: zahl(e.thK0, 1), a1: zahl(m.th10, 1), tz: zeitText(e.tZ), b2: zahl(m.th2K, 1), m2: zahl(m.th2Z, 1),
      t: zeitText(tE), e1: zahl(m.th1(tE), 1), e2: zahl(m.th2(tE), 1), u: zahl(e.thU, 1),
      v1: T(m.th10 > e.thK0 ? "dia_hoch" : "dia_runter"), v2: T(m.th2Z > m.th2K ? "dia_hoch" : "dia_runter") });
  }
  // angezeigter Zeitpunkt beim Abspielen: Teil danach verdeckt, Linie und Punkte bei tJetzt. Je Bild ändern sich nur diese
  // vier Teile, das Diagramm selbst bleibt stehen (flüssig auch auf schwachen Handys).
  function jetztZeichnen(m) {
    if (tJetzt >= S.e.t - 1e-9) { if (D.teile) D.teile.forEach(x => x.remove()); D.teile = null; return; }
    if (!D.teile) {
      const h = { y1: D.unten, y2: D.oben };
      D.teile = [el("rect", { y: D.oben - 2, height: D.unten - D.oben + 2, class: "zukunft" }), el("line", { y1: h.y1, y2: h.y2, class: "jetzt" }),
                 el("circle", { r: 5, class: "punkt k1" }), el("circle", { r: 5, class: "punkt k2" })];
      D.teile.forEach(x => $("dia").insertBefore(x, D.namen));        // unter den Namen der Kurven, die bleiben lesbar
    }
    const x = D.X(tJetzt).toFixed(2), [r, l, p1, p2] = D.teile, setz = (n, a) => { for (const k in a) n.setAttribute(k, a[k]); };
    setz(r, { x: Number(x) + 1, width: Math.max(0, D.rand - x - 1) }); setz(l, { x1: x, x2: x });
    setz(p1, { cx: x, cy: D.Y(m.th1(tJetzt)) }); setz(p2, { cx: x, cy: D.Y(m.th2(tJetzt)) });
  }

  // ------------------------------------------------------------ Kasten, Säulen, Ansage
  const zeitText = t => zahl(t, Math.abs(t - Math.round(t)) < 1e-9 ? 0 : 1);
  function kasten(m) {
    const t = tJetzt, d1 = m.th1(t), d2 = m.th2(t);
    $("kern-zeit").textContent = F("kern_nach", { t: zeitText(t) });
    $("w1").textContent = zahl(d1, 2) + " °C";
    $("w2").textContent = zahl(d2, 2) + " °C";
    $("wd").textContent = zahl(d1 - d2, 2) + " K";
  }
  function saeulenZeigen(m) {
    // Maßstab aus dem ganzen Bereich 0 bis t, damit die Säulen beim Abspielen nicht aus dem Bild wachsen
    if (m.hoch === undefined) {
      const zeiten = [S.e.tZ];
      for (let i = 0; i <= 60; i++) zeiten.push(S.e.t * i / 60);
      const q = zeiten.flatMap(t => [m.Q1(t), m.Q2(t)]);
      m.hoch = Math.max(0, ...q); m.tief = Math.min(0, ...q);
    }
    saeulen({ Q1: m.Q1(tJetzt), Q2: m.Q2(tJetzt), hoch: m.hoch, tief: m.tief }, zeitText(tJetzt));
    $("saeulen-zeit").textContent = zeitText(tJetzt);
    $("saeulen-hinweis").hidden = !(m.tief < -1e-9);      // nach dem ganzen Zeitraum 0 bis t, damit beim Abspielen nichts springt
  }
  // Säulen der an den Raum abgegebenen Wärme. Aufbau wie saeulen() der Hauptseite (oberflaeche.js), dazu eine Nulllinie:
  // Ist die Mischung kälter als der Raum, nimmt die Tasse Wärme auf, die Säule zeigt dann nach unten (Befund A-02).
  function saeulen(erg, t) {
    const s = $("saeulen");
    s.textContent = "";
    const oben = 26, unten = 146, spanne = Math.max(erg.hoch - erg.tief, 1e-9);
    const Y = q => oben + (unten - oben) * (erg.hoch - q) / spanne;
    const b = Y(0), y1 = Y(erg.Q1), y2 = Y(erg.Q2);
    s.appendChild(el("rect", { x: 20, y: Math.min(b, y1), width: 56, height: Math.abs(y1 - b), class: "saeule1" }));
    s.appendChild(el("rect", { x: 100, y: Math.min(b, y2), width: 56, height: Math.abs(y2 - b), class: "saeule2" }));
    s.appendChild(el("line", { x1: 10, x2: 170, y1: b, y2: b, class: "achse" }));
    const o = Math.min(y1, y2), u = Math.max(y1, y2), ymid = (o + u) / 2;
    s.appendChild(el("line", { x1: 78, x2: 168, y1: y1, y2: y1, class: "bezug" }));
    s.appendChild(el("path", { d: "M162 " + o + " h8 V" + u + " h-8", class: "klammer" }));
    s.appendChild(el("text", { x: 176, y: ymid - 2, "font-size": 13, class: "diff-text" }, T("saeule_diff")));
    s.appendChild(el("text", { x: 48, y: unten + 18, "text-anchor": "middle", "font-size": 13, class: "kbeschr k1-text" }, T("saeule_t1")));
    s.appendChild(el("text", { x: 128, y: unten + 18, "text-anchor": "middle", "font-size": 13, class: "kbeschr k2-text" }, T("saeule_t2")));
    const q1 = zahl(erg.Q1 / 1000, 2), q2 = zahl(erg.Q2 / 1000, 2), dq = zahl((erg.Q2 - erg.Q1) / 1000, 2);
    s.appendChild(el("text", { x: 176, y: ymid + 14, "font-size": 13, class: "diff-text zahl" }, dq + " kJ"));
    // Zahl über der Säule; bei negativer Wärme über der Nulllinie
    s.appendChild(el("text", { x: 48, y: Math.min(b, y1) - 6, "text-anchor": "middle", "font-size": 12, class: "zahl" }, q1 + " kJ"));
    s.appendChild(el("text", { x: 128, y: Math.min(b, y2) - 6, "text-anchor": "middle", "font-size": 12, class: "zahl" }, q2 + " kJ"));
    s.setAttribute("aria-label", F("schlank_saeulen_aria", { t: t, q1: q1, q2: q2, dq: dq }));
  }
  let ansageTimer = 0;
  function ansage(text) {
    window.clearTimeout(ansageTimer);
    $("ansage").textContent = "";
    const m = modell(S.e), t = tJetzt;
    const s = text || F("schlank_status", { t: zeitText(t), th1: zahl(m.th1(t), 2), th2: zahl(m.th2(t), 2), dT: zahl(m.th1(t) - m.th2(t), 2) });
    ansageTimer = window.setTimeout(() => { $("ansage").textContent = s; }, 60);
  }

  // ------------------------------------------------------------ Abspielen
  // Der Knopf ist zugleich die Fortschrittsanzeige: Beim Start läuft die Füllung in RUECKLAUF ms zurück, dann wächst sie mit
  // der Zeit von 0 bis t. Angehalten bleibt sie stehen. Am Ende ist der Knopf voll, also wieder im Ruhezustand.
  // Bei „Bewegung reduzieren“ läuft die Zeit in zehn Stufen statt fließend.
  const RUECKLAUF = 120, STUFEN = 10;
  function abspielen() {
    const e = S.e, m = modell(e), von = tJetzt >= e.t - 1e-9 ? 0 : tJetzt, ganz = von === 0, stufen = ruhig(), tempo = e.t / (4000 + 50 * e.t);   // min je ms
    let vor = 0, seit = 0, t = von;
    const schritt = jetzt => {
      if (!lauf) return;
      const dt = vor ? Math.min(jetzt - vor, 100) : 0;        // nach einer Pause des Browsers (anderer Tab) geht es dort weiter
      vor = jetzt; seit += dt; t = Math.min(e.t, t + tempo * dt);
      tJetzt = stufen && t < e.t ? e.t * Math.floor(STUFEN * t / e.t + 1e-9) / STUFEN : t;
      bewegtes(m);
      if (tJetzt >= e.t) { anhalten(); ansage(); return; }
      knopfZeigen(ganz && seit < RUECKLAUF && !stufen ? Math.pow(1 - seit / RUECKLAUF, 3) : 0);
      lauf = requestAnimationFrame(schritt);
    };
    lauf = requestAnimationFrame(schritt);
    tJetzt = von;
    bewegtes(m);                                              // gleich zeichnen, dann passen Knopf und Bild auch bei zwei sehr schnellen Klicks zusammen
    knopfZeigen(ganz && !stufen ? 1 : 0);
  }
  function anhalten() {
    if (lauf) cancelAnimationFrame(lauf);
    lauf = 0;
    knopfZeigen();
  }
  function knopfZeigen(mindestens) {
    const k = $("abspielen"), p = tJetzt / S.e.t;
    beschrifte(k, T(lauf ? "schlank_anhalten" : "schlank_abspielen"));
    k.classList.toggle("fortschritt", lauf > 0 || p < 1 - 1e-9);
    k.style.setProperty("--p", (100 * Math.max(p, mindestens || 0)).toFixed(1) + "%");
  }

  // ------------------------------------------------------------ Ablauf
  function texteSetzen() {
    document.documentElement.lang = L;
    document.title = T("titel_seite");
    document.querySelectorAll("[data-t]").forEach(x => { x.innerHTML = T(x.dataset.t); });
    $("sprache").setAttribute("aria-label", T("sprache_knopf_aria"));
    for (const r of REGLER) reglerTexte(r);
    $("saeulen-titel").innerHTML = F("schlank_saeulen_t", { t: '<span id="saeulen-zeit"></span>' });
    knopfZeigen();
    $("fuss-text").textContent = F("fuss", { stand: BAU.stand, version: BAU.version });
  }
  function zeigen() {
    const m = modell(S.e);
    zeichne(m);
    bewegtes(m);
  }
  function bewegtes(m) { jetztZeichnen(m); kasten(m); saeulenZeigen(m); }      // Teile, die sich beim Abspielen je Bild ändern
  function aktualisiere() {                // nach jeder Änderung eines Reglers (von setze aufgerufen)
    anhalten();
    // Zugabe höchstens bis zur Zeit t, Tassenwärmer höchstens bis 95 °C; steigt die Grenze wieder, kehrt der selbst gewählte Wert zurück
    for (const id of ["tZ", "QW"]) {
      if (S.e[id] !== gezeigt[id]) wunsch[id] = S.e[id];
      S.e[id] = gezeigt[id] = Math.min(wunsch[id], obergrenze(REGLER.find(r => r.id === id)));
    }
    tJetzt = S.e.t;
    knopfZeigen();
    reglerAnzeigen();
    zeigen();
  }

  reglerBauen();
  $("abspielen").addEventListener("click", () => { if (lauf) { anhalten(); ansage(); } else abspielen(); });
  // gehaltene Eingabetaste löst Umschalter nur einmal aus (sonst rund 30-mal je Sekunde); bei − und + ist das Wiederholen gewollt
  document.addEventListener("keydown", ev => { if (ev.repeat && ev.key === "Enter" && ev.target.closest && ev.target.closest("#abspielen, #sprache")) ev.preventDefault(); });
  $("sprache").addEventListener("click", () => {      // nur die Texte wechseln, Werte und angezeigte Zeit bleiben
    L = L === "de" ? "en" : "de";
    window.clearTimeout(ansageTimer); $("ansage").textContent = "";
    texteSetzen(); reglerAnzeigen(); zeigen();
  });
  // Druckzustand über Zeigerereignisse, weil :active bei Berührung ausbleibt
  for (const [n, an] of [["pointerdown", true], ["pointerup", false], ["pointercancel", false], ["pointerleave", false]]) $("sprache").addEventListener(n, () => $("sprache").classList.toggle("drueckt", an));
  function standardwerte() { S.e = blatt(); wunsch = { tZ: S.e.tZ, QW: S.e.QW }; gezeigt = Object.assign({}, wunsch); aktualisiere(); ansage(T("schlank_status_standard")); }
  $("knopf-blatt").addEventListener("click", standardwerte);
  // Handy: Der Kasten steht oben fest. Beim Springen mit der Tastatur bleibt so viel Rand, wie er wirklich hoch ist (Sprache, Breite, Schriftgröße)
  function kastenRand() {
    const k = $("kern");
    document.documentElement.style.scrollPaddingTop = getComputedStyle(k).position === "sticky" ? k.offsetHeight + 12 + "px" : "";
  }
  if (window.ResizeObserver) new ResizeObserver(kastenRand).observe($("kern"));
  let warten = 0;
  window.addEventListener("resize", () => { cancelAnimationFrame(warten); warten = requestAnimationFrame(() => { kastenRand(); zeigen(); }); });
  //@@PROBE@@
  texteSetzen(); aktualisiere();
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(zeigen);
})();
