  // ---------------------------------------------------------------- Probe „Hold to Confirm“ (nicht in der Seite, probe/LIESMICH.md)
  // „Standardwerte“ gedrückt halten, bis der Knopf voll ist; ausgelöst wird beim Loslassen, wer vorher loslässt oder wegzieht,
  // bricht ab (WCAG 2.5.2). Nach kurzem Tippen steht da, was zu tun ist; ein zweites Tippen in dieser Zeit genügt ebenfalls.
  // Tastatur und Hilfstechnik (Klick ohne Zeiger, detail 0) stellen sofort zurück (WCAG 2.1.1).
  Object.assign(TEXTE.de, { probe_halten: "Länger halten", probe_halten_ansage: "Zum Zurücksetzen gedrückt halten oder noch einmal tippen." });
  Object.assign(TEXTE.en, { probe_halten: "Keep holding", probe_halten_ansage: "Press and hold to reset, or tap once more." });
  (function () {
    const HALTEN = 700, HINWEIS = 3000, k = $("knopf-blatt");
    let seit = 0, hinweis = 0, erledigt = false;
    k.removeEventListener("click", standardwerte); k.removeAttribute("data-t");
    const normal = () => { window.clearTimeout(hinweis); hinweis = 0; k.style.minWidth = ""; beschrifte(k, T("schlank_knopf_standard")); };
    const los = () => { seit = 0; k.classList.remove("haelt"); };
    const stelle = () => { normal(); standardwerte(); k.classList.add("fertig"); window.setTimeout(() => k.classList.remove("fertig"), 380); };
    k.addEventListener("pointerdown", ev => { if (!ev.button) { erledigt = false; seit = ev.timeStamp; k.classList.add("haelt"); } });
    k.addEventListener("pointerup", ev => { const voll = seit && ev.timeStamp - seit >= HALTEN; los(); if (voll) { erledigt = true; stelle(); } });
    k.addEventListener("pointerleave", los);
    k.addEventListener("pointercancel", los);
    k.addEventListener("contextmenu", ev => ev.preventDefault());        // langes Drücken öffnet sonst auf manchen Geräten ein Menü
    k.addEventListener("click", ev => {
      if (ev.detail === 0) { stelle(); return; }
      if (erledigt) { erledigt = false; return; }                        // Klick, der zum Halten gehört
      if (hinweis) { stelle(); return; }
      k.style.minWidth = k.getBoundingClientRect().width + "px";        // Knopf bleibt gleich breit
      beschrifte(k, T("probe_halten")); ansage(T("probe_halten_ansage"));
      hinweis = window.setTimeout(normal, HINWEIS);
    });
    const vorher = texteSetzen;
    texteSetzen = function () { vorher(); normal(); };
  })();
