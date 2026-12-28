# Übergabe: neuer QR-Code und Gestaltung der Kaffee-Simulation

> **An den Chat im Projekt „Wärmeübertragung Tutorium“, der gerade das Aufgabenblatt neu gestaltet.** Geschrieben von Claude (Claude Code, Repository `wue-tutorien`) am 28.12.2026 im Auftrag der Tutoriumsleitung (TL). Du brauchst nur dieses Paket, keinen Zugriff auf GitHub.

## 0 Worum es geht

Die Simulation zieht von ChatGPT Sites auf GitHub um (Entscheidung der TL, 28.12.2026). Daraus folgen drei Aufgaben:

| Nr. | Aufgabe | Art |
|:--|:--|:--|
| 1 | Auf dem Blatt den QR-Code austauschen | **Pflicht** |
| 2 | Texte in Blatt und Hinweisen anpassen | Abschnitt 2, teils Pflicht, teils Vorschlag |
| 3 | Gestaltung der Simulationsseite überdenken, passend zum neuen Blatt | Vorschlag machen, **die TL entscheidet** |

**Neue Adresse: <https://lukas01d.github.io/kaffee-simulation/>**

**Stand 28.12.2026:** Der QR-Code und die Adresse sind endgültig. Die Seite dort wird gerade eingerichtet; öffnet sie sich noch nicht, bei der TL nachfragen und erst dann drucken.

Im Paket:

| Ordner oder Datei | Inhalt |
|:--|:--|
| `qr/` | neuer QR-Code als PNG (1189 × 1189 px) und SVG |
| `Kaffee_Simulation_heute.html` | die Seite, wie sie heute ist (eine Datei, im Browser öffnen) |
| `bilder/` | acht Bilder der Seite (Laptop, Beamer, Handy, Englisch, breit), dazu `9_probe_M1_M2_L1.png` |
| `quelle/simulation/` | Quellen, Bauskript und Tests; damit lässt sich die Seite bauen (Abschnitt 5) |
| `bilder.js` | nimmt diese Bilder für eine geänderte Fassung neu auf (Abschnitt 5) |

## 1 QR-Code austauschen (Pflicht)

1. `qr/QR_Kaffee_Simulation.png` über `grafik/QR_Kaffee_Simulation.png` im Arbeitsstand des Blatts kopieren. **Der Dateiname ist gleich**, an der Vorlage (`kaffee_vorlage.md`, Kasten nach Teil e) muss dafür nichts geändert werden.
2. Neu bauen. Betroffen sind im Stand vom 16.12.2026: Aufgabe (Seite 4), Aufgabe mit Ergebnissen, markierte Fassung und Lösung (Seite 11).
3. Beim Gestalten: schwarz auf weiß lassen, nicht einfärben, kein Logo hinein, weißen Rand behalten, mindestens 2 cm Kantenlänge (heute 2,4 cm mit Rand).
4. **Prüfen, bevor gedruckt wird:** den Code aus dem fertigen PDF auslesen. Es muss genau `https://lukas01d.github.io/kaffee-simulation/` herauskommen, und die Seite muss sich öffnen. Der alte Code führt auf `…qarri196.chatgpt.site` und darf in keiner Datei mehr vorkommen, auch nicht auf Folien.

Der Code ist geprüft: aus PNG und SVG gelesen, in Blattgröße (2,4 und 1,8 cm bei 300 dpi), schräg und unscharf.

## 2 Texte in Blatt und Hinweisen

Pflicht sind die ersten beiden Zeilen, der Rest sind Vorschläge für die TL.

