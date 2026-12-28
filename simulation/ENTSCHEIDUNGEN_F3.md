# Entscheidungen zur Kaffee-Simulation, Fassung 3

> Vermerk vom 28.12.2026 (Claude): Die Entscheidungen zu Fassung 3 bleiben als Beleg stehen. Für die heutige schlanke Seite gelten die späteren Entscheidungen in `simulation/AENDERUNG_2026-11-10.md`, `simulation/AENDERUNG_2026-11-11.md` und `simulation/AENDERUNG_2026-12-28.md`; aufgehoben sind dort unter anderem D3 (Sperre über 30 °C), die Fragen und Aufträge und die Werte 30 ml und 60 min. Weiter gültig: G1, R1, L1, Q1.

> Beleg der Lehrplanung: Die KI (Claude) schlägt vor und begründet, die Tutoriumsleitung (TL, Lukas) entscheidet. Angelegt am 08.11.2026 zum Konzeptstopp (`simulation/KONZEPT_F3.md`), wird bis zum Ende der Sitzung nachgeführt. Quellen: L1 = Dossier Tulodziecki, Herzig, Blömeke (2017), L2 = Dossier Tulodziecki, Herzig, Grafe (2019), Kennungen und Seiten wie in den Dossiers (Seiten im Buch vor einem wörtlichen Zitat prüfen); externe Quellen wie in `KONZEPT_F3.md`, Anhang D (alle selbst geöffnet am 08.11.2026). Entscheidung der TL zum Konzept am 08.11.2026 im Chat: „D1 bis D10 wie empfohlen“, dazu die Punkte T1 bis T3 unten.

## 1 Bereits entschieden (TL)

| Kennung | Vorschlag | Quelle | Kosten | Empfehlung | Entscheidung der TL | Grund | Datum |
|:--|:--|:--|:--|:--|:--|:--|:--|
| G1 | Gestaltungsregel: minimalistisch und überblickbar, nicht überladen; gilt auch für die Seite | Regel der TL | weniger Funktionen | | gilt | Blatt und Seite überblickbar halten | 08.11.2026 |
| G2 | Regel: Tutorium auch ohne Anwesenheit lösbar; die Seite setzt nichts voraus, was nur im Tutorium da ist | Regel der TL | Beispielwerte nötig | | gilt | Selbstlernen zu Hause | 08.11.2026 |
| B09 | Simulation nach der eigenen Rechnung, mit Kernsatz | L2 C0.1 (S. 116, 117, 119), C2.4 (S. 231 f., 236), E2.5; L1 S3 (S. 134, 151) | keine Sitzungszeit | nach Teil f | geändert: **nach e, vor f**; die Säulen werfen die Frage auf, die f beantwortet | „Simulation dann, wenn man die mathematische Erkenntnis hat“ | 08.11.2026 |
| B05 | Simulationswerte sind keine Messwerte | L2 E2.1, E5 (S. 30, 228) | keine | übernehmen | übernommen | drei Ebenen trennen | 08.11.2026 |
| B12 | Messung, Rechnung und Simulation in einem Diagramm | L1 V1 (S. 185 bis 187); L2 C3.2 (S. 236, 323), E2.7 | etwa 3 min (Blatt) | übernehmen; Seite legt Messpunkte dazu | übernommen | Kern der drei Ebenen | 08.11.2026 |
| B21, Z3 | Kleine Auswertung; Vortest und Umfrage vor g live im Tutorium | L1 L17; L2 C2.11 (S. 145 bis 150) | etwa 2 min | übernehmen | übernommen; die Seite sammelt keine Daten | Strichlisten an der Tafel | 08.11.2026 |
| B24 | Arbeitsteilung, Versuch nie durch die Simulation ersetzen | L1 V3 (S. 159, 166, 190, 202, 352); L2 C3.1 (S. 30 f., 122) | Organisation | übernehmen | geändert: Rechenrunde, Tafel als gemeinsames Medium; die Seite braucht keine Sammelfunktion | „super cool didaktisch und interaktiv“ | 08.11.2026 |
| SE1 | Gestaltung | Entwürfe A, B, C, Variante 0 | | Fassung 2 empfahl C | **Optik A „Messprotokoll“**, dazu das Beste aus allen vier, geprüft an Büchern und Regeln; die sinnvollste Reglergestaltung | Entscheidung 17:03 | 08.11.2026 |
| SE2 | Regler | | | | Milchtemperatur, Zugabe, Kaffee bei $t_0$, Raum, $kA$; Frage, ob etwas fehlt | Entscheidung 17:03 | 08.11.2026 |
| SE3 | Kurslink zum Teilen der Messwerte | L2 C2.9 (S. 205, 248) | | | entfällt | Tafel ist das gemeinsame Medium (B24) | 08.11.2026 |
| SE4 | eigene Messpunkte | L1 S2 (S. 186 f.); L2 C3.2 | | | ein schlichtes Eingabefeld je Tasse | | 08.11.2026 |
| SE5 | Sprachen | L2 C2.10 (S. 258, 275) | | | Deutsch und Englisch wie bisher | ausländische Studierende (E3) | 08.11.2026 |
| SE6 | Standardwerte | | | | an einer Stelle, mit Test gegen `werte.py` | Januar-Messung ändert nur diese Stelle | 08.11.2026 |

