# Änderung der Kaffee-Simulation vom 28.12.2026: Bewegung und Prüfung

Auftrag der TL: „Prüfe deine bisherige Arbeit.“ und „Toggle Squash, Hold to Confirm, Tab pill glide, Skeleton Handoff, Button to progress, Origin-aware menu, Search Expand. Bau bitte diese Website-Animationsarten dort, wo es sinnvoll ist, in den aktuellsten Stand ein.“ Grundlage ist der neueste Stand der schlanken Seite einschließlich Pull Request #19 (Korrekturen A-01 und A-02). Rechenkern und Zahlen sind unverändert.

## 1 Auswahl

Maßstab: Die Bewegung muss auf dieser Seite eine Aufgabe haben und darf das Aufgabenblatt nicht stören. Drei Urteile unabhängig voneinander (Didaktik, Handwerk, Zugänglichkeit), dazu eine Recherche zu Bedeutung und Richtwerten (Abschnitt 8).

| Art | Entscheidung | Ort oder Grund |
|:--|:--|:--|
| Button to progress | **gebaut** | „Abspielen“ ist der einzige Vorgang, der dauert (6 s bei 45 min, 13 s bei 180 min). Der Knopf füllt sich mit der Zeit; angehalten bleibt die Füllung stehen, man sieht also, dass es von dort weitergeht. Zwei von drei Urteilen dafür; die Didaktik warnt vor Ablenkung von den Säulen. |
| Tab pill glide | **gebaut** | blaue Marke im Band der Alltagsvergleiche unter $kA$ und $C_\mathrm{T}$: gleitet zum neuen Bereich, zum Beispiel in g4 (halbes $kA$) von „Tasse mit Deckel“ zu „einfacher Thermobecher“. Alle drei dafür. |
| Toggle Squash | **gebaut, unauffällig** | Der Sprachknopf ist der einzige Umschalter. Der Strich unter der aktiven Sprache streckt sich beim Drücken, wird dünner und zieht sich auf der anderen Seite zusammen. Zwei von drei dafür, ausdrücklich nur als Strich, nicht als farbiger Schieber. |
| Hold to Confirm | **nicht in der Seite**, Probe vorhanden | Einziger Ort wäre „Standardwerte“. Das Blatt schickt in g4 und g5 zwei- bis dreimal auf diesen Knopf. Wer nur kurz tippt und es nicht merkt, rechnet mit halbem $kA$ weiter und findet für doppelte Milch etwa 71 statt 63,5 °C, ohne Meldung. Alle drei raten ab. Stattdessen am Handy mehr Abstand zu „Abspielen“ (27 statt 8 px). |
| Origin-aware menu | **nicht in der Seite**, Probe vorhanden | Die Seite hat kein Menü. Einen Nutzen hätte eine Auswahl der Alltagsvergleiche („Tasse mit Deckel“ antippen, „Porzellantasse, 255 J/K“ wählen). Alle drei raten ab, weil dafür ein neues Bedienelement nötig ist („nicht ausklappbar“, G1). Dafür spricht: Voreinstellungen für $kA$ hatte sich die TL am 04.11.2026 gewünscht; in Fassung 3 fielen sie weg (V07, von Claude verworfen). Entscheidung E4. |
| Skeleton Handoff | nicht gebaut | Es wird nichts nachgeladen. Bei 4G steht die Seite nach etwa 0,5 s vollständig, der leere Rahmen ist 0,3 s zu sehen (3G 0,6 s). Ein Platzhalter würde nur aufblitzen; üblich sind sie erst ab etwa 1 s. |
| Search Expand | nicht gebaut | Es gibt nichts zu suchen: zehn Regler, alle sichtbar. |

## 2 Was eingebaut ist

| Stelle | Verhalten | Maße |
|:--|:--|:--|
| „Abspielen“ | Beim Start läuft die Füllung zurück auf null, dann wächst sie mit $t_\mathrm{jetzt}/t$; die Schrift wechselt an der Kante von Blau auf Weiß. Am Ende ist der Knopf voll, also wieder im Ruhezustand. | Rücklauf 120 ms; Füllung in derselben Bildschleife wie die Kurven, keine zweite Uhr |
| Band der Vergleiche | Nur bei einem Wechsel des Bereichs; der Name darunter wechselt sofort. Bei $C_\mathrm{T}$ = 0 ist die Marke jetzt sichtbar (vorher schmaler als ein Bildpunkt). | 180 ms, `cubic-bezier(.33, 1, .68, 1)`, kein Überschwingen |
| Sprachknopf | vordere Kante schnell, hintere folgt; Wegziehen vor dem Loslassen bricht ab | 120 und 200 ms |
| „Bewegung reduzieren“ (Systemeinstellung) | kein Gleiten; „Abspielen“ läuft in zehn Stufen, der Knopf füllt sich in Stufen | |

