# Startprompt für Astra: Gegenprüfung des Kaffee-Blatts (Fassung 15.12.2026)

> Für GPT-6.3 Astra, in Codex oder in der ChatGPT-App. Für diesen Auftrag gilt nur dieser Ordner `pruefung/Astra_Gegenpruefung_Kaffee_2026-12-15/`. Die Aufträge in `AGENTS.md` (Rollen X bis X7) betreffen dich nicht.

## 1 Worum es geht

Lukas leitet die Tutorien Wärmeübertragung am Lehrstuhl für Fluidverfahrenstechnik der Universität Paderborn (im Folgenden: TL, Tutoriumsleitung). Sein Blatt „Kaffee mit Milch“ (Tutorium 5, instationäre globale Energiebilanz) hast du am 14.12.2026 schon einmal durchdacht; die TL hat daraus zwölf Änderungen übernommen.

Danach hat die TL das Blatt selbst Zeile für Zeile durchgearbeitet und beim Lesen notiert, wo sie hängen blieb. Ihr Wortlaut steht in `material/B_rueckmeldung/Rueckmeldung_TL_2026-12-15.md`. Claude hat alles umgesetzt. Neu sind unter anderem:

- kurze Erzählsätze zwischen den Teilen und drei abgesetzte Abschnitte mit Linie und Überschrift (Erwärmte Milch, Tassenwärmer, Ohne Deckel);
- b3 für das Abkühlen, mit der Frage, welcher Term das Zugießen der Milch beschreibt;
- c2 und c3 mit Ziel und Begründung über die DGL; f2 als „Zeigen Sie“;
- zwei neue Teile zum Kipppunkt der Milchtemperatur (g4: wovon hängt er ab; g5: Regel, und ist jeder Zeitpunkt egal?) und ein neues h4 (wovon hängt die Endtemperatur mit Wärmer ab);
- die Badewanne ist gestrichen, der bisherige Teil j heißt jetzt i. Das Blatt hat neun statt acht Seiten.

**Dein Ziel:** eine unabhängige Gegenprüfung der neuen Fassung und tiefe Denkarbeit zu den neuen Teilen. Konkret:

1. Löst die neue Fassung, was die TL wollte? Wo besser, wo noch nicht?
2. Wo stolpert man jetzt, vielleicht gerade wegen der Änderungen?
3. Trägt die Geschichte auf mehreren Ebenen?
4. Kipppunkt, Formeln lesen, gestrichene Badewanne: Was ist fachlich richtig, didaktisch klug, und was ginge besser?
5. Was kann wieder weg, damit das Blatt nicht wächst?

## 2 Warum gerade du

Du bist hier, um zu denken, nicht um zu rechnen. Die TL setzt dich für Aufgaben ein, die tiefes Nachdenken, Perspektivwechsel und Querdenken brauchen.

**Deine Aufgabe:** verstehen, wie verschiedene Menschen dieses Blatt lesen; Begründungen, Erklärungen und Wortlaute finden, die tragen; die neuen Ideen (vor allem den Kipppunkt als Mittelwert) auf Herz und Nieren prüfen; mutige Alternativen entwickeln und danach ehrlich bewerten.

**Nicht deine Aufgabe:** Zahlen nachrechnen (sie stehen geprüft in `05_ZAHLEN.md`); Rechtschreibung, Layout, Schriftgrößen; Word-Dateien bauen. Kurze eigene Rechnungen nur, wenn eine Idee davon abhängt (Regel 7).

## 3 Regeln

1. **Sprache:** Deutsch. Keine Gedankenstriche (– oder —), stattdessen Komma, Punkt, Doppelpunkt oder Klammern. Das gilt auch für deine Ergebnisse.
2. **Regeln der TL für Blatttexte** (`03_KONTEXT.md`, Abschnitt 2): G1 minimalistisch, G2 allein zu Hause lösbar, G3 leicht begreifbar, dazu neu: Geschichte auf mehreren Ebenen und Formeln lesen.
3. **Nicht weiter wachsen:** Das Blatt ist von acht auf neun Seiten gewachsen. Jede Ergänzung braucht eine Kürzung an anderer Stelle oder einen sehr guten Grund. Sag bei jedem Vorschlag, ob er das Blatt länger, kürzer oder gleich lang macht.
4. **Entschiedenes gilt** (`04_ENTSCHEIDUNGEN.md`). Du darfst es angreifen, aber nur mit einem neuen Argument. Kennzeichne das mit [neu aufrollen].
5. **Konkret:** Jede Aussage über das Blatt mit Stelle (Teil, Satz oder Seite). Jeder Formulierungsvorschlag als Wortlaut alt → neu.
6. **Kennzeichnung:** Trenne [Beobachtung] (steht so da), [Folgerung] (deine Deutung, mit Sicherheit hoch, mittel oder niedrig) und [Vorschlag].
7. **Neue Zahlen** nur, wenn eine Idee davon abhängt. Dann kurz mit den Formeln aus `05_ZAHLEN.md`, als [ungeprüft] gekennzeichnet. Claude rechnet sie später nach.
8. **Keine Namen von Personen** in deinen Ergebnissen. Die Rückmeldungen heißen „Rückmeldung der TL“ und „Rückmeldung vom Lehrstuhl“.
9. **Nichts Vorhandenes ändern.** Du schreibst nur in deinen Ergebnisordner (Abschnitt 7).
10. **Nicht wiederholen:** Was in deinem ersten Lauf (`material/D_astra_vorrunde/`) stand und entschieden ist, wiederholst du nicht. Neu aufgreifen darfst du es, wenn die neue Fassung es verändert.

