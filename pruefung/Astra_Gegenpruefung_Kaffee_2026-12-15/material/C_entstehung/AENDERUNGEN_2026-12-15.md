# Tutorium 5, Kaffee mit Milch: Änderungen vom 15.12.2026

Grundlage: Rückmeldung der Tutoriumsleitung (TL) vom 15.12.2026 zur Fassung vom 14.12.2026 (nach Astra).
Umgesetzt von Claude. Alle neuen Zahlen kommen aus `werte.py` mit dem unveränderten Modell `kaffee_modell.py` und sind unabhängig nachgerechnet (Skript `rechnung_1215/neu_rechnen.py`).

| Dokument | 14.12. | 15.12. |
|:--|:--|:--|
| Aufgabe | 8 Seiten | 9 Seiten |
| Aufgabe mit Ergebnissen | 8 | 9 |
| Lösung | 23 | 25 |
| Hinweise TL | 10 | 11 |
| Messplan | 5 | 5 (nur „Teil j“ heißt jetzt „Teil i“) |

Die markierte Fassung (`Kaffee_T5_Aufgabe_markiert.pdf`, `Kaffee_T5_Hinweise_TL_markiert.pdf`) zeigt nur die Änderungen dieser Runde gelb, mit Kennung [T1] bis [T18]. Gestrichenes steht unten.

## 1. Deine Punkte und was daraus wurde

| Punkt | Deine Rückmeldung (kurz) | Umsetzung | Kennung |
|:--|:--|:--|:--|
| b3 | Mit $\dot{H}_{zu}$ oder ohne? Passt die Lösungstabelle? Sagen, was „vereinfachen“ heißt. Kennzeichnen, dass es nur ums Abkühlen geht. | Aufgabe sagt jetzt: nur das Abkühlen, Terme streichen und begründen, dann $dU = m c_p dT$ und Gleichung (2) einsetzen. Neue Frage: Welcher Term beschreibt das Zugießen, warum fehlt er? Lösung zeigt: Das Zugießen ist ein Enthalpiestrom von wenigen Sekunden; über diese Sekunden summiert, ergibt er genau das Mischen aus a2. | T4 |
| zwischen den Teilen | Kurze Sätze, in welcher Situation man gerade ist | Vier kursive Erzählsätze vor b, d, e und f | T3, T7, T8, T9 |
| c2 | Was meint Anfangsbedingung? Was ist das Ziel? | Ziel zuerst („eine Formel $T(t)$ für jede Zeit“), Anfangsbedingung erklärt („Temperatur zu Beginn des Abkühlens“), dann die Frage nach $T_0$ je Tasse. Lösung erklärt, wozu die Anfangsbedingung dient. | T5 |
| c3 | Begründen anhand der DGL? | „Begründen Sie mit der DGL aus b3): Was gilt für $dT/dt$, wenn sich die Temperatur nicht mehr ändert?“ | T6 |
| f2 | Ziel unklar, Satz „Bilanzieren Sie … auch vor der Zugabe“ unverständlich, lieber weg | Satz gestrichen. Jetzt eine „Zeigen Sie“-Aufgabe mit der Zielformel und einem Tipp in Alltagssprache. Davor ein Erzählsatz, warum (Energieerhaltung gegen Unterschied). | T9, T10 |
| g2 | Klarstellen, welche Temperaturen gemeint sind | „beide Milchkaffees nach 45 Minuten: $\vartheta_1$ in Tasse 1 (Milch zu Beginn) und $\vartheta_2$ in Tasse 2 direkt nach dem Zugießen“ | T12 |
| g3 | Kurz lassen oder ausformulieren? „egal zu welchem Zeitpunkt“ | Leicht ausformuliert: „Dann ist es egal, ob die Milch sofort oder erst nach 45 Minuten hineinkommt.“ Nicht übernommen: „zu jedem Zeitpunkt“, denn das stimmt nicht (siehe 3.). Daraus wurde g5. | T13, T15 |
| neu: Einflussgrößen des Kipppunkts | Welche Parameter beeinflussen den Kipppunkt? Formeln lesen | Neues g4 (ersetzt das alte g4): Der Kipppunkt ist ein Mittelwert der Temperatur des schwarzen Kaffees in der Wartezeit; an der Lösung aus c2 ablesen, was ihn hebt oder senkt; Milchmenge; zwei Vorhersagen mit der Simulation prüfen. | T14 |
| g4 alt | Unverständlich: anders, raus oder ersetzen | Ersetzt durch deine Frage (neues g4). Die Regel für den Mitbewohner steht jetzt in g5, zusammen mit der Frage „Ist beim Kipppunkt jeder Zeitpunkt egal?“ | T14, T15 |
| Story | Sinnvolle Geschichte auf mehreren Ebenen | Ebene Alltag: Telefonat, nächster Tag, Wärmer, offene Tasse. Ebene Physik: Mischen, Abkühlen, Messen, Vergleich, Erklärung, Übertragen. Ebene Methode: rechnen, an Formeln ablesen, simulieren, messen. Die Erzählsätze und die Abschnittseinleitungen verbinden die Ebenen. | T2, T3, T7 bis T9, T11, T16, T18 |
| Abschnitte | Erwärmte Milch, Tassenwärmer, Ohne Deckel deutlich trennen | Blaue Linie über die Textbreite, kleine Überschrift, Einleitung kursiv | T11, T16, T18 |
| Badewanne | Ganz raus; Besonderes in die anderen Blöcke | Gestrichen (Aufgabe, Lösung, Kontrollseite, Hinweise). Der bisherige Teil j heißt jetzt i. Was die Badewanne Eigenes hatte, steht jetzt hier: der Enthalpiestrom $\dot{H}_{zu}$ in b3 (Zugießen der Milch); die Skizze $\vartheta(t)$ steht schon in Experiment 2; „Wer heißer ist, gibt mehr Wärme ab“ übertragen in g5 und h4. | T4 |
| h3 | Von welchen Parametern hängt $T(t \to \infty)$ ab? | Neues h4: Von welchen Größen hängt die Endtemperatur ab, von welchen nicht? Probe: Becher mit halbem $kA$ (80 °C, zu heiß) und mehr Kaffee (gleicher Endwert, langsamer). | T17 |
| Lernziele | (folgt aus g4 und h4) | Lernziel 1 ergänzt: „… und an der Lösung ablesen, wovon sie abhängen“ | T1 |