## 2 Vorschläge dieser Fassung (Leitlinien des Auftrags und Fragen D1 bis D10)

| Kennung | Vorschlag | Quelle | Kosten | Empfehlung | Entscheidung der TL | Grund | Datum |
|:--|:--|:--|:--|:--|:--|:--|:--|
| P01 | Zweck-Satz oben, ohne Antwort: „Die Seite klärt, welche Tasse nach einer Stunde wärmer ist und warum.“ | L2 C2.3 (S. 228, 231 f.), D1 S1 (S. 231) | eine Zeile | übernehmen | übernommen mit dem Konzept | Freigabe zum Bau ohne Einwand | 08.11.2026 |
| P02 | Vorhersage mit Grund vor den Kurven; drei typische Gründe oder eigener Satz | L1 S1 (S. 158 bis 160, 201); L2 C2.2 (S. 66, 117) | etwa 30 s | übernehmen, Grund Pflicht (D5) | übernommen mit dem Konzept | Freigabe zum Bau ohne Einwand | 08.11.2026 |
| P03 | „Gedacht nach Teil e“; vor dem Festhalten nur die Startkarte | L2 C0.1 (S. 116, 119); L1 S3 (S. 134, 151) | keine | übernehmen | übernommen mit dem Konzept | Freigabe zum Bau ohne Einwand | 08.11.2026 |
| P04 | Warum-Frage zu den Säulen mit drei Erklärungen; Rückmeldung mit Begründung erst nach der Antwort; keine Punkte, keine Uhr | L1 S1, S5 (S. 251, 182, 99); L2 C2.8 (S. 101, 146, 229) | etwa 2 min | übernehmen | übernommen mit dem Konzept | Freigabe zum Bau ohne Einwand | 08.11.2026 |
| P05 | Annahmenzeile unter dem Diagramm; Bereich „Modell“ mit Bilanz, Lösung, Prüfwerten aus d1 und d2, Grenzen | L2 C2.3 (S. 33, 194, 228), D1 S6, S8 | Lesezeit gering | übernehmen | übernommen mit dem Konzept | Freigabe zum Bau ohne Einwand | 08.11.2026 |
| P06 | Kernsatz wörtlich nach Leitlinie 6; mit eigenen Werten aus e als „stimmen überein“ oder „weicht ab“ | L2 C0.2 (S. 228, 231 f.), C2.4 (S. 231 f., 236) | keine | übernehmen | übernommen mit dem Konzept | Freigabe zum Bau ohne Einwand | 08.11.2026 |
| P07 | Eigene Messpunkte über die Kurven; Beispielwerte des Blatts einblendbar als „berechnet, vorläufig, keine Messung“ | L1 S2 (S. 186 f.), V1 (S. 185 bis 187); L2 C3.2 (S. 236), D1 S9; G2; B05 | etwa 2 min | übernehmen | übernommen mit dem Konzept | Freigabe zum Bau ohne Einwand | 08.11.2026 |
| P08 | Zwei Regler sichtbar, Ausgangswerte als ruhige Gruppe; drei Aufträge „erst vermuten, dann prüfen“ | L1 S4 (S. 147, 49, 52, 54, 118); L2 B7 (S. 120) | Vertiefung, keine Pflicht | übernehmen (D1, D8) | übernommen mit dem Konzept | Freigabe zum Bau ohne Einwand | 08.11.2026 |
| P09 | Direktbeschriftung, gleiche Farben in Kurven und Säulen, Klammer $Q_2 - Q_1$ hervorgehoben, keine Zierelemente | L2 C2.6 (S. 104, 138, 285 f.), C2.7 (S. 31, 139 f.); EU; NNg | keine | übernehmen | übernommen mit dem Konzept | Freigabe zum Bau ohne Einwand | 08.11.2026 |
| P10 | Schlussfrage zum Medium mit „Gedanken dazu“ nach der eigenen Antwort | L1 S6 (S. 188); L2 D1 S15 (S. 120, 229) | etwa 1 min | übernehmen | übernommen mit dem Konzept | Freigabe zum Bau ohne Einwand | 08.11.2026 |
| P11 | Offline als eine Datei, DE und EN, WCAG 2.2 AA, Bedeutung nie nur über Farbe | L2 C2.10 (S. 258, 275); WCAG 1.4.1 | wie Fassung 2 | übernehmen | übernommen mit dem Konzept | Freigabe zum Bau ohne Einwand | 08.11.2026 |
| P12 | Medienprofil im Konzept; Vortest und Nachtest im Tutorium, nicht auf der Seite | L2 C2.1 (S. 34 bis 38, 124 f., 127 bis 129), C2.11 (S. 145 bis 150) | keine | übernehmen | übernommen mit dem Konzept | Freigabe zum Bau ohne Einwand | 08.11.2026 |
| D1 | Ausgangswerte (Kaffee, Raum, $kA$, Milchmenge) zugeklappt mit Zusammenfassungszeile | G1; Mayer Kohärenz (d = 0,86); Beamer-Bild | keine | zugeklappt | wie empfohlen | | 08.11.2026 |
| D2 | Milchmenge als vierter Ausgangswert (ändert den Unterschied stark, den Kipppunkt kaum) | SE2 (Frage der TL) | ein Regler | ja | wie empfohlen | | 08.11.2026 |
| D3 | Milchtemperatur über 30 °C erst nach der Vermutung in Auftrag 3 (nach g3) | L1 S3 (S. 134, 151: Neuigkeitswert); L2 C0.1 (S. 119); Z3 | Hinweis am Regler | ja | wie empfohlen | | 08.11.2026 |
| D4 | Zahlen an den Säulen erst nach der Antwort in 02 | L2 C0.1 (S. 119: Programme nur Werkzeug in der Lösungsphase); L1 S3 | keine | ja | wie empfohlen | | 08.11.2026 |
| D5 | Grund Pflicht; ϑ₁ und ϑ₂ aus e freiwillig; Feld „etwa … K“ entfällt | L2 C2.2 (S. 66), D1 S2; L1 S1 (S. 201) | etwa 20 s | ja | wie empfohlen, präzisiert: Grund Pflicht, per Tipp aus typischen Gründen wählbar; Freitext freiwillig | | 08.11.2026 |
| D6 | ln-Ansicht für Versuch 1, schlank, ohne Ausgleichsgerade | Blatt Versuch 1; L2 C2.5 (S. 231) | gering | behalten | wie empfohlen | | 08.11.2026 |
| D7 | Kein Knopf „aus den Messwerten übernehmen“; Ausgangswerte von Hand | L2 C0.1 (S. 119); G1 | keine | kein Knopf | wie empfohlen | | 08.11.2026 |
| D8 | Drei Aufträge: Milch mit Raumtemperatur, Zeitpunkt, erwärmte Milch nach g3 | L1 S4 (S. 147, 49) | Vertiefung | alle drei | wie empfohlen; Auftrag 1 bleibt, Vertiefung gekennzeichnet (T1) | Auftrag 1 deckt sich mit der Austrittsfrage (Nachtest) | 08.11.2026 |
| D9 | Speichern nur im Browser des Geräts, nichts senden; „Von vorn“ | L2 C2.9 (S. 205, 248) | keine | ja | wie empfohlen | | 08.11.2026 |
| D10 | Gestaltungssynthese nach Abschnitt 3 bestätigen | Abschnitt 3 | | bestätigen | wie empfohlen | | 08.11.2026 |

