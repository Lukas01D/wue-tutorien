# Astra-Prüfpaket Kaffee-Blatt (14.12.2026)

> Für die TL. Dieses Paket lässt GPT-6.3 Astra über das Kaffee-Blatt (Tutorium 5) nachdenken: wo Leserinnen und Leser stolpern, wie es klarer wird, welche anderen Wege und Ideen es gibt. Astra rechnet nicht nach; die Zahlen sind geprüft. Ziel ist ein besseres Blatt, das nicht länger wird.

## 1 Start in Codex auf dem Mac (empfohlen)

Das Paket liegt ausgepackt in `Documents/WÜ_Lernzentrum/pruefung/Astra_Pruefpaket_Kaffee_2026-12-14/` (dem Ordner des Codex-Projekts „WÜ Tutorium“).

1. In Codex das Projekt **WÜ Tutorium** öffnen, „Dieser Computer“.
2. Modell **GPT-6.3 Astra**, Denkstufe hoch oder sehr hoch. Den Dauerlauf (∞) beim ersten Lauf aus lassen.
3. Startsatz senden:

> Arbeite als Astra nach pruefung/Astra_Pruefpaket_Kaffee_2026-12-14/01_STARTPROMPT.md, Etappen 1 bis 8. Die Aufträge in AGENTS.md betreffen dich nicht.

4. Astra schreibt die Ergebnisse in den Unterordner `Ergebnisse/` des Pakets.
5. Claude Bescheid geben: „Astra ist fertig.“

**Alternative: Codex in der Cloud.** Repository `wue-tutorien`, Zweig `claude/astra-pruefpaket-kaffee` (nach dem Merge `main`), gleicher Startsatz. Dann schreibt Astra nach `ergebnisse/kaffee/astra/` und öffnet einen Pull Request.

## 2 Start in der ChatGPT-App

1. Unter dem Eingabefeld **GPT-6.3 Astra** wählen (siehst du den Power-Regler, findest du es unter „Advanced“).
2. Die ZIP-Datei des Pakets hochladen. Kann Astra sie nicht entpacken: stattdessen `99_KOMPAKT_ChatGPT.md` und `material/A_blatt/Kaffee_T5_Aufgabe.pdf` hochladen (alles Wichtige steht in diesen zwei Dateien).
3. Startsatz senden:

> Du bist Astra. Arbeite nach dem Startprompt (01_STARTPROMPT.md, in der Kompaktdatei Abschnitt 01), Etappen 1 bis 8. Liefere die Ergebnisse als Dateien zum Herunterladen.

4. Die Ergebnisdateien bei Claude anhängen.

## 3 Verbrauch steuern

Astra kann sehr lange denken; der Dauerlauf (∞) verbraucht laut OpenAI deutlich mehr. Wähle den Umfang über den Startsatz:

| Lauf | Zusatz im Startsatz | Verbrauch | Wann |
|:--|:--|:--|:--|
| Sparlauf | „nur Etappe 1 und 8“ | niedrig | schneller erster Blick: Stolperstellen und Synthese |
| ganzer Lauf (empfohlen) | „Etappen 1 bis 8“ | mittel | Normalfall |
| schrittweise | erst „nur Etappe 1“, dann in derselben Sitzung „weiter mit Etappe 2 und 3“ und so fort | verteilt | wenn du zwischendurch lenken willst |
| Dauerlauf (∞) | ganzer Lauf mit ∞ | hoch | nur wenn der erste Lauf zu flach war, oder für die Neufassung (Etappe 9) |

## 4 Was Astra bearbeitet

| Etappe | Thema |
|:--|:--|
| 1 | Stolperstellen: das Blatt blind lesen, mit fünf Brillen (Fachkollegin, solide Studentin, Student mit Lücken, Deutsch als Zweitsprache, Tutor) |
| 2 | Formulierungen und Bezeichnungen, als Wortlaut alt → neu |
| 3 | Aufbau, Umfang, roter Faden; zwei Gliederungen (Feinschliff und mutig) |
| 4 | andere Wege und bessere Erklärungen (ohne Exponentialfunktion, grafisch, Grenzfälle, Alltagsvergleiche) |
| 5 | Fehlvorstellungen und neue Zeilen für die Selbstkontrolle |
| 6 | quer gedacht: neue Aufgabenformen, Alltag und Klima, Testlauf mit einer Person aus der Zielgruppe |
| 7 | Gegenprobe: Stärken schützen, Vorab-Nachruf, fachlicher Einwand |
| 8 | Synthese: Top 10, zwei Wege, Fragen an dich mit Empfehlung |
| 9 | Neufassung des Blatts, nur auf Wunsch und erst nach deinen Entscheidungen |

## 5 Anmerkungen als Datei

Hast du die Anmerkungen vom Lehrstuhl als Datei (PDF oder Word mit Kommentaren, Fotos)? Dann vor dem Start in `material/B_rueckmeldung/` legen oder Claude anhängen. Astra liest sie nach dem blinden ersten Durchgang und beantwortet jede einzeln.

## 6 Weitere Fragen an Astra

`07_FRAGENKATALOG.md`: wie man Astra gut fragt (zehn Grundsätze mit Beispielen), Nachfragen nach dem ersten Lauf, kreative Fragen und Zusatzaufträge (Neufassung, Testlauf, Muster für alle Tutorien, Quizfragen).

## 7 Inhalt

| Datei oder Ordner | Inhalt | für wen |
|:--|:--|:--|
| `00_LIESMICH.md` | diese Anleitung | TL |
| `01_STARTPROMPT.md` | Auftrag, Regeln, Reihenfolge, Ergebnis | Astra |
| `02_DENKAUFTRAEGE.md` | die neun Etappen mit Denkwerkzeugen | Astra |
| `03_KONTEXT.md` | Kurs, Regeln G1 bis G3, Blatt im Überblick, Wegweiser durch das Material | Astra |
| `04_ENTSCHEIDUNGEN.md` | was entschieden ist und warum | Astra |
| `05_ZAHLEN.md` | geprüfte Werte und Formeln | Astra |
| `06_ANTWORTVORLAGE.md` | Form der Ergebnisse | Astra |
| `07_FRAGENKATALOG.md` | wie man Astra fragt, Nachfragen, Zusatzaufträge | TL |
| `08_SPAETER_OEFFNEN.md` | zwölf Beobachtungen aus der Vorbereitung, erst nach Etappe 1 | Astra |
| `99_KOMPAKT_ChatGPT.md` | alles Wichtige in einer Datei (für die ChatGPT-App) | Astra |
| `material/` | Blatt, Lösung, Hinweise, Messplan (PDF, Seitenbilder, Text); Rückmeldung; Entscheidungsprotokoll; Klausuranalyse; Vorlesung als Text; Lehrstuhl-Material; Simulation | Astra |
| `werkzeuge/paket_bauen.py` | baut Kompaktdatei und ZIP neu | Claude |

**Bewusst nicht enthalten:** die beiden Bücher zur Unterrichtsgestaltung und die Dossiers dazu, die private Notiz zu B22, Namen von Personen, die Bauskripte der Word-Dateien (die liegen im WÜ-Ordner im Arbeitsstand vom 12.11.2026).

## 8 Danach

Claude holt die Ergebnisse, rechnet neue Zahlen nach, bündelt alles zu einer Entscheidungsliste mit Empfehlung und setzt nach deiner Entscheidung um (Blatt, Lösung, Hinweise TL, bei Bedarf Simulation). Eine echte Testrechnung mit einer Person aus der Zielgruppe ersetzt Astra nicht; Etappe 6 bereitet sie vor.