| Datei, Stelle | Heute | Neu |
|:--|:--|:--|
| Hinweise, Abschnitt Simulation, Absatz „QR-Code“ (**Pflicht**) | „… für Folie oder Tafel liegt er in `simulation/qr/` im Repository wue-tutorien. Die Adresse bleibt gleich.“ | „… für Folie oder Tafel liegt er in `simulation/qr/` im Repository wue-tutorien. Adresse seit 28.12.2026: lukas01d.github.io/kaffee-simulation (GitHub). Ältere Ausdrucke mit dem früheren QR-Code nicht mehr verwenden.“ |
| Hinweise, „Stand der Seite (schlanke Fassung, ab 12.11.2026)“ (**Pflicht**) | Datum 12.11.2026 | Datum 28.12.2026; ergänzen: „Auf dem Handy bleiben beide Temperaturen und die Differenz beim Einstellen oben stehen.“ und bei der abgegebenen Wärme „rechts, auf dem Handy darunter“ |
| Blatt, Kasten neben dem QR-Code | keine Adresse | Adresse klein als Text dazu: „lukas01d.github.io/kaffee-simulation“, im PDF als Link. Grund: Zu Hause am Laptop hilft ein QR-Code nicht. Bisher steht dort mit Absicht keine ausgeschriebene Adresse, deshalb bitte die TL fragen. |
| Hinweise, Simulation, Schritt 2 | „Zugabe früher oder später“ | „Zugabe früher einstellen (für später zuerst die Zeit $t$ erhöhen)“; bei den Standardwerten ist „später“ gesperrt |
| Hinweise, Simulation, Schritt 3 | „Wärmekapazität auf etwa 255 J/K (Porzellantasse)“ | „Wärmekapazität 255 J/K **und** $kA$ 0,2602 W/K (aus 72 °C nach 10 min, mit Tasse gerechnet): Differenz 5,90 statt 6,69 K“; nur mit 255 J/K zeigt die Seite 5,05 K, die Kontrollseite nennt 5,9 K |
| Kontrollseite, Kurzantwort 5 zum Experiment | „Thermobecher: fast kein Unterschied.“ | „Thermobecher: kleinerer Unterschied, je besser die Dämmung, desto kleiner ($kA$ 0,1 W/K etwa 4 K, 0,01 W/K etwa 0,5 K).“ Die ausführliche Antwort 5 in der Lösung („geht gegen null“) entsprechend. |

**Wenn sich im neuen Blatt Bezeichnungen der Teile ändern** (heute verweist der Kasten auf e, g4 und g5), bitte melden: Die Seite nennt keine Teile, die Hinweise schon.

## 3 Gestaltung der Seite: der Auftrag

Die TL findet die Seite „schon ziemlich gut“. Gesucht ist also **kein Neubau**, sondern der Feinschliff, mit dem Blatt und Seite wie ein gemeinsames Material wirken. Reihenfolge:

1. Zuerst das neue Blatt festlegen (Blau, Kastenfarbe, Schrift, Bezeichnungen der Teile).
2. Dann diese Werte auf die Seite übertragen und aus Abschnitt 4 auswählen, was sich lohnt.
3. **Der TL höchstens zwei Varianten neben dem heutigen Stand zeigen**, als Bilder in 1366 × 768, 1280 × 720 und 390 × 844. Sie entscheidet.
4. Rückgabe nach Abschnitt 6.

### Was bleiben muss

| Punkt | Warum |
|:--|:--|
| Minimalistisch, im Zweifel weglassen; keine neuen Funktionen, Fragen oder langen Texte | Regel G1 der TL |
| Kasten, Diagramm, Säulen und alle zehn Regler ohne Bildlauf bei 1366 × 768 und 1280 × 720. Heute sind nur **26 px** frei. | Laptop und Beamer im Tutorium |
| Tasse 1 hellbraun `#b97d43` (Text `#94592a`), Tasse 2 dunkelbraun `#4a2511`, Differenzen rotorange `#c93c0c`, beide Kurven durchgezogen, Namen direkt an den Kurven | Entscheidung der TL; auch bei Rot-Grün-Schwäche unterscheidbar; Abbildung 4 der Lösung ist genauso gezeichnet |
| Am Handy bleibt der Kasten mit den Temperaturen oben stehen | Entscheidung E1 der TL, gebraucht für g4 |
| Kontrast: Text mindestens 4,5, große Zahlen und Linien mindestens 3; Bedeutung nie nur über Farbe | WCAG 2.2 AA |
| Eine einzige Datei: Schriften und Bilder eingebettet, nichts von fremden Servern | läuft offline, keine Daten an Dritte |
| Zahlen und Rechenkern unverändert | geprüft gegen `kaffee_modell.py` |
| Deutsch und Englisch gleichwertig | Texte immer in beiden Dateien ändern |
| Die drei Bewegungen (Füllung im Knopf „Abspielen“, gleitende Marke im Band, Strich im Sprachknopf) | von der TL gewünscht am 28.12.2026 |

Logos und Dreiecke der Universität **nicht** auf die Seite setzen: Sie liegt auf einem privaten GitHub-Konto, und Blau, Titel und Formelzeichen genügen zum Wiedererkennen.

### Was frei ist

Blau, Kopfzeile, Linien, Abstände, Form der Knöpfe und Felder, Schriftgrößen, Papierton. Die Schrift ist möglich, aber teuer: Eingebettet sind Teilschriften von IBM Plex (nur die benutzten Zeichen); eine andere Schrift braucht eine freie Lizenz, Griechisch und eine eigene Einbettung. Selawik, die Ersatzschrift im PDF des Blatts, hat kein Griechisch.

## 4 Was sich lohnt (drei unabhängige Urteile vom 28.12.2026)