## 2a Entscheidungen der TL zum Konzept (08.11.2026, nach dem Konzeptstopp)

| Kennung | Vorschlag | Quelle | Kosten | Empfehlung | Entscheidung der TL | Grund | Datum |
|:--|:--|:--|:--|:--|:--|:--|:--|
| T1 | Vertiefung (drei Aufträge) auf der Seite und im Text für die Hinweise als „nach dem Tutorium oder zu Hause“ kennzeichnen; Auftrag 1 bleibt | Hinweise, Abschnitt „Kleine Auswertung“ (Austrittsfrage „Die Milch hat Raumtemperatur …“, richtig Tasse 1, um 2,6 K); L2 C2.11 (S. 145 bis 150) | eine Zeile | | so entschieden (Vorgabe der TL) | Auftrag 1 deckt sich mit der Austrittsfrage; der Nachtest soll nicht vorweggenommen werden | 08.11.2026 |
| T2 | Nummerierung: Pflichtweg war 01, 02, 03, 05 (04 war die Vertiefung) | Frage der TL | keine | **durchgehend 01 bis 04 für den Pflichtweg** (01 Vorhersage, 02 Warum?, 03 Messung dazulegen, 04 Zum Schluss); die Vertiefung folgt danach ohne Nummer als „Weiterdenken: nach dem Tutorium oder zu Hause“ | umgesetzt nach Wahl der TL („erklären oder durchgehend nummerieren“) | Nummern zeigen nur den Pflichtweg; die Vertiefung ist sichtbar kein Schritt der Sitzung (passt zu T1) | 08.11.2026 |
| T3 | D5 genauer: Grund Pflicht, per Tipp aus typischen Gründen wählbar, Freitext freiwillig | L2 C2.2 (S. 66, 117) | keine | | so entschieden | schnell im Hörsaal, trotzdem ein Grund | 08.11.2026 |
| H1 | Kurzantwort 1 der Kontrollseite und Beispielwerte | eigener Befund | | Halbsatz im Blatt | im Blatt bereits korrigiert (TL) | | 08.11.2026 |
| H2 | Absatz „Stand der Seite“ in den Hinweisen ersetzen | eigener Befund | | Text in `simulation/HINWEISE_TEXT_F3.md` | erledigt die TL nach dem Merge | | 08.11.2026 |

