# Kontext: Kurs, Blatt, Rahmen, Verlauf

## 1 Kurs und Zielgruppe

- **Vorlesung:** Wärmeübertragung, Pflichtveranstaltung im Modul Transportphänomene. Lehrstuhl für Fluidverfahrenstechnik (FVT), Universität Paderborn, Sommersemester. Bachelor, Maschinenbau und verwandte Studiengänge.
- **Tutorien:** acht Themen, je eine Sitzung von etwa 90 Minuten, meist einige Wochen nach der passenden Vorlesung. Nicht alle kommen in die Sitzung; deshalb muss jedes Blatt auch allein zu Hause funktionieren (Regel G2).
- **Tutorium 5:** Wärmebilanzen (instationär, global). Passende Vorlesung: Vorlesung 02, Folien 13 bis 20 (instationäre Wärmeleitung, Biot-Zahl) und Vorlesung 05, Folien 6 bis 10 (Energiebilanz, Kontrollvolumen). Den Wärmedurchgang mit $kA$ behandelt Vorlesung 05 ab Folie 22.
- **Neugestaltung:** Die TL entwickelt die Tutorien neu. Je Tutorium soll es eine Leitaufgabe nah am Alltag geben, im Aufbau angelehnt an Übungen und Altklausuren des Lehrstuhls. Die Kaffee-Aufgabe ist die erste und Vorbild für die weiteren. Was du hier herausfindest, wirkt also über dieses Blatt hinaus.

## 2 Regeln der TL für Tutoriumsblätter

| Regel | Inhalt |
|:--|:--|
| G1 | minimalistisch und überblickbar; das Blatt soll nicht überladen sein |
| G2 | auch ohne Anwesenheit, rein zu Hause lösbar; das gilt für jeden einzelnen Satz des Blatts |
| G3 | leicht begreifbar: einfach, ein Satz ein Gedanke, keine zu genauen Randinformationen |
| Geschichte (neu, 15.12.2026) | Die Teilaufgaben sollen eine sinnvolle und relevante Geschichte erzählen, auf mehreren Ebenen. Beim Lesen soll man immer wissen, in welcher Situation man gerade ist. |
| Formeln lesen (neu, 15.12.2026) | Die Studierenden sollen an Formeln ablesen, wovon ein Ergebnis abhängt, nicht nur Zahlen einsetzen. |
| Verweise | nur wo sie zum Vertiefen helfen, dann als „Vorlesung XX, Folie XX“ |
| Annahmen | Die Studierenden sollen selbst überlegen, welche Annahmen gelten und wichtig sind. Die TL hält das für eine Grundkompetenz. |
| Hilfen | keine Hilfekarten; stattdessen am Ende eine Selbstkontrolle mit allen Ergebnissen und häufigen Fehlern |
| Aufbau | Seite 1: Grundlagen und Lernziele. Dann Ausgangssituation mit Vorab-Frage, Gegeben, Gesucht, dann die Teilaufgaben, dann Experiment und Selbstkontrolle. |
| Format | Formatvorlage des Lehrstuhls, siehe `material/F_lehrstuhl/Vorlage_Aufgabenstellungen_FVT.pdf` |

## 3 Das Blatt im Überblick (Fassung vom 15.12.2026)

Neun Seiten: sechs Aufgabenseiten, eine Seite Experiment, zwei Seiten Selbstkontrolle. Neun Teile (a bis i).

| Teil | Inhalt | Rolle in der Geschichte |
|:--|:--|:--|
| Grundlagen | allgemeine Energiebilanz (1), Wärmedurchgang (2), Lösungsweg der Differentialgleichung (3); sechs Lernziele im blauen Kasten | Werkzeug |
| Ausgangssituation | WG-Küche, zwei Tassen, Telefonat von 45 Minuten, Messung nach 10 Minuten; Abbildung 1; Vorab-Frage zum Ankreuzen | Vermutung |
| Gegeben, Gesucht | Wertetabelle; Gesucht als Frage; „Der Weg“ durch die Teile; Hinweis zum Rechnen und zur Selbstkontrolle | Plan |
| a (a1, a2) | Annahmen sammeln; Mischtemperatur | Modell, Mischen |
| Erzählsatz | „Ab jetzt kühlen die Tassen ab …“ | Übergang |
| b (b1 bis b3) | Bilanzraum; Temperaturprofil; Bilanz für das Abkühlen vereinfachen, Frage nach dem Term für das Zugießen | Gleichung |
| c (c1 bis c3) | Form der DGL; Lösung mit Anfangsbedingung; Endwert mit der DGL begründen | Lösung |
| Erzählsatz, d | $kA$ aus der Messung | Messen |
| Erzählsatz, e (e1 bis e3) | beide Milchkaffees nach 45 Minuten; Auflösung der Vorab-Frage; danach QR-Code zur Simulation | Auflösung |
| Erzählsatz, f (f1 bis f3) | abgegebene Wärmen; „Zeigen Sie“: Unterschied allein aus den Wärmen; Denkfehler des Mitbewohners | Erklärung |
| Abschnitt **Erwärmte Milch**, g (g1 bis g5) | Vorhersage; Rechnung; Kipppunkt; wovon der Kipppunkt abhängt (Simulation); Regel und „ist jeder Zeitpunkt egal?“ (Simulation) | Übertragen 1: Milchtemperatur |
| Abschnitt **Tassenwärmer**, h (h1 bis h4) | Zeit bis Trinktemperatur; Bilanz mit Wärmer; Wärmer für 50 °C Endwert; wovon der Endwert abhängt | Übertragen 2: Quelle in der Bilanz |
| Abschnitt **Ohne Deckel**, i (i1 bis i4) | ein Experiment zur Verdunstung entwerfen (Hausaufgabe) | Übertragen 3: Annahme aufgeben |
| Experiment | zwei Tassen mit Deckel, Messtabelle, Fragen 1 bis 5 | Prüfung des Modells |
| Selbstkontrolle | Annahmen 1 bis 6; Ergebnisse je Teil mit „Wenn es nicht passt“; Beispielwerte; Kurzantworten | Selbstkontrolle |