Zahlen, Kurven, Säulen und Griffe der Regler bekommen mit Absicht keine eigenen Übergänge: Sie zeigen Werte und müssen sofort stimmen.

Im ruhenden Bild ist dadurch neu zu sehen: der Strich unter der aktiven Sprache ist kräftiger; bei $C_\mathrm{T}$ = 0 steht links im Band eine kleine blaue Marke; gesperrte Knöpfe − und + sind blasser; die Zeitangabe im Kasten hat mehr Platz; „$t$ = 45 min“ steht über den Säulen in eigener Zeile; am Handy sind „Abspielen“ und „Standardwerte“ weiter auseinander, und der Kasten mit den Temperaturen bleibt beim Scrollen oben stehen (E1; am Laptop und Beamer unverändert). Farben, Schrift und Anordnung sind sonst unverändert.

## 3 Proben „Halten“ und „Menü“

Beide sind fertig gebaut und getestet, liegen aber außerhalb der Seite in `minimal/probe/` (LIESMICH dort). Ansehen: `python3 simulation/minimal/bauen_minimal.py --mit halten,menue --ziel DATEI`. Wie es nach einem Ja oder Nein weitergeht, steht dort.

## 4 Prüfung der bisherigen Arbeit: gefunden und behoben

| Befund | Behebung |
|:--|:--|
| **Handy: Wer mit dem Finger über einen Schieber scrollte, verstellte ihn unbemerkt** (vier Wischer: Zeit von 45 auf 137 min, Differenz 2,76 statt 6,69 K) | erkennt der Browser das Scrollen, stellt die Seite alles zurück, auch die Stelle beim Abspielen |
| Start von „Abspielen“: Die Zeit wurde oft kurz negativ (18 von 50 Starts). Am Stand von PR #19 blitzte dadurch der Hinweis „Negativ heißt …“ auf und alles darunter sprang bis 45 px. | Zeit beginnt genau bei 0; 0 von 50 Starts |
| Zeit von 45 auf 15 min und zurück: Die Zugabe blieb bei 15 min, Differenz 2,27 statt 6,69 K; ebenso der Tassenwärmer beim Verstellen von $kA$ | Die Seite merkt sich die selbst gewählten Werte; „Zugabe höchstens $t$“ und die Grenze 95 °C gelten weiter |
| Getippte Zwischenwerte wurden beim Verlassen des Felds gerundet (5,98 W zu 6,0 W; 17,4 min zu 17 min, beides Teil h) | Feld zeigt bis zu zwei Stellen mehr |
| Namen im Diagramm lagen am Handy oft auf einer Kurve (15 von 24 geprüften Einstellungen, zum Beispiel kalte Milch und Zugabe nach 5 bis 20 min), bei Milch 70 °C und Zugabe nach 20 bis 30 min übereinander; am Laptop erst bei langer Zeit | gewohnter Platz, solange er frei ist, sonst der nächste freie an derselben Kurve; heller Rand um die Schrift |
| „Bewegung reduzieren“ eingeschaltet: „Abspielen“ tat nichts Sichtbares, Schritt 1 der Hinweise ging nicht | zehn Stufen |
| Eine Fehlermeldung am Zahlenfeld blieb nach „Standardwerte“ stehen | verschwindet mit dem gültigen Wert; Antippen des Felds markiert die alte Zahl |
| Beim Abspielen sprangen die Spalten im Kasten und bei schmalem Bild die ganze Bedienung; der Schleier verdeckte die Namen der Kurven | feste Breite, Zeit in eigener Zeile, Namen über dem Schleier |
| Abspielen zeichnete je Bild das ganze Diagramm neu (CPU sechsfach gedrosselt: 12,2 ms Rechnung, etwa 30 Bilder je Sekunde) | nur bewegliche Teile ändern: gut 2 ms, knapp 60 Bilder je Sekunde |
| $kA$-Schieber blieb mit den Pfeiltasten bei kleinen Werten hängen; gesperrte Knöpfe − und + sahen aus wie aktive und verloren den Fokus; gehaltene Eingabetaste schaltete „Abspielen“ rund 30-mal je Sekunde um | behoben |
| Bildschirmleser: keine Ansage beim Anhalten und am Ende; Sprachwechsel in der Pause sprang ans Ende | Ansage mit der angezeigten Zeit; nur die Texte wechseln |
| Dunkler Kontrastmodus (Windows): Tasse 2 kaum zu sehen | Diagramm und Säulen auf hellem Grund |
| Kleinigkeiten: „Milch nach 17.4 min“ mit Punkt; Zahlen im Kasten ragten bei 481 bis 541 px Breite aus ihrer Spalte; Zahlenfelder unter 16 px (das iPhone vergrößert dann die Seite); Schieber nach Neustart des Browsers verstellt | behoben |
| Anleitungen aus der Sitzung vom 08. und 09.11. führten in die Irre: Ein alter Startsatz in `VEROEFFENTLICHUNG.md` hätte die frühere Seite mit Fragen wieder online gestellt; Geräteliste, Hinweistext und Einstieg beschrieben die alte Seite | `VEROEFFENTLICHUNG.md` und `ABNAHME_IPHONE.md` neu, Einstieg `LIESMICH.md`, Vermerke in den alten Dokumenten |
| Aus der Gestaltungsprüfung am selben Tag: Der feste Kasten (E1) verdeckte bei 320 px Breite Bedienelemente mit Tastaturfokus (WCAG 2.4.11), nahm bei 400 % Zoom 81 % der Höhe ein und fehlte auf großen Handys im Querformat | Der Abstand beim Springen richtet sich nach der gemessenen Höhe des Kastens (Deutsch und Englisch); in sehr niedrigen Fenstern steht er nicht fest; er gilt jetzt bis 1023 px Breite |
| Dunkelt der Browser helle Seiten zwangsweise ab, waren Tasse 2 und die kJ-Zahlen fast unsichtbar | Die Seite meldet dem Browser, dass sie hell bleiben soll (`color-scheme: only light`) |
| Der Wert an der Klammer der Säulen (8,31 kJ) war schwarz statt rotorange wie alle Differenzen | Farbe berichtigt |

