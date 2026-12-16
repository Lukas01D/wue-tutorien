# Entscheidungsliste nach der Astra-Gegenprüfung (16.12.2026)

> Von Claude aus Astras Ergebnissen (E1 bis E9) gebündelt und geprüft. Grundlage ist die Fassung vom 15.12.2026. Die TL entscheidet, zum Beispiel im Chat: „D1 ja, D2 Variante B, D11 nein“. Danach ändert Claude Blatt, Lösung, Hinweise TL und Kontrollseite.

**Prüfung durch Claude.** Jeden Vorschlag am Wortlaut des Blatts nachgesehen. Die Simulation mit ihrem eigenen Code nachgerechnet (`simulation/aufarbeitung/js_rechnen.js`): Ins Zahlenfeld getippte Werte werden nicht auf 0,5 °C gerundet. Milch 63,2 °C, Zugabe 45 min: Differenz 0,003 K (Anzeige 0,00); Zugabe 20 min: 0,39 K. 200 ml Milch: Vorzeichenwechsel zwischen 63,0 und 63,5 °C (Kipppunkt 63,5 °C). Astras Herleitung zum Kipppunkt (E4, P02) stimmt mit meiner überein.

## Entscheidung der TL (16.12.2026)

„alles wie empfohlen“:

| Nr. | Entscheidung | Anmerkung |
|:--|:--|:--|
| D1 bis D7 | ja | fachliche Korrekturen |
| D8 | ja, Variante B | |
| D9 | ja | |
| D10 | ja, Variante A | |
| D11 bis D14 | ja | |
| D15 | ja | ohne Astras Zusatzsätze; ein Satz für das Rechnen ohne Simulation steht in der Lösung zu g4 |
| D16, D17 | ja | als Gesprächsimpulse in den Hinweisen TL |
| D18 | später | erst nach dem Testlauf |

Umgesetzt in der Fassung vom 16.12.2026 (`ergebnisse/kaffee/fassung_2026-12-16/`, Wortlaut in `AENDERUNGEN_2026-12-16.md`).

## Fachliche Korrekturen (eindeutig, ich empfehle sie ohne Variante)

| Nr. | Stelle | Befund (Astra) | geprüft | Änderung |
|:--|:--|:--|:--|:--|
| D1 | Hinweise TL, Gesprächsimpuls zum Kipppunkt | „Nur Milch, die immer so warm wäre wie der Kaffee gerade, wäre zu jedem Zeitpunkt neutral.“ ist falsch. Gleich warme Milch verhindert nur den Sprung beim Zugießen; danach kühlt die größere Menge gemeinsam langsamer ab, früh ist also besser. (P12) | ja, mein Fehler | → „Bei keiner festen Milchtemperatur, solange der schwarze Kaffee abkühlt. Gleich warme Milch vermeidet nur den Sprung beim Zugießen. Danach kühlt mehr Flüssigkeit gemeinsam ab.“ |
| D2 | Lösung g4, Hinweise TL (Fehlvorstellungen) | „sie bestimmt nur, wie groß der Unterschied ist“ und „nicht wo er kippt“ widersprechen den eigenen Zahlen (63,0 °C bei 50 ml, 63,5 °C bei 200 ml). (P03) | ja | → „Mehr Milch lässt die schwarze Kurve unverändert. Nach dem Mischen kühlt die größere Menge aber langsamer ab, frühe Unterschiede halten länger. Deshalb steigt der Kipppunkt leicht.“ |
| D3 | Hinweise TL, Simulation | „bis die Temperaturdifferenz null ist (63,0 °C)“: Bei 63,0 °C zeigt die Seite 0,03 K, nicht null. (P07) | ja | → „bis die Differenz das Vorzeichen wechselt (zwischen 63,0 und 63,5 °C). Im Zahlenfeld lässt sich 63,2 °C eintippen; dann steht dort 0,00 K.“ |
| D4 | Blatt S. 3 (Hinweis) und Hinweise TL | „auf der letzten Seite“: Annahmen und die Ergebnisse von a bis f stehen auf der vorletzten Seite. (B26, X21) | ja | → „in der Selbstkontrolle am Ende“ |
| D5 | Erzählsatz vor e | „… und Tasse 2 bekommt ihre Milch“ steht vor e2, wo Tasse 2 noch schwarz ist. (H14) | ja | → „Nach 45 Minuten endet das Telefonat. Noch ist Tasse 2 schwarz.“ |
| D6 | Einleitung Tassenwärmer | „steht jetzt auf einem Tassenwärmer“, dann fragt h1 ohne Wärmer. (H17) | ja | → „Wieder Tasse 1 mit kalter Milch. Erst ohne Wärmer, dann mit konstantem $\dot{Q}_W$ ab dem Mischen; $kA$ bleibt gleich.“ |
| D7 | Lösung g5, b3, h4 | g5: Regel an feste Milchtemperatur und an das Ziel „nach 45 min möglichst warm“ binden (P11). b3: „$h \approx u$“ als Näherung kennzeichnen (Druckanteil vernachlässigt). h4: „In Wirklichkeit wächst $kA$ …“ → „Steigt $kA$ mit der Füllhöhe, sinkt der Endwert bei gleichem Wärmestrom.“ (X24) | ja | Präzisierungen nur in der Lösung |