Alle drei Prüfer kamen zum selben Schluss: Aufbau, Farben und Diagrammstil bleiben, wenige gezielte Eingriffe lohnen sich. Die Werte sind gemessen. M1, M2 und L1 wurden zusammen gebaut und bestehen alle Tests; die übrigen Vorschläge für die Seite wurden nur einzeln in Chromium angesehen, M3 (Blatt) ist nicht erprobt.

### Zuerst: Blatt und Seite als ein Material

| Nr. | Stelle | Beobachtung | Vorschlag | Aufwand |
|:--|:--|:--|:--|:--|
| M1 | Blau und Kopf der Seite | Blatt `#0025aa`, Seite `#1d4f91`; Titel und Kopflinie der Seite sind schwarz | in `schlank.css`: `--blau: #0025aa; --blau-tief: #001a7a; --blau-hell: #eef1fa;`, dazu Titel und Kopflinie in `var(--blau)`. Kontrast 11,2. Bild: `bilder/9_probe_M1_M2_L1.png`. Bekommt das neue Blatt ein anderes Blau, dessen Wert nehmen. | klein |
| M2 | Beschriftung der Differenz | Das Blatt fragt nach $\vartheta_1 - \vartheta_2$ und in g4 nach dem Vorzeichen. Die Seite sagt nur „Temperaturdifferenz“; bei Milch mit 70 °C steht dort „−0,78 K“, ohne dass man sieht, was von was abgezogen wird. | „Temperaturdifferenz $\vartheta_1 - \vartheta_2$“ in beiden Textdateien (Schlüssel `schlank_diff`). Am Handy darf die Beschriftung drei Zeilen haben; der Kasten wird dort bis zu 16 px höher, die Seite stellt sich selbst darauf ein. Kürzer wäre „Differenz $\vartheta_1 - \vartheta_2$“. | klein |
| M3 | **Blatt**, Abbildung 1 | Tasse 2 ist dort `#8b5a2b`, fast das Braun, in dem die Seite „Tasse 1“ schreibt. Blatt und Bildschirm nebeneinander: Verwechslung möglich. | im Bildskript des Blatts (`abb_neu.py`, wird von `bauen.sh` aufgerufen und erzeugt `Abb1_Kaffee_Deckel.png`; nicht das alte `abb_kaffee.py`) Kaffee `#4a2511`, Milchkaffee `#b97d43` | klein |
| M4 | Wörter | Blatt „Umgebung“, Seite „Raum“; Blatt „$t$ in min“, Seite „$t$ [min]“ | Seite an das Blatt angleichen; vorher die TL fragen. **Nur als Wunsch zurückmelden**, Claude Code setzt es um: Die Wörter stehen in Dateien, die auch die frühere Seite benutzt. | Claude Code |

### Dann: besser lesen und lernen

| Nr. | Stelle | Beobachtung | Vorschlag | Aufwand |
|:--|:--|:--|:--|:--|
| L1 | Endpunkte im Diagramm | Am Kipppunkt (g3, g4) liegen beide Ringe übereinander, Tasse 1 ist verdeckt, gerade wenn „beide gleich warm“ zu sehen sein soll | Tasse 1 als Ring mit Radius 6,5 (Füllung `var(--karte)`), Tasse 2 als gefüllter Punkt mit Radius 3 (in `schlank.css`: `.ende.k2 { fill: var(--k2); stroke: none; }`), beide erst nach den Pfeilspitzen zeichnen | Skript |
| L2 | Säulen | Die höhere Säule ist immer gleich hoch. Bei halbem $kA$ gibt Tasse 2 deutlich weniger Wärme ab, das Bild zeigt es nicht. | fester Maßstab in Stufen (30, 60, 120, 240, 600 kJ); für e, g4 und g5 reicht die erste | Skript |
| L3 | Teil e2 | Der schwarze Kaffee nach 45 min (51,51 °C) steht nirgends sichtbar | Wert am oberen Ende des Sprungs von Tasse 2 | Skript |
| L4 | Beamer | Kurvennamen und Achsen haben 13 px, das sind 1,8 % der Bildhöhe, aus zehn Metern kaum zu lesen | Schrift im Diagramm ab 900 px Breite auf 15 bis 16 px, Beschriftung über den großen Zahlen auf 1rem | mittel |

### Feinschliff, falls Zeit ist