Bestätigt: 528 von 528 Zahlen der Seite (44 Einstellungen aus Blatt, Lösung und Hinweisen vom 16.12.2026, Deutsch und Englisch) sind gleich einer unabhängigen Rechnung. Alles, was das Blatt an der Seite verlangt (nach e, in g4 und g5), lässt sich einstellen und ergibt die Werte des Blatts.

Bekannt und nicht geändert: Bei doppelter Schriftgröße (nur Text, 390 px) ragt der längste Vergleichsname über den Rand; eine Fehlermeldung schiebt die unteren Regler am Beamer kurz aus dem Bild.

## 5 Vorschläge für Blatt und Hinweise (Texte der TL, nicht geändert)

| Stelle | Vorschlag | Grund |
|:--|:--|:--|
| Hinweise, Simulation, Schritt 3 | „Wärmekapazität 255 J/K **und** $kA$ 0,2602 W/K (aus 72 °C nach 10 min, mit Tasse gerechnet): Differenz 5,90 statt 6,69 K, wie bei den Beispielwerten.“ | Nur mit 255 J/K zeigt die Seite 5,05 K, die Kontrollseite nennt 5,9 K |
| Hinweise, Simulation, Schritt 2 | „Zugabe früher einstellen (für später zuerst die Zeit $t$ erhöhen)“ | Bei den Standardwerten ist „später“ gesperrt |
| Kontrollseite, Kurzantwort 5 zum Experiment | „Thermobecher: kleinerer Unterschied, je besser die Dämmung, desto kleiner ($kA$ 0,1 W/K etwa 4 K, 0,01 W/K etwa 0,5 K).“ | „fast kein Unterschied“ stimmt nur für sehr gute Isolierflaschen |
| Hinweise, Simulation | „rechts, auf dem Handy darunter“ bei der abgegebenen Wärme | |

## 6 Entscheidungen für die TL

| Nr. | Frage | Empfehlung |
|:--|:--|:--|
| E1 | Am Handy den Kasten mit den Temperaturen oben stehen lassen? Vorher war die Differenz beim Einstellen von Milchtemperatur, Milchmenge und $kA$ nicht im Bild, genau das verlangt g4. | **eingebaut** am 28.12.2026. Auf die Frage, ob der Pull Request mit dem festen Kasten geöffnet werden soll, antwortete die TL: „bitte online stellen“. Zurücknehmen: eine Regel in `schlank.css`. |
| E2 | Zugabe auch später als $t$ erlauben? Dann zeigt die Seite den schwarzen Kaffee (72 °C nach 10 min, 51,51 °C nach 45 min). | erst nach dem Testlauf entscheiden, „Zugabe höchstens $t$“ war Wunsch der TL |
| E3 | Alte Adressen bei ChatGPT: Die Prüfadresse zeigt noch die Fassung vom 08.11. mit anderen Zahlen als das Blatt, die Hauptadresse die vom 12.11. | Prüfadresse sofort abschalten, Hauptadresse, sobald kein Blatt mit dem alten QR-Code mehr im Umlauf ist |
| V4 | Veröffentlichung über GitHub statt über ChatGPT Sites, neuer QR-Code | **entschieden** am 28.12.2026: „GitHub finde ich da besser. Dann braucht man auch keine KI-Zugänge“ (`VEROEFFENTLICHUNG.md`) |
| E6 | Gestaltung noch einmal überdenken | **als Arbeitsauftrag** an den Chat, der das Blatt neu gestaltet (`UEBERGABE_GESTALTUNG_2026-12-28.md`) |
| E4 | Probe „Menü“ (Auswahl der Alltagsvergleiche) einbauen? | erst ansehen; im Zweifel weglassen (G1) |
| E5 | Probe „Halten“ bei „Standardwerte“ einbauen? | nein, das Blatt braucht den einfachen Tipp |