## 3 Gestaltungssynthese (SE1), je Element

Bestand: A „Messprotokoll“, B „Kaffeehaus“, C „Hörsaal“, 0 = Fassung 2. Vergleich mit Bildern in `KONZEPT_F3.md`, Anhang A; Bilder des Musters in `simulation/bildschirmfotos/f3_entwurf/`. Entscheidung der TL über D10.

| Kennung | Vorschlag (Wahl) | Quelle | Kosten | Empfehlung | Entscheidung der TL | Grund | Datum |
|:--|:--|:--|:--|:--|:--|:--|:--|
| GS01 | Grundton A: Papier `#f6f3ea`, Karte `#fffdf8`, Tinte `#1c1f24`, Tintenblau `#1d4f91` | SE1; WCAG 1.4.3 (Text 16,3:1), 1.4.11 | Farben aus A | A | bestätigt (D10) | wie empfohlen | 08.11.2026 |
| GS02 | Textschrift IBM Plex Sans (A) statt Fira Sans; Atkinson (C) verworfen wegen Null mit Strich | SE1; DESIGN_ENTWUERFE Abschnitt 4 | Schriften neu teilen | A | bestätigt (D10) | wie empfohlen | 08.11.2026 |
| GS03 | Zahlen in IBM Plex Mono (A): springen beim Ziehen nicht | MS (Wert sichtbar halten) | gering | A | bestätigt (D10) | wie empfohlen | 08.11.2026 |
| GS04 | Laptop und Beamer: Schritte links, Diagramm rechts und angeheftet (A, Beamer-Befund Fassung 2) | Mayer räumliche Nähe (d = 0,82); WCAG 2.4.11 | gering | A | bestätigt (D10) | wie empfohlen | 08.11.2026 |
| GS05 | Handy: eine Spalte, Regler direkt unter dem Diagramm, kein Anheften (Lehre aus C; weniger Code als Fassung 2) | WCAG 1.4.10, 2.4.11; Mayer Kohärenz (0,86) | spart Code | übernehmen | bestätigt (D10) | wie empfohlen | 08.11.2026 |
| GS06 | Ablauf als nummerierte Abschnitte 01 bis 04 für den Pflichtweg (A; nach T2), Vertiefung ohne Nummer, keine eigene Schrittleiste | Mayer Signalisierung (0,69), Segmentierung (0,67); G1 | keine | A ohne Leiste | bestätigt (D10) | wie empfohlen | 08.11.2026 |
| GS07 | Auswahl als ganze Zeile, 48 px hoch, runder Marker (B, C) auf Formularlinien (A) | WCAG 2.5.8; Apple 44 pt; Android 48 dp | gering | B/C in A | bestätigt (D10) | wie empfohlen | 08.11.2026 |
| GS08 | Eingabefeld mit Unterstrich 2 px auf getöntem Feld (A) | WCAG 1.4.11 (Rand 15,6:1) | keine | A | bestätigt (D10) | wie empfohlen | 08.11.2026 |
| GS09 | Kernzahlen als Messwertzeile (A) mit großen Zahlen (C), Unterschied in Tintenblau | Signalisierung; Beamer-Bilder C | gering | A + C | bestätigt (D10) | wie empfohlen | 08.11.2026 |
| GS10 | Raster 10 und 5, kein Millimeterraster | NNg (Daten-Tinte); Ablesen von Messpunkten | keine | übernehmen | bestätigt (D10) | wie empfohlen | 08.11.2026 |
| GS11 | Kurven 3 px (Handy 2,5 px); Tasse 1 braun durchgezogen, Tasse 2 schwarz gestrichelt, Raum grau gepunktet | WCAG 1.4.1, 1.4.11 (Tasse 1 6,7:1, Raum 4,8:1) | keine | übernehmen | bestätigt (D10) | wie empfohlen | 08.11.2026 |
| GS12 | Direktbeschriftung halbfett in Kurvenfarbe; Legende nur für Punktformen | EU (Direct labelling); L2 C2.6 | keine | übernehmen | bestätigt (D10) | wie empfohlen | 08.11.2026 |
| GS13 | Säulen bei der Warum-Frage statt neben dem Diagramm; Farben wie die Kurven; Klammer $Q_2 - Q_1$ blau | L2 C2.6; Mayer räumliche Nähe | gering | übernehmen | bestätigt (D10) | wie empfohlen | 08.11.2026 |
| GS14 | Reglerspur als Lineal mit beschrifteten Hauptmarken (A) | MS (Skalenmarken und Wert für genaue Werte); PF (Min und Max zeigen) | gering | A | bestätigt (D10) | wie empfohlen | 08.11.2026 |
| GS15 | Reglerbedienung von C: Griff 22 × 38 px in 48 px Fläche, Plus und Minus 48 × 48 px, Zahlenfeld, Tastatur nach APG | WCAG 2.5.7, 2.5.8, 2.5.5; Apple; Android; APG; PF | gering | C in A | bestätigt (D10) | wie empfohlen | 08.11.2026 |
| GS16 | Keine Reiter; ein aufklappbarer Bereich „Modell“ | G1; Mayer Kohärenz | spart Code | übernehmen | bestätigt (D10) | wie empfohlen | 08.11.2026 |
| GS17 | Ein gefüllter Hauptknopf je Schritt (Weiß auf Tintenblau 8,1:1), sonst Rahmenknöpfe (A) | WCAG 1.4.3, 1.4.11 | keine | A | bestätigt (D10) | wie empfohlen | 08.11.2026 |
| GS18 | Fokus 3 px Tintenblau mit Abstand (A), nie verdeckt | WCAG 2.4.7, 2.4.11 | keine | A | bestätigt (D10) | wie empfohlen | 08.11.2026 |
| GS19 | Eckig, ohne Schatten (A) | G1; L2 C2.6 (keine Zierelemente) | keine | A | bestätigt (D10) | wie empfohlen | 08.11.2026 |
| GS20 | Rückmeldung als blaue Kante auf Hellblau (A; Text 14,2:1) | Mayer Signalisierung | keine | A | bestätigt (D10) | wie empfohlen | 08.11.2026 |