## 2. Wortlaut alt → neu

**b3** ~~Vereinfachen Sie die allgemeine Energiebilanz (1) zur instationären globalen Energiebilanz für den Inhalt einer Tasse und begründen Sie mit den Annahmen aus a1), welche Terme entfallen.~~
→ **Vereinfachen Sie die allgemeine Energiebilanz (1) für das Abkühlen, also für die Zeit, in der keine Milch zugegossen wird: Streichen Sie jeden Term, der dabei null ist, und begründen Sie das mit den Annahmen aus a1). Setzen Sie dann $dU = m c_p dT$ und (2) ein. Welcher Term beschreibt das Zugießen der Milch, und warum fehlt er hier?**

**c2** ~~Wie lautet die Anfangsbedingung für jede Tasse? Lösen Sie die DGL mit der Formelsammlung (Nr. 5.1) oder durch Trennung der Variablen.~~
→ **Ziel ist eine Formel $T(t)$, mit der Sie die Temperatur zu jeder Zeit berechnen. Lösen Sie dazu die DGL mit der Formelsammlung (Nr. 5.1) oder durch Trennung der Variablen. Die Konstante $C$ folgt aus der Anfangsbedingung, der Temperatur zu Beginn des Abkühlens: $T(t = 0) = T_0$. Welches $T_0$ gilt für Tasse 1, welches für den schwarzen Kaffee in Tasse 2?**

**c3** Welche Temperatur stellt sich nach sehr langer Zeit ($t \to \infty$) ein~~, und warum?~~ **? Begründen Sie mit der DGL aus b3): Was gilt für $dT/dt$, wenn sich die Temperatur nicht mehr ändert?**