## 7 Tests

| Test | Ergebnis am 28.12.2026 |
|:--|:--|
| `minimal_test.js` (Laptop und Handy; 63 bisherige und die neuen Prüfungen zu den Behebungen) | 98 von 98 |
| `bewegung_test.js` (neu: drei Bewegungen mit Maus, Finger und Tastatur, reduzierte Bewegung, Wischen am Handy, Kontrastmodus, mehrere Bildschirmgrößen von 320 bis 1920 px Breite, axe-core in den Zwischenzuständen) | 136 von 136 |
| `webkit_test.js` (neu: Bewegungen, Zahlenfelder und Anordnung in WebKit, dem Unterbau von Safari) | 16 von 16 |
| `a4_browser.js` (Tastatur, Kontraste, CSP, Speicher, Netz; reduzierte Bewegung auf Stufen umgestellt) | 15 von 15 |
| `a2_vergleich.py`, `a3_physik.py` | bestanden (61 049 Einstellungen gegen die Differentialgleichung), 10 von 10 |
| `test_kern.py`, `test_texte.py`, `browsertest.js` (frühere Seite, unverändert) | 34 von 34, 16 von 16, 107 von 107 |
| `probe/probe_test.js` (Halten und Menü) | 57 von 57 |
| Bau | „gleich“ bei `--pruefen`; 189091 Bytes (vorher 173 980) |

Gegenprobe zu den Tests: Zehn absichtlich eingebaute Fehler (zum Beispiel eingefrorene Zeitlinie, starre Säulen, Wischen ohne Zurückstellen) werden alle bemerkt. Dazu 780 zufällige Bedienschritte mit 156 Vergleichen gegen eine frische Seite: keine Abweichung. Die Fassung wurde in zwei Runden von unabhängigen Prüfern angegriffen; ihre bestätigten Befunde sind behoben oder stehen in den Abschnitten 5 und 6.

Geprüft in Chromium und in WebKit, dem Unterbau von Safari (WebKitGTK 2.52). Dort fielen zwei Unterschiede auf: Die beiden Knöpfe brachen um (behoben, 10 px mehr Luft), und der Regler Tassenwärmer sitzt 8 px tiefer als seine Nachbarn, weil der Punkt über dem $\dot Q$ die Zeile höher macht (besteht schon online, nur Optik). Nicht geprüft: Berührung und Bildschirmtastatur am echten iPhone, Android, Firefox, echte Bildschirmleser und der Beamer im Hörsaal. Dafür `simulation/ABNAHME_IPHONE.md`. Die unabhängige Prüfung durch Codex (X7) steht noch aus; im Fuß der Seite steht „geprüft durch Codex“, das gilt bisher für den Rechenkern und die früheren Fassungen.

## 8 Quellen zu den Bewegungen

Die sieben Namen stehen in dieser Reihenfolge in einer Zehnerliste unter einem Instagram-Reel vom 19.12.2026 (dort zusätzlich Magnetic Button, Velocity Tilt, Liquid Heart). Es sind Schlagworte, keine Fachbegriffe; belastbar sind die Muster dahinter:

| Quelle | Verwendet für |
|:--|:--|
| [NN/g: Animation Duration](https://www.nngroup.com/articles/animation-duration/) | 100 bis 400 ms, ease-out, je häufiger desto kürzer |
| [NN/g: Skeleton Screens 101](https://www.nngroup.com/articles/skeleton-screens/), [GitHub Primer: Loading](https://primer.style/product/ui-patterns/loading/) | unter 1 s kein Platzhalter |
| [NN/g: Confirmation Dialogs](https://www.nngroup.com/articles/confirmation-dialog/) | ungewöhnliche Bestätigung nur für seltene, gefährliche Handlungen |
| [W3C: Keyboard 2.1.1](https://www.w3.org/WAI/WCAG22/Understanding/keyboard.html), [Pointer Cancellation 2.5.2](https://www.w3.org/WAI/WCAG22/Understanding/pointer-cancellation.html) | Halten braucht einen Weg ohne Zeitvorgabe; ausgelöst wird beim Loslassen |
| [W3C: Animation from Interactions 2.3.3](https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html) | reduzierte Bewegung |
| [Emil Kowalski: Hold to Delete](https://emilkowal.ski/ui/building-a-hold-to-delete-component) | Füllung über `clip-path` |