## 4 Von Claude verworfen (mit Grund)

| Kennung | Verworfener Vorschlag | Grund | Datum |
|:--|:--|:--|:--|
| V01 | Entwurf C als Ganzes (Empfehlung des Entwurfsberichts) | SE1 entschieden für Optik A; aus C bleiben Reglerbedienung und Zahlengröße | 08.11.2026 |
| V02 | Millimeterraster von A | Nicht-Daten-Tinte, unruhig (eigener Befund des Entwurfsberichts); Raster 10 und 5 reicht zum Ablesen | 08.11.2026 |
| V03 | Kästchen als Auswahl (A) | legen Mehrfachauswahl nahe | 08.11.2026 |
| V04 | Anheften des Diagramms am Handy (Fassung 2) | Regler direkt unter dem Diagramm passen mit Kernzahlen bei 390 × 844 in ein Bild; spart Sonderfälle (X5N-01) | 08.11.2026 |
| V05 | Schrittleiste (A, C) | doppelt zu den nummerierten Abschnitten (Redundanz, G1) | 08.11.2026 |
| V06 | Bilanzraum-Skizze, Wärmestrom-Ansicht, Vergleichslauf, CSV, Trinkzeit, kalter Becher, $kA_1$ relativ, Milch für Tasse 2 bei Raumtemperatur | G1; L2 E5 (nicht möglichst viele Funktionen, S. 120); nicht für die Fragen der Seite nötig | 08.11.2026 |
| V07 | $kA$-Voreinstellungen (Glas, Pappe, Edelstahl, Thermobecher) und Wahl der $kA$-Quelle | G1; Deckel ist jetzt im Blatt; ein Regler $kA$ mit Anzeige „entspricht … °C nach 10 min“ genügt | 08.11.2026 |
| V08 | Feld „Unterschied etwa … K“ auf der Startkarte | nach Teil e bekannt; die Wahl mit Grund trägt die Vorhersage (G1) | 08.11.2026 |
| V09 | Becher (Wärmekapazität) als Schalter | Teil entfallen; nur Satz unter „Grenzen“ (Startprompt 2.2) | 08.11.2026 |