Begleitende Dateien (alle in `material/A_blatt/`): Lösung (25 Seiten), Hinweise für die Tutoriumsleitung (11 Seiten), Blatt mit Ergebnissen (rote Ergebnisse nach jeder Teilaufgabe), Messplan für die eigene Messung im Januar 2027, und je eine markierte Fassung von Blatt und Hinweisen (gelb: was sich am 15.12. geändert hat, Kennungen T1 bis T18).

## 4 Verlauf

| Wann | Was |
|:--|:--|
| Oktober 2026 | sechs unabhängige Prüfrollen (Claude), Gegenprüfung durch Codex; alle Zahlen nachgerechnet |
| November 2026 | Überarbeitung nach zwei Büchern zur Unterrichtsgestaltung; Entscheidungen der TL; Freigabe am 12.11.2026 (acht Seiten) |
| Anfang Dezember 2026 | Rückmeldung vom Lehrstuhl: Bogen und Selbstkontrolle gefallen; einzelne Formulierungen und Abschnitte schwer verständlich (`material/B_rueckmeldung/Rueckmeldung_Lehrstuhl_2026-12.md`) |
| 14.12.2026 | Erster Astra-Lauf (Etappen 1 bis 8, Ergebnisse in `material/D_astra_vorrunde/`). Die TL entschied Ä1 bis Ä12 und L1 bis L4, alle umgesetzt (acht Seiten). |
| 15.12.2026 | Die TL hat die Fassung vom 14.12. selbst durchgearbeitet und ihre Gedanken beim Lesen notiert (`material/B_rueckmeldung/Rueckmeldung_TL_2026-12-15.md`). Claude hat alles umgesetzt (T1 bis T18): neue Fassung, jetzt neun Seiten. **Diese Fassung prüfst du.** |
| Januar 2027 | eigene Messung der TL (Messplan); danach werden die vorläufigen Werte ersetzt |
| danach | Testlauf mit einer Person aus der Zielgruppe, die laut denkt |

**Noch nie geprüft:** ob die neuen Teile (Erzählsätze, Abschnitte, b3 mit dem Zugießen, g4, g5, h4) beim ersten Lesen verstanden werden, und ob die Geschichte jetzt trägt.

## 5 Wie das Blatt genutzt wird

- **Im Tutorium** (90 Minuten, Schätzung der Hinweise TL): Vorab-Frage mit Strichliste; das Experiment läuft nebenher; a bis e gemeinsam und zu zweit; Simulation; Messung und Auswertung an der Tafel; f mit zweiter Strichliste; zweite Umfrage, dann g; g3 bis g5 und h für Schnelle, sonst als Hausaufgabe; i als Hausaufgabe.
- **Zu Hause:** das ganze Blatt allein, mit der Selbstkontrolle am Ende. Ohne eigenes Experiment gibt es Beispielwerte.

## 6 Simulation

Eine eigene Website rechnet mit den Werten des Blatts: <https://waermeuebertragung-kaffee.qarri196.chatgpt.site/>. Neu: g4 und g5 schicken die Studierenden dorthin. Was die Seite kann, steht in `material/G_simulation/Simulation_Kurzbeschreibung.md`; die Seite selbst liegt als Datei daneben.

## 7 Stand der Werte

- $kA$ stammt aus einer angenommenen Messung (72 °C nach 10 Minuten) und ist vorläufig.
- Die Beispielwerte des Experiments sind mit dem Modell berechnet, bis echte Messwerte vorliegen.
- Alle Zahlen, auch die neuen zu g4, g5 und h4: `05_ZAHLEN.md`.

## 8 Wegweiser durch das Material

| Ordner | Inhalt | Wann lesen |
|:--|:--|:--|
| `A_blatt/` | Blatt als PDF, Seitenbilder (`seiten/`), Text mit Formeln (`text/`); Lösung, Hinweise TL, Blatt mit Ergebnissen, Messplan; markierte Fassungen | Blatt sofort; alles andere nach Etappe 1 |
| `B_rueckmeldung/` | Rückmeldung der TL vom 15.12. (Wortlaut); Rückmeldung vom Lehrstuhl (Dezember) | beide sofort |
| `C_entstehung/` | Änderungslisten 14.12. und 15.12. (mit Wortlaut alt → neu und Claudes Begründungen); Entscheidungsliste zum ersten Astra-Lauf; Entscheidungsprotokoll; gestrichene Badewanne; Klausuranalyse | nach Etappe 1 |
| `D_astra_vorrunde/` | deine Ergebnisse vom 14.12. (E1 bis E8) | nach Etappe 1, nur überfliegen: nichts wiederholen, was dort schon steht und entschieden ist |
| `E_vorlesung/` | Foliensätze als Text, Formelsammlung 2026, ein Vorlesungsbeispiel | für Bezeichnungen und Rechenweise der Vorlesung |
| `F_lehrstuhl/` | altes Tutorium 5, Vorbilder, Übungen, Klausurübersicht, Lernziele, Vorlagen | für Passung zum Lehrstuhl |
| `G_simulation/` | Kurzbeschreibung, Seite als Datei, zwei Bildschirmfotos | ab Etappe 4 |

**Lesehinweis für `A_blatt/text/`:** aus den Word-Dateien umgewandelt. Sternchen, HTML-Tabellen und Formeln in TeX stammen aus der Umwandlung. Maßgeblich für das Aussehen sind PDF und Seitenbilder.
