# Astra-Gegenprüfung Kaffee-Blatt (15.12.2026)

> Für die TL. Astra prüft die neue Fassung vom 15.12.2026 gegen deine Rückmeldung und denkt die neuen Teile tief durch: Geschichte auf mehreren Ebenen, Kipppunkt, Formeln lesen, was mit der Badewanne verloren ging, und wie das Blatt wieder auf acht Seiten käme. Astra rechnet nicht nach; die Zahlen sind geprüft.

## 1 Start in Codex auf dem Mac (empfohlen)

Das Paket liegt ausgepackt in `Documents/FVT/WÜ_Lernzentrum/pruefung/Astra_Gegenpruefung_Kaffee_2026-12-15/`.

**Wichtig:** Du hast den Ordner `WÜ_Lernzentrum` nach `Documents/FVT/` verschoben. Zeigt das Codex-Projekt „WÜ Tutorium“ noch auf den alten Ort, findet Codex das Paket nicht. Dann in Codex ein Projekt mit dem Ordner `Documents/FVT/WÜ_Lernzentrum` anlegen (oder das alte Projekt auf diesen Ordner umstellen).

1. In Codex das Projekt mit dem Ordner `Documents/FVT/WÜ_Lernzentrum` öffnen, „Dieser Computer“.
2. Modell **GPT-6.3 Astra**, Denkstufe hoch oder sehr hoch. Den Dauerlauf (∞) beim ersten Lauf aus lassen.
3. Startsatz senden:

> Arbeite als Astra nach pruefung/Astra_Gegenpruefung_Kaffee_2026-12-15/01_STARTPROMPT.md, Etappen 1 bis 9. Arbeite nur in diesem Ordner, ohne Git. Die Aufträge in AGENTS.md betreffen dich nicht.

4. Astra schreibt die Ergebnisse in den Unterordner `Ergebnisse/` des Pakets.
5. Claude Bescheid geben: „Astra ist fertig.“

**Alternative: Codex in der Cloud.** Repository `wue-tutorien`, Zweig `claude/astra-pruefpaket-kaffee` (nach dem Merge `main`), gleicher Startsatz ohne „ohne Git“. Dann schreibt Astra nach `ergebnisse/kaffee/astra_2/` und öffnet einen Pull Request.

## 2 Start in der ChatGPT-App

1. **GPT-6.3 Astra** wählen.
2. Die ZIP-Datei des Pakets hochladen. Kann Astra sie nicht entpacken: stattdessen `99_KOMPAKT_ChatGPT.md` und `material/A_blatt/Kaffee_T5_Aufgabe.pdf` hochladen.
3. Startsatz senden:

> Du bist Astra. Arbeite nach dem Startprompt (01_STARTPROMPT.md, in der Kompaktdatei Abschnitt 01), Etappen 1 bis 9. Liefere die Ergebnisse als Dateien zum Herunterladen.

4. Die Ergebnisdateien bei Claude anhängen.

## 3 Verbrauch steuern

| Lauf | Zusatz im Startsatz | Verbrauch | Wann |
|:--|:--|:--|:--|
| Sparlauf | „nur Etappe 1, 4 und 9“ | niedrig | blinder Blick, Kipppunkt und Synthese |
| ganzer Lauf (empfohlen) | „Etappen 1 bis 9“ | mittel | Normalfall |
| schrittweise | erst „nur Etappe 1 und 2“, dann in derselben Sitzung „weiter mit 3 und 4“ und so fort | verteilt | wenn du zwischendurch lenken willst |
| Dauerlauf (∞) | ganzer Lauf mit ∞ | hoch | nur wenn der erste Lauf zu flach war |

## 4 Was Astra bearbeitet

| Etappe | Thema |
|:--|:--|
| 1 | blind lesen, mit vier Brillen (Studentin, Student allein zu Hause, Fachkollegin, Tutor) |
| 2 | deine Rückmeldung Punkt für Punkt: gelöst? je zwei Alternativen |
| 3 | die Geschichte auf mehreren Ebenen: Drehbuch, Erzählsätze, Relevanz, Ende |
| 4 | der Kipppunkt, tief gedacht: Mittelwert, die Falle mit der 70-°C-Milch, entdecken statt verraten, Bild, Grenzfälle, neue Fehlvorstellungen |
| 5 | Formeln lesen als roter Faden; h4; Zeitkonstante |
| 6 | was mit der Badewanne verloren ging, und ob etwas zurück soll |
| 7 | quer gedacht: Wette, Entscheidungskarte, Fehlerjagd, Klausurvariante; und welche Fragen du Astra noch stellen solltest |
| 8 | Rotstift (zurück auf acht Seiten), Stärken schützen, Gegenprobe, Vorab-Nachruf |
| 9 | Synthese: Top 10, Kürzungsplan, Fragen an dich mit Empfehlung |
| 10 | Neufassung der geänderten Teile, nur auf Wunsch |

## 5 Was im Paket liegt

| Datei oder Ordner | Inhalt |
|:--|:--|
| `01_STARTPROMPT.md` | Auftrag an Astra |
| `02_DENKAUFTRAEGE.md` | die Etappen mit allen Denkfragen |
| `03_KONTEXT.md` | Kurs, Regeln, Blatt, Verlauf, Wegweiser |
| `04_ENTSCHEIDUNGEN.md` | was entschieden ist (bis heute) |
| `05_ZAHLEN.md` | alle Zahlen, auch die neuen zu g4, g5, h4 |
| `06_ANTWORTVORLAGE.md` | Form der Ergebnisse |
| `07_FRAGENKATALOG.md` | für dich: wie man Astra fragt, Nachfragen, Zusatzaufträge |
| `08_SPAETER_OEFFNEN.md` | Claudes eigene Zweifel, für Astra erst nach Etappe 1 |
| `material/` | Blatt (auch markiert), Lösung, Hinweise, Messplan; deine Rückmeldung und die vom Lehrstuhl; Änderungslisten; Astras erster Lauf; gestrichene Badewanne; Vorlesung; Lehrstuhl; Simulation als Datei |
| `Ergebnisse/` | hier schreibt Astra hinein |
| `99_KOMPAKT_ChatGPT.md` | alles Wichtige in einer Datei für die ChatGPT-App |

## 6 Danach

Wenn Astra fertig ist: Claude liest `E9_SYNTHESE.md` und die übrigen Etappen, prüft jeden Vorschlag am Blatt, rechnet neue Zahlen nach und legt dir eine Entscheidungsliste mit Empfehlung vor. Erst dann wird wieder umgesetzt.