**f2** ~~Bilanzieren Sie für jede Tasse Kaffee und Milch zusammen, auch vor der Zugabe. Drücken Sie $\vartheta_1 - \vartheta_2$ durch $Q_2 - Q_1$ aus.~~
→ **Zeigen Sie, dass der Unterschied am Ende allein von den abgegebenen Wärmen kommt: $\vartheta_1 - \vartheta_2 = \frac{Q_2 - Q_1}{m_K c_{p,K} + m_M c_{p,M}}$. Tipp: Für jede Tasse gilt Energie am Ende gleich Energie am Anfang minus abgegebene Wärme. Am Anfang sind es in beiden Fällen derselbe Kaffee und dieselbe Milch (die Milch für Tasse 2 wartet im Kühlschrank, ihre Energie ändert sich nicht), am Ende ist in beiden Tassen dasselbe.**

**g2** ~~Berechnen Sie $\vartheta_1$ und $\vartheta_2$ nach 45 Minuten.~~
→ **Berechnen Sie wie in e) beide Milchkaffees nach 45 Minuten: $\vartheta_1$ in Tasse 1 (Milch zu Beginn) und $\vartheta_2$ in Tasse 2 direkt nach dem Zugießen.**

**g3** Bei welcher Milchtemperatur sind beide ~~Tassen~~ **Milchkaffees** nach 45 Minuten gleich warm? **Dann ist es egal, ob die Milch sofort oder erst nach 45 Minuten hineinkommt.**

**g4** ~~Wie wirken die größere Wärmekapazität in Tasse 1 und die Milchtemperatur auf e3) und g2)? Formulieren Sie daraus eine Regel für Ihren Mitbewohner.~~
→ **Wovon hängt dieser Kipppunkt ab? Er ist ein Mittelwert der Temperatur des schwarzen Kaffees in Tasse 2 während der Wartezeit. Lesen Sie an Ihrer Lösung aus c2) ab, welche Größen ihn heben oder senken und welche Rolle die Milchmenge spielt. Prüfen Sie zwei Vorhersagen im Simulationstool, indem Sie mit dem Regler für die Milchtemperatur den neuen Kipppunkt suchen.**

**g5 (neu)** **Ihr Mitbewohner möchte eine Regel: Wann gehört die Milch sofort hinein, wann erst ganz zum Schluss? Ist bei Milch mit dem Kipppunkt jeder Zeitpunkt egal? Testen Sie es im Simulationstool mit der Zugabe nach 20 Minuten.**

**h4 (neu)** **Von welchen Größen hängt die Endtemperatur ab, von welchen nicht? Auf Ihrem Wärmer aus h3) steht jetzt ein besser isolierter Becher mit halbem $kA$: Wie warm wird der Kaffee nach langer Zeit? Was ändert dagegen mehr Kaffee in der Tasse?**

**Erzählsätze (neu, kursiv)**
- vor b: *Ab jetzt kühlen die Tassen ab: Tasse 1 als Milchkaffee ab dem Zugießen, Tasse 2 als schwarzer Kaffee bis zum Zugießen nach 45 Minuten. Für dieses Abkühlen stellen Sie eine Gleichung auf.*
- vor d: *Die Gleichung steht, für Zahlen fehlt noch $kA$.*
- vor e: *Nach 45 Minuten ist das Telefonat vorbei, und Tasse 2 bekommt ihre Milch. Jetzt entscheiden Sie die Vorab-Frage.*
- vor f: *Wie passt Ihr Ergebnis aus e3) zur Energieerhaltung? Das klären die Wärmen, die beide Tassen an den Raum abgeben.*

**Abschnittseinleitungen (neu, kursiv unter Linie und Überschrift)**
- Erwärmte Milch: *Am nächsten Tag erwärmt Ihr Mitbewohner jede Milchportion kurz vor dem Zugießen auf $\vartheta_{M,w}$. Sonst bleibt alles wie in a bis f: Tasse 1 bekommt die Milch sofort, Tasse 2 nach 45 Minuten.*
- Tassenwärmer: *Zurück zur kalten Milch: Tasse 1 wie in a bis f steht jetzt auf einem Tassenwärmer. Er liefert ihr ab dem Mischen den konstanten Wärmestrom $\dot{Q}_W$; $kA$ bleibt gleich.*
- Ohne Deckel: *Bisher hatten beide Tassen einen Deckel. Eine offene Tasse verliert zusätzlich Energie durch Verdunstung. Wie viel Energie $Q_V$ verliert eine offene Tasse Kaffee so in 60 Minuten?*

