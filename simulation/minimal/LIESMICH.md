# Kaffee-Simulation, schlanke Seite

Auftrag der TL vom 11.11.2026: das Simulationstool ohne Fragen und mit viel weniger Text, Stil der Hauptseite unverändert, Säulen der an den Raum abgegebenen Wärme neben der Kurve, „Abspielen“ behalten. Die Hauptseite (`simulation/site/`) bleibt daneben bestehen.

| Teil | Woher |
|:--|:--|
| Rechenkern, Standardwerte | `site/src/modell.js`, unverändert; `schlank.js` rechnet darauf auf: Tasse mit Wärmekapazität $C_\mathrm{T}$ (immer so warm wie der Inhalt, wie `kaffee_modell.zwei_tassen`), Kaffeemenge, Abkühlung von Tasse 2 nach der Zugabe bis zur Zeit $t$. Bei $C_\mathrm{T}$ = 0 und $t = t_\mathrm{Z}$ gleiche Zahlen wie die Hauptseite. |
| Optik | `site/src/stil.css`, unverändert; dazu `src/schlank.css` für Anordnung, Farben der Tassen und Bewegung |
| Regler, Hilfsfunktionen | Bausteine aus `site/src/oberflaeche.js`, beim Bau unverändert übernommen (Liste `BAUSTEINE`); Diagramm, Kasten, Säulen und Regleranzeige in `schlank.js` im Aufbau der Hauptseite. Die Säulen haben seit 12.11.2026 eine Nulllinie: Nimmt eine Tasse insgesamt Wärme aus dem Raum auf, zeigt ihre Säule nach unten (Befund A-02 der Aufarbeitung). Die Grenzen des Diagramms richten sich nach allen gezeichneten Werten (Befund A-01). |
| Texte DE und EN | `site/src/texte_*.txt`, dazu `src/texte_schlank_*.txt` |

Regler: Zeit $t$ (1 bis 180 min), Zugabe in Tasse 2 (höchstens $t$), Milchtemperatur, Milchmenge, Kaffeetemperatur, Kaffeemenge, Raumtemperatur, Tassenwärmer $\dot{Q}_\mathrm{W}$ (0 bis 35 W in beide Tassen, höchstens so viel, dass $\vartheta_u + \dot{Q}_\mathrm{W}/kA \le$ 95 °C), $kA$, Wärmekapazität der Tasse. Der Kasten zeigt die Werte zum angezeigten Zeitpunkt (beim Abspielen laufend), die Säulen die an den Raum abgegebene Wärme bis dahin; es gilt immer $Q_2 - Q_1 = C_G\,(\vartheta_1 - \vartheta_2)$ nach der Zugabe.

Alltagsvergleiche neben $kA$ (logarithmischer Regler, 0,01 bis 1 W/K) und $C_\mathrm{T}$: Bereiche in `src/schlank.js` (Liste `VERGLEICH`), Belege in `QUELLEN_Vergleichswerte.md`, Prüfung mit `python3 simulation/minimal/vergleichswerte.py`. Beide Regler stehen unten nebeneinander, die übrigen acht darüber (breite Ansicht: vier Spalten). Darstellung der Vergleiche: `DESIGN` in `bauen_minimal.py`, gewählt ist 3 (Band) (1 Etikett in der Namenszeile, 2 kleiner Kasten mit Spanne und Beschreibung, 3 Band unter der Skala); Vorschau einer anderen Darstellung mit `--design 2 --ziel DATEI`.

Entscheidung der TL vom 12.11.2026: Die schlanke Seite ersetzt unter der bisherigen Adresse die alte Seite (damals über ChatGPT Sites). Seit 28.12.2026 wird über GitHub Pages veröffentlicht (Entscheidung V4, `simulation/VEROEFFENTLICHUNG.md`).

## Bewegung (Auftrag der TL vom 28.12.2026)

Gründe, Messwerte und die nicht gebauten Arten stehen in `simulation/AENDERUNG_2026-12-28.md`. Grundsätze: kurz, unterbrechbar, nichts verschiebt sich, Kanten und Farben wie bisher, keine Bibliothek.