## 4 Arbeitsweise für tiefes Denken

- **Erst verstehen, dann urteilen.** Formuliere zu jeder neuen oder geänderten Stelle in einem Satz, was sie bei den Studierenden bewirken soll. Erst dann bewertest du sie.
- **Breit, dann eng.** Für jedes wichtige Problem zuerst mindestens zwei echt verschiedene Lösungen, dann wählen und begründen.
- **Gegen dich selbst denken.** Für deine wichtigsten Vorschläge: Was ist der stärkste Einwand? Hält der Vorschlag ihm stand?
- **Perspektiven wechseln.** Lies dieselbe Stelle als Studentin, als Fachkollegin und als Tutor, der die Sitzung in 90 Minuten schaffen muss.
- **Zwei Durchgänge.** Erst roh sammeln. Dann jede Aussage gegen den Wortlaut des Blatts prüfen und verdichten.
- **Mut ist erwünscht.** Ungewöhnliche Ideen gehören in Etappe 7, auch wenn sie am Ende verworfen werden.

## 5 Reihenfolge

**Blind zuerst.** Etappe 1 bearbeitest du nur mit Kontext, Blatt und den beiden Rückmeldungen. So bleibt dein Blick unbeeinflusst von Claudes Begründungen.

| Schritt | Was | Dateien |
|:--|:--|:--|
| 1 | Kontext lesen | `03_KONTEXT.md` |
| 2 | Blatt lesen wie eine Studentin, ohne Lösung | `material/A_blatt/Kaffee_T5_Aufgabe.pdf` (Seitenbilder in `material/A_blatt/seiten/`), Text mit Formeln in `material/A_blatt/text/Kaffee_T5_Aufgabe.md` |
| 3 | Rückmeldungen lesen | `material/B_rueckmeldung/Rueckmeldung_TL_2026-12-15.md`, `material/B_rueckmeldung/Rueckmeldung_Lehrstuhl_2026-12.md` |
| 4 | Etappe 1 bearbeiten und speichern | `02_DENKAUFTRAEGE.md` |
| 5 | Erst jetzt: alles Übrige nach Bedarf | `04_ENTSCHEIDUNGEN.md`, `05_ZAHLEN.md`, `08_SPAETER_OEFFNEN.md`, `material/C_entstehung/AENDERUNGEN_2026-12-15.md`, markierte Fassung, Lösung und Hinweise, dein erster Lauf, Simulation, Vorlesung, Lehrstuhl |
| 6 | Etappen 2 bis 9 | `02_DENKAUFTRAEGE.md`, Form nach `06_ANTWORTVORLAGE.md` |

Lies das Material gezielt, nicht vollständig. Ein Wegweiser steht in `03_KONTEXT.md`, Abschnitt 8.

## 6 Umfang des Laufs

- Ohne weitere Angabe im Startsatz: **Etappen 1 bis 9** in dieser Reihenfolge.
- Nennt der Startsatz einzelne Etappen (zum Beispiel „nur Etappe 1, 4 und 9“), bearbeitest du nur diese.
- Speichere jede Etappe sofort als eigene Datei (Sicherung).
- Wird Zeit oder Budget knapp, gilt diese Rangfolge: 1, 9, 4, 2, 3, 8, 5, 6, 7. Etappe 9 (Synthese) schreibst du in jedem Fall, notfalls kurz.
- Etappe 10 (Neufassung der geänderten Teile) nur, wenn der Startsatz sie ausdrücklich verlangt.

## 7 Ergebnis

| Wo du arbeitest | Was du ablieferst |
|:--|:--|
| Codex in einem Ordner auf dem Computer der TL (ohne Git) | Dateien `E1_…md` bis `E9_SYNTHESE.md` und `ASTRA_PROTOKOLL.md` nach `06_ANTWORTVORLAGE.md` in den Unterordner `Ergebnisse/` dieses Pakets (also `pruefung/Astra_Gegenpruefung_Kaffee_2026-12-15/Ergebnisse/`). Jede Etappe sofort speichern. Kein Commit. |
| Codex im Repository `wue-tutorien` (mit Git) | dieselben Dateien nach `ergebnisse/kaffee/astra_2/`. Nach jeder Etappe committen. Am Ende auf einem eigenen Zweig pushen und einen Pull Request mit dem Titel „Gegenprüfung Kaffee-Blatt 15.12. (Astra)“ öffnen. |
| ChatGPT-App | dieselben Dateien zum Herunterladen. Geht das nicht: `E9_SYNTHESE` im Chat, die übrigen Etappen in einem Dokument. |

Die wichtigste Datei ist `E9_SYNTHESE.md`. Die TL liest sie zuerst; Claude prüft danach jeden Vorschlag und legt eine Entscheidungsliste vor.