## Verbesserungen auf dem Blatt (mit Empfehlung)

| Nr. | Stelle | alt → neu (Kern) | Grund | Länge | Empfehlung |
|:--|:--|:--|:--|:--|:--|
| D8 | g4 | **Variante A (Astra):** „Der Kipppunkt ist ein gewichtetes Mittel der Temperatur des schwarzen Kaffees. Späte Minuten zählen stärker. Was erwarten Sie nach c2) bei halbem $kA$? Was vermuten Sie bei doppelter Milchmenge? Prüfen Sie beides getrennt in der Simulation. Beginnen Sie jedes Mal mit den Standardwerten. Zugabe und Ablesung bleiben bei 45 min. Bei welcher Milchtemperatur wechselt die Differenz das Vorzeichen?“ · **Variante B (Claude, mit deiner Frage vorne):** „Wovon hängt dieser Kipppunkt ab? Er ist ein gewichtetes Mittel der Temperatur des schwarzen Kaffees während der Wartezeit; späte Minuten zählen stärker. Sagen Sie mit c2) voraus, was halbes $kA$ bewirkt, und vermuten Sie, was doppelt so viel Milch bewirkt. Prüfen Sie beides getrennt im Simulationstool: jeweils von den Standardwerten aus, Zugabe und Ablesung bei 45 min. Bei welcher Milchtemperatur wechselt die Differenz das Vorzeichen?“ | Die alte Fassung lässt an c2) ablesen, „welche Rolle die Milchmenge spielt“. Die schwarze Kurve enthält die Milch aber nicht, ihr kleiner Einfluss steckt in der Gewichtung. Zwei getrennte Proben mit Rückkehr zu den Standardwerten sind zu Hause eindeutig. | etwas länger | **B**: hält deine Ausgangsfrage, hat Astras Prüfaufbau |
| D9 | g5 | → „Ihr Mitbewohner möchte nach 45 min möglichst warm trinken. Wann raten Sie zur sofortigen Zugabe, wann zum Warten bis zum Schluss? Ist am Kipppunkt jeder Zeitpunkt gleich gut? Stellen Sie die Standardwerte ein und tippen Sie die Milchtemperatur aus g3) ins Zahlenfeld. Verschieben Sie nur die Zugabe auf 20 min und vergleichen Sie bei 45 min.“ | Ziel ausdrücklich; Zugabezeit und Ablesezeit getrennt; nach g4 sind Regler verstellt | länger | ja |
| D10 | f2 | **Variante A (Astra):** „Zeigen Sie durch Subtraktion zweier Energiebilanzen: [Zielformel]. Tipp: Zählen Sie zu jedem Kaffee von Anfang an seine Milch; die zweite Portion bleibt bis zum Zugießen im Kühlschrank. Was fällt beim Subtrahieren weg?“ · **Variante B (dein Vorschlag vom 15.12.):** „Berechnen Sie aus $Q_1$ und $Q_2$ den Temperaturunterschied der fertigen Milchkaffees.“ | „Am Ende ist in beiden Tassen dasselbe“ kann man als „gleiche Energie“ lesen. A ist kürzer und eindeutig; B ist am kürzesten, verlangt aber nicht mehr, die gleiche Anfangsenergie zu begründen. | kürzer | **A** |
| D11 | h4 | → „Wovon hängt der Endwert aus h2) ab, wovon nicht? Ändern Sie gegenüber h3) jeweils nur eine Größe: Welcher Endwert folgt bei halbem $kA$? Was ändert mehr Milchkaffee (größeres $m c_p$) am Endwert und am Verlauf?“ | Beide Proben starten jetzt von h3; vorher war der Bezug offen | etwa gleich | ja |
| D12 | b3, c2 | b3: „Welcher Term beschreibt das Zugießen der Milch …“ → „Welcher Term in (1) erfasst Milch beim Eintritt in die Tasse? Warum fehlt er hier?“ · c2: „zu jeder Zeit“ → „während des Abkühlens“ | Bezug zu Gleichung (1); die Lösung gilt nur abschnittsweise | gleich | ja |
| D13 | Erzählsätze vor b und f | vor b → „Jetzt kühlen beide Tassen ab. In Tasse 1 ist Milchkaffee, in Tasse 2 bis zum Zugießen schwarzer Kaffee.“ · vor f: zweiten Satz streichen („Das klären die Wärmen …“); die Frage trägt allein | kürzer, gleiche Wirkung | kürzer | ja |
| D14 | Kontrollseite | b3: „$\dot{H}_{zu}$ gehört nicht in die DGL“ → „Beim Abkühlen ist $\dot{H}_{zu} = 0$.“ · g: „Kipppunkt 63,2 °C. Halbes $kA$ allein 71,0 °C, doppelte Milchmenge allein 63,5 °C. Darunter sofort, darüber am Schluss, genau am Kipppunkt beide Randzeiten.“ Diagnose: „Milch aus g3), Zugabe bei 20 min: bei 45 min ist Tasse 2 etwa 0,4 K kälter.“ · h: „Halbes $kA$: 80 °C. Mehr Inhalt allein: weiter 50 °C, nur langsamer.“ | passend zu D8, D9, D11 | etwa gleich | ja |
| D15 | QR-Kasten nach e | „Simulation zu Teil e“ → „Simulation zu e, g4 und g5“. Astra schlägt zusätzlich zwei Sätze für das Rechnen ohne Simulation vor. | Die Seite wird jetzt dreimal gebraucht. Die Zusatzsätze würde ich in die Lösung stellen (zu Hause gibt es die Seite ja). | gleich | ja, ohne Zusatzsätze |

