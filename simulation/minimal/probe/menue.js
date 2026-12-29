  // ---------------------------------------------------------------- Probe „Origin-aware menu“ (nicht in der Seite, probe/LIESMICH.md)
  // Der Name unter dem Band wird ein Knopf und öffnet eine Auswahl der Vergleiche mit je einem typischen Wert. Das Menü wächst aus
  // seinem Knopf heraus, nach oben, wenn darunter kein Platz ist. Tastatur wie ein Menüknopf nach WAI-ARIA: Enter, Leertaste oder
  // Pfeil öffnet, Pfeile, Pos1 und Ende wandern, Enter wählt, Esc und Tab schließen.
  Object.assign(TEXTE.de, { probe_menue: "Vergleich wählen" });
  Object.assign(TEXTE.en, { probe_menue: "Choose a comparison" });
  (function () {
    const WAHL = { kA: [0.013, 0.028, 0.085, KA_BLATT, 0.985], CT: [0, 20, 80, 130, 255, 520] };      // Belege: ../QUELLEN_Vergleichswerte.md, geprüft in probe_test.js
    let offen = null;
    const zu = fokus => {
      if (!offen) return;
      const { knopf, liste } = offen;
      offen = null;
      knopf.setAttribute("aria-expanded", "false");
      if (fokus) knopf.focus({ preventScroll: true });
      liste.classList.add("zu");
      window.setTimeout(() => liste.remove(), ruhig() ? 0 : 110);
    };
    const auf = r => {
      zu();
      const knopf = $("rbm-" + r.id), feld = knopf.closest(".regler"), liste = document.createElement("div"), nr = bereichNr(r, S.e[r.id]);
      liste.className = "menue"; liste.setAttribute("role", "menu"); liste.setAttribute("aria-label", T("probe_menue"));
      VERGLEICH[r.id].forEach(([, k], n) => {
        const z = document.createElement("button"), name = document.createElement("span"), wert = document.createElement("span");
        z.type = "button"; z.tabIndex = -1; z.setAttribute("role", "menuitemradio"); z.setAttribute("aria-checked", String(n === nr));
        name.textContent = T(k).replace(/^≈ /, "");
        wert.className = "wert"; wert.textContent = (r.log ? zahl(WAHL[r.id][n], 4).replace(/0+$/, "") : zahl(WAHL[r.id][n], 0)) + " " + r.einheit;
        z.append(name, " ", wert);
        z.addEventListener("click", () => { zu(true); setze(r, WAHL[r.id][n], true); });
        liste.appendChild(z);
      });
      feld.appendChild(liste);
      // mittig zum Knopf, aber im Regler; Ursprung der Bewegung ist die Mitte des Knopfs
      const f = feld.getBoundingClientRect(), k = knopf.getBoundingClientRect(), b = liste.offsetWidth, h = liste.offsetHeight, platz = window.innerHeight - k.bottom;
      const hoch = platz < h + 12 && k.top > platz, x = k.left + k.width / 2 - f.left, links = Math.max(0, Math.min(x - b / 2, f.width - b));
      liste.style.left = links + "px";
      liste.style[hoch ? "bottom" : "top"] = (hoch ? f.bottom - k.top : k.bottom - f.top) + 4 + "px";
      liste.style.setProperty("--ursprung", (x - links) + "px " + (hoch ? "100%" : "0"));
      knopf.setAttribute("aria-expanded", "true");
      offen = { r: r, knopf: knopf, liste: liste };
      const zeilen = [...liste.children];
      liste.addEventListener("keydown", ev => {
        const i = zeilen.indexOf(document.activeElement), ziel = { ArrowDown: i + 1, ArrowUp: i - 1, Home: 0, End: zeilen.length - 1 }[ev.key];
        if (ziel !== undefined) { ev.preventDefault(); zeilen[(ziel + zeilen.length) % zeilen.length].focus(); }
        else if (ev.key === "Escape") { ev.preventDefault(); zu(true); }
        else if (ev.key === "Tab") zu(true);
      });
      zeilen[nr].focus({ preventScroll: true });
    };
    const einpassen = id => {              // ein langer Name auf schmalen Handys rückt nach links, bis er im Regler liegt
      const k = $("rbm-" + id);
      k.style.marginLeft = "";
      const ueber = k.getBoundingClientRect().right - k.closest(".regler").getBoundingClientRect().right;
      if (ueber > 0) k.style.marginLeft = parseFloat(getComputedStyle(k).marginLeft) - ueber + "px";
    };
    for (const r of REGLER.filter(x => x.vergleich)) {
      const alt = $("rbl-" + r.id), neu = document.createElement("div");
      neu.className = "band-text mit-menue"; neu.id = alt.id;
      neu.innerHTML = '<button type="button" id="rbm-' + r.id + '" aria-haspopup="menu" aria-expanded="false" aria-labelledby="rbn-' + r.id + " rbm-" + r.id + '"></button><span class="nur-leser" id="rbn-' + r.id + '" data-t="probe_menue"></span>';
      alt.replaceWith(neu);
      const k = $("rbm-" + r.id);
      k.addEventListener("click", () => { if (offen && offen.r === r) zu(true); else auf(r); });
      k.addEventListener("keydown", ev => { if (ev.key === "ArrowDown" || ev.key === "ArrowUp") { ev.preventDefault(); auf(r); } });
    }
    document.addEventListener("pointerdown", ev => { if (offen && !offen.liste.contains(ev.target) && !offen.knopf.contains(ev.target)) zu(); });
    window.addEventListener("resize", () => { zu(); ["kA", "CT"].forEach(einpassen); });
    const texteVorher = texteSetzen, anzeigenVorher = reglerAnzeigen;
    texteSetzen = function () { zu(); texteVorher(); };
    reglerAnzeigen = function () { anzeigenVorher(); ["kA", "CT"].forEach(einpassen); };
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(() => ["kA", "CT"].forEach(einpassen));
  })();