## 5 Bauentscheidungen von Claude (bestätigt am 08.11.2026)

Abweichungen vom Konzept beim Bau (08.11.2026), mit Grund; Einzelheiten in `simulation/BAU_BERICHT_F3.md`, Abschnitt 3.

| Kennung | Vorschlag (umgesetzt) | Quelle | Kosten | Empfehlung | Entscheidung der TL | Grund | Datum |
|:--|:--|:--|:--|:--|:--|:--|:--|
| A1 | du-Form durchgehend, auch in 02 bis 04 und den Aufträgen (Konzept stellenweise „ihr“) | G2; Kernsatz Leitlinie 6 in du-Form | keine | bestätigen | ja (Bestätigung der TL im Chat: „A1 bis A9 ja“) | allein zu Hause passend, einheitlich | 08.11.2026 |
| A2 | Kernsatz mit eigenen Werten nur bei den Werten des Blatts; „stimmen überein“ bis 0,1 K | L2 C2.4 (S. 231 f., 236); P06 | keine | bestätigen | ja (Bestätigung der TL im Chat: „A1 bis A9 ja“) | Rundung auf zwei Stellen bleibt unter 0,03 K | 08.11.2026 |
| A3 | Überschriften für 03 und 04 | Mayer Signalisierung (d = 0,69); WCAG 1.3.1 | keine | bestätigen | ja (Bestätigung der TL im Chat: „A1 bis A9 ja“) | Gliederung für Bildschirmleser | 08.11.2026 |
| A4 | Plausibilitätshinweis bei Messwerten; Sprung „Zum Diagramm ↑“ am Handy | L2 C2.9 (S. 205, 248) | gering | bestätigen | ja (Bestätigung der TL im Chat: „A1 bis A9 ja“) | Messwerte prüfen; kurzer Weg zum Diagramm | 08.11.2026 |
| A5 | Bühne am Laptop scrollt in sich, wenn sie höher als der Bildschirm wird | WCAG 2.4.11 | keine | bestätigen | ja (Bestätigung der TL im Chat: „A1 bis A9 ja“) | untere Regler sonst erst am Seitenende | 08.11.2026 |
| A6 | Reglerbereiche (Milch 2 bis 80 °C, vor Auftrag 3 bis 30 °C; Zugabe 1 bis 180 min; Kaffee 60 bis 95 °C; Raum 10 bis 30 °C; kA 0,05 bis 0,80 W/K; Milch 10 bis 100 ml) | Fassung 2; L2 D1 S5 | keine | bestätigen | ja (Bestätigung der TL im Chat: „A1 bis A9 ja“) | physikalisch sinnvolle Bereiche | 08.11.2026 |
| A7 | Legendenzeichen ○ □ ● ■ aus Plex Math | Zeichenprüfung des Baus | keine | bestätigen | ja (Bestätigung der TL im Chat: „A1 bis A9 ja“) | Plex Sans hat sie nicht | 08.11.2026 |
| A8 | Rückmeldung c beginnt mit „Nein.“ | L1 S5 (S. 251) | keine | bestätigen | ja (Bestätigung der TL im Chat: „A1 bis A9 ja“) | klare Rückmeldung mit Begründung | 08.11.2026 |
| A9 | kein Verweis „ohne Vorhersage aufdecken“ | G1 | keine | bestätigen | ja (Bestätigung der TL im Chat: „A1 bis A9 ja“) | am Beamer genügt eine beliebige Vorhersage | 08.11.2026 |
| A10 | Begleitmaterial der Fassung 2 entfernt (`simulation/kurzkarte/`, `simulation/EINSATZ_TUTORIUM.md`); Ersatz `simulation/HINWEISE_TEXT_F3.md` | SE3 (Kurslink entfällt); Startprompt 3 („Entferntes vollständig entfernen“) | keine | bestätigen | ja, mit einer Ausnahme: ein schlanker QR-Code nur mit der Adresse bleibt (Q1) | beschrieben Kurslink, QR-Code und Fragen der Fassung 2 | 08.11.2026 |
| A11 | Messwerte: eine fehlende Messung als „x“ eintragen (Reihenfolge des Messblatts bleibt erhalten) | SE4; Messblatt des Blatts | keine | zur Kenntnis | zur Kenntnis (keine Entscheidung nötig) | beim Bau ergänzt, nach der Bestätigung von A1 bis A9 beim Nachprüfen gefunden | |