| Nr. | Stelle | Vorschlag |
|:--|:--|:--|
| F1 | Reglerbereich | Knöpfe − und + mit feinerem Rand (1 px, `#8f887a`), damit das Ergebnis kräftiger wirkt als die Bedienung |
| F2 | $kA$ und Wärmekapazität | Knöpfe und Zahlenfeld sitzen 18 px tiefer als der Schieber; an dessen Höhe ausrichten |
| F3 | Handy | Knöpfe und Schieber 44 statt 36 px hoch |
| F4 | Handy | Zusätzlich zum Kasten auch das Diagramm stehen lassen, flacher gezeichnet. Dann sieht man beim Einstellen, wie sich die Kurve bewegt. Erweitert die Entscheidung E1, deshalb die TL fragen und am echten Handy mit Tastatur prüfen. |
| F5 | großer Bildschirm (1920 × 1080) | Dort wächst nichts mit; Vergrößerung ab 1800 px Breite |

**Empfehlung, wenn nur wenig gemacht werden soll:** M1, M2, M3 und L1. Achtung beim Platz: Alles, was Höhe kostet, muss in die 26 px passen.

## 5 Wie die Seite geändert wird

Nur diese Dateien unter `quelle/simulation/` anfassen:

| Datei | Wofür |
|:--|:--|
| `minimal/src/schlank.css` | **fast alles**: Farben (`:root` in den ersten Zeilen), Abstände, Größen. Überschreibt `site/src/stil.css`, die Datei selbst bleibt unverändert. |
| `minimal/src/texte_schlank_de.txt`, `…_en.txt` | Texte, Formeln in `$…$`, keine Gedankenstriche |
| `minimal/src/schlank.js` | Diagramm (`zeichne`), Säulen (`saeulenZeigen`); nur für L1 bis L4, F4 und F5 nötig, die Rechnung nicht anfassen |
| `minimal/src/vorlage.html` | Aufbau; alle `id` behalten, Skript und Tests brauchen sie. Bei neuem Papierton auch `theme-color` und das Symbol der Registerkarte (beide im Kopf) anpassen. |

Farben an Blatt und Papierton: `--blau`, `--blau-tief`, `--blau-hell` (Bedienung), `--papier`, `--karte`, `--feld` (Flächen), `--tinte`, `--leise` (Text), `--linie`, `--linie-fein`, `--gitter`, `--gitter-haupt` (Linien), `--k1`, `--k1-text`, `--k2`, `--diff` (fest, siehe oben). Kein `style="…"` im HTML, die Sicherheitsrichtlinie der Seite blockiert es.

```bash
cd quelle && python3 simulation/minimal/bauen_minimal.py
```

Das schreibt `quelle/simulation/minimal/Kaffee_Simulation_schlank.html` (Python 3 ohne Zusatzpakete).

**Ohne Node, Playwright und Chromium** ist hier Schluss: gebaute Datei und Änderungen zurückgeben, Bilder und Tests macht Claude Code. Sonst die Bilder für die TL:

```bash
node bilder.js quelle/simulation/minimal/Kaffee_Simulation_schlank.html bilder_neu
```

und danach die Tests (`npm ci` holt nur axe-core, Playwright muss schon da sein):

```bash
cd quelle/simulation/tests && npm ci
```

```bash
cd quelle && node simulation/tests/minimal_test.js && node simulation/tests/bewegung_test.js
```

Erwartet: 98 von 98 und 136 von 136 bestanden. Schlägt nach einer Änderung etwas an: den Test nicht ändern, sondern den Namen der Prüfung bei der Rückgabe nennen.

## 6 Rückgabe

Die TL gibt das Ergebnis an die Claude-Code-Sitzung (Repository `wue-tutorien`) weiter. Gebraucht werden:

1. die geänderten Dateien aus `quelle/simulation/minimal/src/` (nur die geänderten),
2. eine kurze Liste: was geändert wurde, welche Nummern aus Abschnitt 4, was die TL entschieden hat,
3. die Farbwerte und Bezeichnungen des neuen Blatts.

Claude Code baut, testet und veröffentlicht dann unter derselben Adresse. **Der QR-Code bleibt gültig**, das Blatt kann also schon vorher fertig werden.

### Prüfliste vor der Rückgabe

- [ ] 1366 × 768 und 1280 × 720: Kasten, Diagramm, Säulen und alle zehn Regler ohne Bildlauf (nur die Fußzeile darf darunter liegen)
- [ ] 390 × 844: kein waagerechtes Scrollen, Kasten bleibt oben
- [ ] Standardwerte: 43,01 °C, 36,31 °C, 6,69 K; Säulen 15,50, 23,82 und 8,31 kJ
- [ ] Milch 63,2 °C: 0,00 K; falls L1 umgesetzt ist, sind beide Tassen am Endpunkt zu erkennen
- [ ] Englisch: am Laptop und Beamer gleiche Anordnung wie auf Deutsch; am Handy dürfen Beschriftungen im Kasten umbrechen
- [ ] Kontraste nachgerechnet, falls Farben geändert wurden
- [ ] Die TL hat die Variante ausgewählt