| Stelle | Verhalten | Dauer |
|:--|:--|:--|
| Knopf „Abspielen“ | zeigt den Fortschritt von 0 bis $t$; angehalten bleibt die Füllung stehen; am Ende voll, also im Ruhezustand | Rücklauf 120 ms, dann so lang wie das Abspielen |
| Band der Vergleiche | die Marke gleitet beim Wechsel des Bereichs, der Name wechselt sofort | 180 ms |
| Sprachknopf | der Strich streckt sich zur anderen Sprache und zieht sich dort zusammen | 120 und 200 ms |
| Systemeinstellung „Bewegung reduzieren“ | nichts gleitet, „Abspielen“ läuft in zehn Stufen | |

Nicht in der Seite, aber fertig als Probe: Halten bei „Standardwerte“ und ein Menü der Vergleiche (`probe/LIESMICH.md`).

Beim Abspielen werden je Bild nur noch die beweglichen Teile geändert (Schleier, Zeitlinie, zwei Punkte, Zahlen, Säulen, Füllung), das Diagramm selbst bleibt stehen.

## Bauen und Testen

| Schritt | Befehl | Stand 28.12.2026 |
|:--|:--|:--|
| Bauen | `python3 simulation/minimal/bauen_minimal.py` | 189091 Bytes |
| Passt die Datei zum Quellstand? | `python3 simulation/minimal/bauen_minimal.py --pruefen` | „gleich“ |
| Browsertest (Werte, Regler, Zahlenfelder, Abspielen, Englisch, axe-core, Laptop und Handy) | `node simulation/tests/minimal_test.js` | 98 von 98 |
| Browsertest der Bewegungen (Maus, Finger, Tastatur, reduzierte Bewegung, Wischen am Handy, mehrere Bildschirmgrößen von 320 bis 1920 px Breite) | `node simulation/tests/bewegung_test.js` | 136 von 136 |
| Dasselbe in WebKit, dem Unterbau von Safari (Einrichtung steht im Kopf der Datei) | `node simulation/tests/webkit_test.js` | 16 von 16 |
| Tastatur, Kontraste, CSP, Speicher, Netz | `node simulation/aufarbeitung/a4_browser.js` | 15 von 15 |
| Rechnung gegen die Differentialgleichung | `python3 simulation/aufarbeitung/a2_vergleich.py` und `a3_physik.py` | bestanden (61 049 Einstellungen) und 10 von 10 |
| Alltagsvergleiche gegen die Belege | `python3 simulation/minimal/vergleichswerte.py` | „Bereiche passen zu den Belegen“ |

Vor den Browsertests einmal `cd simulation/tests && npm ci`.

## Stand

| Wo | Fassung |
|:--|:--|
| frühere Adresse bei ChatGPT Sites (Sites-Version 5, seit 12.11.2026) | Version b5d8b9e52e, SHA-256 `5ffb4424171c40c4…` |
| in diesem Ordner | „Stand 2026-12-28 · Version 97dfa904e0“, SHA-256 `b83f33370981e028…`; für <https://lukas01d.github.io/kaffee-simulation/>. Stand 29.12.2026: Die Datei liegt auf GitHub; die Adresse öffnet sich, sobald das Repository öffentlich und die Seite freigeschaltet ist (`VEROEFFENTLICHUNG.md`, Abschnitt 4). |

## Nach der Messung im Januar

Die Seite rechnet mit den vorläufigen Werten des Blatts (72 °C nach 10 min). Nach der eigenen Messung reicht es nicht, nur das Blatt zu ändern:

1. `simulation/modell/werte.py` ersetzen (gleich der Datei des Blatts).
2. In `simulation/site/src/modell.js` die Konstanten `STANDARD` und `BEISPIEL` anpassen (sonst nichts, der Rechenkern bleibt).
3. In `bauen_minimal.py` das Datum `STAND` setzen, dann `python3 simulation/minimal/bauen_minimal.py`. Das ist die Seite, die online ist; `simulation/site/bauen.py` baut nur die frühere Seite.
4. Tests laufen lassen. Viele prüfen feste Zahlen (43,01, 36,31, 6,69 und weitere) und schlagen dann an; die erwarteten Zahlen aus `werte.py` eintragen, nicht aus der Seite abschreiben.
5. In `vergleichswerte.py` steht 0,1994 W/K für die Tasse des Blatts; den neuen Wert dort eintragen.
6. `simulation/VEROEFFENTLICHUNG.md` (Fuß, Größe, SHA-256, Prüfwerte) nachziehen, Pull Request, nach dem Merge veröffentlichen.