## Hinweise TL (nur Ergänzungen, Blatt unverändert)

| Nr. | Was | Empfehlung |
|:--|:--|:--|
| D16 | Gesprächsimpuls „Könnten wir die 0,4 K mit den Thermometern aus dem Experiment entscheiden?“ (Nein, die Ablesebereiche überlappen.) (P10) und die 70-°C-Falle mit den drei Werten 56,78 / 56,69 / 57,55 °C (sofort, nach 5 min, nach 45 min) (P05) | ja |
| D17 | Astras Variante für Schnelle (Q01): gleiche warme Milch, nur die Dauer des Telefonats ändern (5 statt 45 min: Kipppunkt 77,9 °C) | ja, als Zusatzimpuls |

## Länge

| Nr. | Frage | Empfehlung |
|:--|:--|:--|
| D18 | Astras Kürzungsplan „Satz A“ (E8: Lernziele, Ausgangssituation, Gegeben, Weg, a bis i knapper) für acht Seiten | **noch nicht.** Erst D1 bis D15 umsetzen und neu bauen; D10, D12, D13 sparen Zeilen, D8, D9 kosten welche. Bleibt es bei neun Seiten, neun lassen bis nach dem Testlauf. Astra sagt selbst: „Lieber neun Seiten als eine gestrichene Begründung oder eine unbrauchbare Kontrolle.“ |

## Nicht übernehmen (Astra rät selbst ab oder es lohnt nicht)

- Werte von g und h aus der Gegeben-Tabelle in die Abschnittseinleitungen verschieben (X05): erst, wenn gekürzt werden muss.
- Lernziele umformulieren (X02): erst bei D18.
- Einleitung zu i ändern (H18): Die jetzige verbindet mit der Geschichte („Bisher hatten beide Tassen einen Deckel“).
- Ersatz für die Badewanne (E6): Astra empfiehlt keinen.
