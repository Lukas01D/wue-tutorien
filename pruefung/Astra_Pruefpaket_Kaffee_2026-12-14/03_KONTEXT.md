# Kontext: Kurs, Blatt, Rahmen

## 1 Kurs und Zielgruppe

- **Vorlesung:** Wärmeübertragung, Pflichtveranstaltung im Modul Transportphänomene. Lehrstuhl für Fluidverfahrenstechnik (FVT), Universität Paderborn, Sommersemester. Bachelor, Maschinenbau und verwandte Studiengänge.
- **Tutorien:** acht Themen, je eine Sitzung von etwa 90 Minuten, meist einige Wochen nach der passenden Vorlesung. Nicht alle kommen in die Sitzung; deshalb muss jedes Blatt auch allein zu Hause funktionieren (Regel G2).
- **Tutorium 5:** Wärmebilanzen (instationär, global). Passende Vorlesung: Vorlesung 02, Folien 13 bis 20 (instationäre Wärmeleitung, Biot-Zahl) und Vorlesung 05, Folien 6 bis 10 (Energiebilanz, Kontrollvolumen). Den Wärmedurchgang mit $kA$ behandelt Vorlesung 05 ab Folie 22.
- **Neugestaltung:** Die TL entwickelt die Tutorien neu. Je Tutorium soll es eine Leitaufgabe nah am Alltag (oder an Klima und Erde) geben, im Aufbau angelehnt an Übungen und Altklausuren des Lehrstuhls. Die Kaffee-Aufgabe ist die erste neue Aufgabe und Vorbild für die weiteren. Was du hier herausfindest, wirkt also über dieses Blatt hinaus.

## 2 Regeln der TL für Tutoriumsblätter

| Regel | Inhalt |
|:--|:--|
| G1 | minimalistisch und überblickbar; das Blatt soll nicht „over designed und voll gepackt“ sein |
| G2 | auch ohne Anwesenheit, rein zu Hause lösbar; das gilt für jeden einzelnen Satz des Blatts |
| G3 | leicht begreifbar: einfach, ein Satz ein Gedanke, keine zu genauen Randinformationen |
| Verweise | nur wo sie zum Vertiefen helfen, dann als „Vorlesung XX, Folie XX“ |
| Annahmen | Die Studierenden sollen selbst überlegen, welche Annahmen gelten und wichtig sind. Die TL hält das für eine Grundkompetenz. |
| Hilfen | keine Hilfekarten (der TL zu „grundschulemäßig“); stattdessen am Ende eine Selbstkontrolle mit allen Ergebnissen und häufigen Fehlern |
| Aufbau | Seite 1: Grundlagen (Theorieteil, für alle Tutorien gedacht) und Lernziele. Dann Ausgangssituation (Text und Skizze, zum entspannten Hineindenken) mit Vorab-Frage. Dann Gegeben und Gesucht. Dann die Teilaufgaben. |
| Format | Formatvorlage des Lehrstuhls (Schrift, Größen, Kopf- und Fußzeile), siehe `material/F_lehrstuhl/Vorlage_Aufgabenstellungen_FVT.pdf` |
| Vorbilder | Lehrstuhl-Tutorium 3, Aufgabe 3, und Tutorium 6, Aufgabe 1; Altklausuren als grobe Orientierung (keine enge Schiene) |

## 3 Das Blatt im Überblick (Endfassung vom 12.11.2026)

Acht Seiten: sechs Aufgabenseiten und zwei Seiten Selbstkontrolle. Zehn Teile (a bis j) mit 28 Teilfragen, dazu die Vorab-Frage und fünf Fragen zum Experiment.

| Teil | Inhalt | Rolle im Bogen |
|:--|:--|:--|
| Grundlagen | allgemeine Energiebilanz (1), Wärmedurchgang (2), Lösungsweg der Differentialgleichung (3); sechs Lernziele im blauen Kasten | Werkzeug |
| Ausgangssituation | WG-Küche, zwei Tassen, Telefonat von 45 Minuten, Messung nach 10 Minuten; Abbildung 1; Vorab-Frage zum Ankreuzen mit Begründung | Vermutung |
| Gegeben, Gesucht | Wertetabelle; Gesucht als Frage; „Der Weg“ durch die Teile; Hinweis zum Rechnen und zur Selbstkontrolle | Plan |
| a (a1, a2) | Annahmen sammeln; Mischtemperatur | Rechnung |
| b (b1 bis b3) | Bilanzraum einzeichnen; Temperaturprofil skizzieren; Bilanz vereinfachen | Rechnung |
| c (c1 bis c3) | Form der Differentialgleichung; Lösung; Endwert | Rechnung |
| d | $kA$ aus der Messung | Rechnung |
| e (e1 bis e3) | beide Temperaturen nach 45 Minuten; Auflösung der Vorab-Frage; danach QR-Code zur Simulation | Auflösung |
| f (f1 bis f3) | abgegebene Wärmen; Zusammenhang mit dem Temperaturunterschied; Denkfehler des Mitbewohners | Erklärung |
| g (g1 bis g4) | erwärmte Milch: Vorhersage, Rechnung, Kipppunkt, Regel | Übertragung |
| h (h1 bis h3) | Tassenwärmer | Übertragung |
| i (i1, i2) | Badewanne: zwei Wege, Energievergleich | Übertragung |
| j (j1 bis j4) | ein Experiment zur Verdunstung entwerfen (Hausaufgabe) | Übertragung |
| Experiment | zwei Tassen mit Deckel, Messtabelle, Fragen 1 bis 5 vor und nach der Messung | Prüfung des Modells |
| Selbstkontrolle | Annahmen 1 bis 6; Ergebnisse je Teil mit Spalte „Wenn es nicht passt“ (typische Fehler und der Wert, der dabei herauskommt); Beispielwerte zum Experiment; Kurzantworten | Selbstkontrolle |

