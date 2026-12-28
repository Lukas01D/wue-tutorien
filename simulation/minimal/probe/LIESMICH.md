# Proben: „Hold to Confirm“ und „Origin-aware menu“

> Claude, 28.12.2026. Beide Bewegungen stehen auf der Liste der TL, sind aber **nicht in der Seite**. Drei unabhängige Urteile raten ab (Gründe und was für das Menü spricht: `simulation/AENDERUNG_2026-12-28.md`, Abschnitt 1; Entscheidungen E4 und E5). Sie sind fertig gebaut und getestet, damit die TL sie ausprobieren und selbst entscheiden kann.

| Probe | Was sie tut | Datei |
|:--|:--|:--|
| Halten | „Standardwerte“ 0,7 s gedrückt halten, die Füllung läuft mit; ausgelöst wird beim Loslassen, Wegziehen bricht ab. Kurzes Tippen zeigt „Länger halten“, ein zweites Tippen genügt ebenfalls. Tastatur und Hilfstechnik stellen sofort zurück. | `halten.js` |
| Menü | Der Name unter dem Band („Tasse mit Deckel“) öffnet eine Auswahl der Alltagsvergleiche mit je einem typischen Wert; sie wächst aus dem Knopf heraus. | `menue.js` |

| Schritt | Befehl |
|:--|:--|
| Ansehen | `python3 simulation/minimal/bauen_minimal.py --mit halten,menue --ziel /tmp/probe.html` (auch einzeln) |
| Testen | `node simulation/minimal/probe/probe_test.js` |

**Ja der TL:** den Namen in `PROBE` in `bauen_minimal.py` eintragen, bauen, `minimal_test.js`, `bewegung_test.js` und `a4_browser.js` anpassen (beim Halten genügt dort kein einfacher Klick mehr), in Blatt und Hinweisen „gedrückt halten“ ergänzen, `simulation/VEROEFFENTLICHUNG.md` nachziehen. **Nein der TL:** nur diesen Ordner löschen, die Seite bleibt dabei bytegleich. `PROBE` und `--mit` in `bauen_minimal.py` und den Platzhalter `//@@PROBE@@` in `src/schlank.js` erst mit der nächsten Fassung entfernen, denn das ändert Fuß und Prüfsumme.

Typische Werte im Menü (Belege in `../QUELLEN_Vergleichswerte.md`):

| $kA$ in W/K | Beleg | $C_\mathrm{T}$ in J/K | Beleg |
|:--|:--|:--|:--|
| sehr gute Isolierflasche 0,013 | Q3 (0,012 bis 0,013) | Blatt: Tasse speichert keine Wärme 0 | Blatt |
| Isolierflasche, Thermobecher 0,028 | Q2 (0,024 bis 0,032) | Pappbecher mit Deckel 20 | Q8 (19) |
| einfacher Thermobecher 0,085 | kein eigener Beleg, Mitte des Bereichs 0,06 bis 0,12 | doppelwandiges Glas 80 | Q12 (75 bis 84) |
| Tasse mit Deckel 0,1994 | Blatt | dünnes Trinkglas 130 | Q4 (128) |
| offene Tasse (grob) 0,985 | Q5 (0,83 bis 1,14) | Porzellantasse, Einmachglas 255 | Blatt, Experiment |
| | | schwerer Porzellanbecher 520 | Q11 (459 bis 578) |