## 6 Entscheidungen der TL nach dem Bau (08.11.2026)

| Kennung | Vorschlag | Quelle | Kosten | Empfehlung | Entscheidung der TL | Grund | Datum |
|:--|:--|:--|:--|:--|:--|:--|:--|
| Q1 | QR-Code nur mit der Adresse der Seite (ohne Kurslink, ohne Kurzkarte) als SVG und PNG: `simulation/qr/QR_Kaffee_Simulation.svg`, `.png`, erzeugt mit `simulation/qr/qr_erzeugen.py` (segno, Fehlerkorrektur M, schwarz auf weiß; Lesen mit OpenCV bei 160, 300 und 600 px geprüft) | Ausnahme zu A10 | gering | | so entschieden (Vorgabe der TL) | Folie oder Tafel im Tutorium; die Adresse bleibt bei Fassung 3 gleich | 08.11.2026 |
| V1 | Veröffentlichung von Fassung 3 | `simulation/VEROEFFENTLICHUNG.md`, Abschnitt 2 | | | zuerst privat prüfen, dann die öffentliche Fassung 2 ersetzen | | 08.11.2026 |
| X6 | Befunde der Prüfung X6 (Codex): X6-01 Neustart stellt die Sperre wieder her, X6-02 Entscheidungsprotokoll, X6-03 ln-Beschriftung, X6-04 Modell-Link erst mit Ziel | `simulation/X6_CODEX_PRUEFUNG.md`; Antwort `simulation/X6_ANTWORT.md` | gering | übernehmen | alle vier übernehmen; für X6-01 einen Browsertest ergänzen | Sperre gilt auch für die nächste Gruppe | 08.11.2026 |
| V2 | Zugang der Prüf-Site mit Fassung 3 | Nachweis Codex (`simulation/VEROEFFENTLICHUNG_NACHWEIS.md`, Zweig `codex/kaffee-f3-veroeffentlichung`, af3e334) | | | öffentlich für alle (ändert V1 Schritt 1): „beide öffentlich für alle sichtbar bitte“ | | 08.11.2026, 22:09 |
| L1 | Einfügung eines Bot-Erkennungs-Skripts durch Cloudflare in die Auslieferung (1 114 Bytes, durch die CSP der Seite blockiert) | `simulation/LIVE_ABNAHME.md`, Fassung 3 | keine | so lassen | so lassen, keine Änderung bei Sites | harmlos, weil die CSP es blockiert | 08.11.2026 |
| F1 | Freigabe von Fassung 3 nach Live-Abnahme (Claude) und Gerätetest am iPhone (TL, bestanden) | `simulation/LIVE_ABNAHME.md`; `simulation/ABNAHME_IPHONE.md` | | freigeben | **freigegeben** | Live-Abnahme bestanden, Gerätetest iPhone bestanden | 08.11.2026, 22:24 |
| V3 | Zugang der Prüfadresse nach dem Austausch der Hauptadresse | `simulation/LIVE_ABNAHME.md`, Nachtrag | | | wieder öffentlich (Fassung 3), nach der Live-Abnahme der Hauptadresse | | 08.11.2026, 22:34 |
| R1 | **Regel der TL:** Veröffentlichungen in wue-tutorien sind immer öffentlich, ohne private Zwischenstufe; ersetzt V1 | `simulation/VEROEFFENTLICHUNG.md`, Abschnitt 2 (angepasst) | entfällt: private Prüf-Site | | gilt | | 09.11.2026 |
| V4 | Veröffentlichung über GitHub Pages (eigenes öffentliches Repository `kaffee-simulation`) statt über ChatGPT Sites; neuer QR-Code in `simulation/qr/` | `simulation/VEROEFFENTLICHUNG.md` | einmalig: Repository anlegen; neuer QR-Code auf dem Blatt | eigenes Repository, weil `wue-tutorien` Lösungen enthält | über GitHub, mit neuem QR-Code; Gestaltung als Arbeitsauftrag an den Chat des Blatts | keine KI-Zugänge nötig, GitHub ist allgemein anerkannt | 28.12.2026 |