**Der Weg** … Gleichung ~~für eine Tasse~~ **für das Abkühlen** (b, c), … ~~abgegebene Wärmen (f). Danach üben Sie: erwärmte Milch (g), Tassenwärmer (h) und Verdunstung ohne Deckel (j). Die Badewanne (i) ist freiwillig.~~ **Erklärung mit den abgegebenen Wärmen (f). Danach übertragen Sie das Gelernte in drei Abschnitten: erwärmte Milch (g), Tassenwärmer (h), ohne Deckel (i).**

**Lernziel 1** … stationäre Endwerte berechnen **und an der Lösung ablesen, wovon sie abhängen**.

**Gestrichen:** Badewanne mit i1 und i2 (Aufgabe, Lösung mit Abbildung, Zeile der Kontrollseite, Hinweise); in f2 der Satz „Bilanzieren Sie für jede Tasse Kaffee und Milch zusammen, auch vor der Zugabe.“; das alte g4.

**Umbenannt:** j1 bis j4 heißen i1 bis i4 (Aufgabe, Lösung, Kontrollseite, Hinweise, Messplan M7, `werte.py`).

## 3. Antworten auf deine Fragen

**b3: Passt die Lösungstabelle?** Für die gemeinte Lesart ja: Beim Abkühlen fließt keine Milch zu, also $\dot{H}_{zu} = 0$, und es bleibt $m c_p \frac{dT}{dt} = -kA (T - T_u)$. Deine Lesart war aber berechtigt, denn die alte Aufgabe sprach nur vom „Inhalt einer Tasse“, und beim Zugießen strömt tatsächlich Stoff über die Grenze. Deine Beobachtung („H ist mit Punkt, die Milch ist einmalig“) ist genau der Kern: Das Zugießen ist ein Enthalpiestrom von wenigen Sekunden. Summiert über diese Sekunden, ergibt er das Mischen aus a2. Das steht jetzt in Aufgabe, Lösung, Kontrollseite („$\dot{H}_{zu}$ gehört nicht in die DGL“) und Hinweisen.

**g3: kurz lassen oder ausformulieren?** Leicht ausformuliert, aber ohne „zu jedem Zeitpunkt“. Nachgerechnet bei Milch mit 63,2 °C, Temperatur nach 45 Minuten:

| Milch kommt hinein nach | 0 min | 10 min | 20 min | 23 min | 30 min | 45 min |
|:--|:-:|:-:|:-:|:-:|:-:|:-:|
| Temperatur nach 45 min in °C | 55,34 | 55,07 | 54,95 | 54,94 | 54,98 | 55,34 |

Nur „sofort“ und „nach 45 Minuten“ sind gleich, dazwischen wird es kälter. Der Grund ist eine schöne Regel: Ob die Milch besser jetzt oder einen Moment später hineinkommt, entscheidet der Vergleich mit dem Kaffee in diesem Moment (Milch kälter als der Kaffee: lieber jetzt; wärmer: lieber später). Daraus folgt auch, dass der Kipppunkt ein Mittelwert der Temperatur des schwarzen Kaffees ist (gewichtet: 63,2 °C; einfacher Mittelwert: 64,2 °C). Das habe ich zu g4 und g5 gemacht.

**Einflussgrößen des Kipppunkts (dein Vorschlag):**

| Änderung | Kipppunkt |
|:--|:-:|
| Blatt (45 min, 80 °C, 100 ml Milch) | 63,2 °C |
| Wartezeit 30 min / 90 min | 68,3 / 50,8 °C |
| Thermobecher mit halbem $kA$ | 71,0 °C (wie halbe Wartezeit) |
| Kaffee mit 90 °C | 70,4 °C |
| 300 ml Kaffee, gleiches $kA$ | 68,2 °C |
| 50 / 200 ml Milch | 63,0 / 63,5 °C |
| Grenzfälle | sehr lange Wartezeit: gegen 20 °C; sehr kurz: gegen 80 °C |