Begleitende Dateien (alle in `material/A_blatt/`): Lösung (22 Seiten), Hinweise für die Tutoriumsleitung (10 Seiten, mit Ablauf und typischen Fehlern), Blatt mit Ergebnissen (rote Ergebnisse nach jeder Teilaufgabe), Messplan für die eigene Messung im Januar 2027.

## 4 Wie das Blatt genutzt wird

- **Im Tutorium** (90 Minuten, Schätzung der Hinweise TL): Vorab-Frage mit Strichliste; das Experiment läuft nebenher; a bis e gemeinsam und zu zweit; eine Rechenrunde; Simulation; Messung und Auswertung an der Tafel; f mit zweiter Strichliste und der Frage „Was hat Sie umgestimmt oder bestärkt?“; zweite Umfrage, dann g; h und i für Schnelle, sonst als Hausaufgabe; j als Hausaufgabe (in der nächsten Sitzung werden zwei Entwürfe verglichen). Die Hinweise TL nennen auch, was bei Zeitnot zuerst wegfällt.
- **Zu Hause:** das ganze Blatt allein, mit der Selbstkontrolle am Ende (Regel G2). Ohne eigenes Experiment gibt es Beispielwerte.

## 5 Simulation

Eine eigene Website rechnet mit den Werten des Blatts: <https://waermeuebertragung-kaffee.qarri196.chatgpt.site/>. Sie zeigt beide Tassen als Kurven, einen Kasten mit den Temperaturen und dem Unterschied und Säulen der abgegebenen Wärme. Auf dem Blatt steht sie als QR-Code nach Teil e, mit dem Satz: „Stimmt die Simulation mit Ihrer Rechnung überein, ist nur die Rechnung bestätigt, nicht das Modell. Das prüft nur das Experiment.“ Mehr in `material/G_simulation/`. Die Simulation selbst ist nicht Gegenstand dieses Pakets; Ideen, die dem Blatt dienen, sind willkommen.

## 6 Stand der Werte

- $kA$ stammt aus einer angenommenen Messung (72 °C nach 10 Minuten) und ist vorläufig. Die TL misst im Januar 2027 selbst; dann werden die Werte ersetzt.
- Die Beispielwerte des Experiments sind mit dem Modell berechnet (einschließlich vorgewärmter Tasse), bis echte Messwerte vorliegen.
- Alle Zahlen: `05_ZAHLEN.md`.

## 7 Was bisher geprüft wurde und was nicht

| Wann | Was |
|:--|:--|
| Oktober 2026 | sechs unabhängige Prüfrollen (Claude) und eine Gegenprüfung durch Codex; alle Zahlen nachgerechnet; Abnahme nach der Umsetzung |
| November 2026 | Überarbeitung in zwei Zweigen (B nach zwei Büchern zur Unterrichtsgestaltung); Entscheidungen B01 bis B24 und Rückmeldungen R01 bis R26 der TL; Freigabe am 12.11.2026 |
| Dezember 2026 | Rückmeldung vom Lehrstuhl (siehe unten) |

**Noch nie geprüft:** wie ein Mensch, der das Blatt nicht kennt, es beim ersten Lesen versteht. Genau dort setzt die Rückmeldung an, und genau dort setzt dieses Paket an.

**Rückmeldung vom Lehrstuhl (Dezember 2026), Kern:** Der Bogen (Vermutung, Rechnung, Erklärung) und die Selbstkontrolle mit typischen Fehlern gefallen. Vieles betrifft einzelne Formulierungen. Zum Teil gab es Verständnisprobleme; die Abschnitte sollen nachgeschärft werden. Nachgerechnet wurde nicht. Vorschlag: eine Person aus der Zielgruppe das Blatt testweise rechnen lassen. Wortlaut: `material/B_rueckmeldung/`.

## 8 Wegweiser durch das Material

| Ordner | Inhalt | Wann lesen |
|:--|:--|:--|
| `A_blatt/` | Blatt als PDF, Seitenbilder (`seiten/`), Text mit Formeln (`text/`); Lösung, Hinweise TL, Blatt mit Ergebnissen, Messplan | Blatt sofort; alles andere nach Etappe 1 |
| `B_rueckmeldung/` | Wortlaut der Rückmeldung; Platz für Anmerkungen als Datei | Wortlaut sofort; Anmerkungen nach Etappe 1 |
| `C_entstehung/` | Entscheidungsprotokoll (alle Entscheidungen mit Grund); Klausuranalyse des Lehrstuhls zu instationären globalen Bilanzen | nach Bedarf, ab Etappe 3 |
| `E_vorlesung/` | Foliensatz 05 (Bilanzierung, Wärmedurchgang) und 02 (instationär, Biot-Zahl) als Text; Formelsammlung 2026; ein handschriftliches Vorlesungsbeispiel (Aufbau: gegeben, gesucht, Skizze, Annahmen, Lösung) | für Bezeichnungen und Rechenweise der Vorlesung |
| `F_lehrstuhl/` | altes Tutorium 5 des Lehrstuhls; Vorbilder Tutorium 3 und 6; Übungen 6 und 7; Übersicht Klausuraufgaben; Lernziele Tutorium 5; Strukturvorlage; Formatvorlage | für Vergleich und Passung zum Lehrstuhl |
| `G_simulation/` | Kurzbeschreibung und zwei Bildschirmfotos | bei Bedarf |

**Lesehinweis für die Texte in `A_blatt/text/`:** Sie sind aus den Word-Dateien umgewandelt. Kursive Sternchen und Tabellen in HTML stammen aus der Umwandlung, nicht vom Blatt. Maßgeblich für das Aussehen sind PDF und Seitenbilder.