**h3/h4:** $T(t \to \infty) = T_u + \dot{Q}_W/kA$ hängt von $T_u$, $\dot{Q}_W$ und $kA$ ab, nicht von $m c_p$, nicht von der Starttemperatur und nicht von der Milch. Halbes $kA$ mit demselben Wärmer: 80 °C. Mehr Kaffee: gleicher Endwert, die Zeitkonstante wächst (bei doppeltem $m c_p$ von 103,8 auf 207,6 min).

## 4. Was zusätzlich hätte rein können (bewusst weggelassen)

- Eine eigene Überschrift mit Linie auch für a bis f („Die Ausgangsfrage“). Weggelassen, damit die drei Übertragungs-Abschnitte herausstechen; „Der Weg“ nennt die Gliederung.
- Erzählsätze auch vor a und vor c. Weggelassen: a folgt direkt auf „Der Weg“, c setzt b3 fort.
- Eine Skizze $\vartheta(t)$ mit und ohne Wärmer in h (sie ersetzt die Skizze der Badewanne). Weggelassen wegen des Platzes; die Skizze über die Zeit übt Experiment 2. Ließe sich als zweiter Satz an h4 hängen.
- Die geschlossene Kipppunkt-Formel selbst herleiten lassen (aus $\vartheta_1 = \vartheta_2$). Weggelassen: zu viel Rechnung für einen Übungsteil; sie steht in der Lösung zu g3.
- Die Zerlegung des alten g4 in zwei Wirkungen (Wärmekapazität, Milchtemperatur). Steht nur noch in der Lösung zu g1; g5 erklärt, dass beide im Vergleich „Milch gegen Kaffee in diesem Moment“ stecken.
- Die Badewanne als freiwilliger Zusatz auf der Kontrollseite oder in den Hinweisen. Weggelassen, weil du sie ganz raus haben wolltest.

## 5. Offen, zu entscheiden

| Nr. | Frage | Empfehlung |
|:--|:--|:--|
| 1 | Das Blatt hat jetzt 9 statt 8 Seiten. Zurück auf 8 ginge nur, wenn g5 oder h4 oder die Erzählsätze wieder wegfallen. | 9 Seiten lassen. Der Zuwachs sind genau die Teile, die du wolltest; die Kontrollseite bleibt bei zwei Seiten. |
| 2 | j heißt jetzt i. | so lassen, sonst fehlt ein Buchstabe |
| 3 | g4 sagt den Mittelwert vor („Er ist ein Mittelwert …“), statt ihn herleiten zu lassen. | so lassen; die Begründung steht in der Lösung zu g5 und ist ein guter Prüfauftrag für Astra |
| 4 | Lernziel 1 ergänzt („an der Lösung ablesen, wovon sie abhängen“). | so lassen; es passt zu g4 und h4 |

## 6. Geprüft

- Alle Word-Dateien bestehen die Schemaprüfung; alle Seiten von Aufgabe, Aufgabe mit Ergebnissen, markierter Fassung und die geänderten Seiten von Lösung und Hinweisen als Bild angesehen.
- Neue Zahlen zweifach: in `einsetzen.py` (mit Gegenproben: Kipppunkt-Formel gleich `werte.py`; Kipppunkt gleich gewichtetem Mittelwert; Zugabe nach etwa 23 min ist die schlechteste) und unabhängig in `rechnung_1215/neu_rechnen.py`.
- Simulation: Die Werte für g4 und g5 lassen sich mit den Reglern der veröffentlichten schlanken Seite einstellen (Milchtemperatur in Schritten von 0,5 °C, Zugabe, $kA$, Kaffee, Milchmenge). Nachgerechnet mit dem Code dieser Seite (`simulation/aufarbeitung/js_rechnen.js`): Milch 63,0 °C, Zeit und Zugabe 45 min: Unterschied 0,03 K (also fast der Kipppunkt); Zugabe nach 20 min: 0,40 K; halbes $kA$ mit Milch 71,0 °C: 0,00 K; 200 ml Milch mit 63,0 °C: 0,07 K.
