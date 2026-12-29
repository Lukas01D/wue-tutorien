# E4 Der Kipppunkt und die Wahl des Zugabezeitpunkts

Stand 16.12.2026 · GPT-6 in der Rolle Astra · Codex, Einzellauf ohne Dauerlauf  
Grundlage sind Aufgabe g und Kontrolle S. 9, Lösung g1 bis g5 und h4, Hinweise TL zu Fehlvorstellungen und Kipppunkt, Aufgabe mit Ergebnissen g, 04, 05 Abschnitte 2 bis 4, 08 sowie die lokale Simulation (Kurzbeschreibung, HTML und Bildschirmfoto 1366).  
**Kurzfassung.** [Folgerung] (hoch) Für den abkühlenden Kaffee im Blattmodell ist am Ende eine der beiden Randzugaben am wärmsten. Die schwarze Kurve allein enthält zu wenig Information über die Milchmenge. Einen sachlichen Fehler enthält die letzte Antwort im Gesprächsimpuls der Hinweise TL, wie P12 zeigt.

## P01 | Was genau kippt?

[Beobachtung] g3 auf S. 5 vergleicht **sofort und nach 45 Minuten**. g5 auf S. 6 lässt einen dritten Zeitpunkt zu. Die Lösung zu g5 wechselt zwischen „jetzt oder einen Moment später“ und „sofort oder am Schluss“. Die Hinweise TL, Abschnitt „Kipppunkt und Zeitpunkt der Zugabe“, schließen mit einer Aussage über Milch, die jeweils die Temperatur des Kaffees annimmt.

[Folgerung] (hoch) Drei Fragen verlangen drei Vergleiche. Wer die erste richtig beantwortet, hat die anderen beiden noch nicht beantwortet.

|Frage|Was bleibt gleich?|Entscheidende Größe|
|:--|:--|:--|
|g3. Welche der beiden Tassen ist nach dem Telefonat wärmer?|Wartezeit, Stoffmengen, Verlusteigenschaften und Milchtemperatur beim Eingießen|Milchtemperatur im Vergleich zum Kipppunkt der ganzen Wartezeit|
|g5, Begründung. Soll ich die Zugabe um einen Augenblick verschieben?|Ablesezeit und Milchtemperatur bleiben gleich. Nur der benachbarte Zugabezeitpunkt ändert sich.|Milchtemperatur im Vergleich zum **jetzigen** schwarzen Kaffee|
|g5, Test. Welcher Zeitpunkt macht das Getränk am Ende möglichst warm?|Die ganze Wartezeit steht zur Wahl. Ziel ist eine hohe Endtemperatur.|Erst klären, ob es ein inneres Maximum geben kann. Dann die beiden Ränder vergleichen.|

Für die TL ist der stärkste Satz zu g5 dieser. **Wo Kaffee und Milch gerade gleich warm sind, schadet eine kleine Verschiebung in erster Ordnung nicht. Gerade dort fällt die spätere Trinktemperatur am niedrigsten aus**, sofern der schwarze Kaffee die feste Milchtemperatur während des Wartens von oben durchläuft. Der kleine Sprung beim Eingießen und die gute Wahl eines Zeitpunkts sind verschiedene Kriterien.

## P02 | Kurzer Beweis und physikalische Lesart

[Beobachtung] 05_ZAHLEN, Abschnitte 3 und 4, gibt die Mischungsformel, beide Abkühlkurven, die Vorzeichenregel, die Gewichte und die Zahlen vor. Lösung g3, Gleichung (19), gibt den Kipppunkt geschlossen an. Im Folgenden steht $D$ für das Ende des Telefonats, $s$ für die Zugabe, $K(s)$ für den schwarzen Kaffee, $M$ für die bei jeder Wahl gleiche Zugabetemperatur und $F(s)$ für die **bei $D$** erreichte Temperatur. $C_K,C_M,C_G=C_K+C_M$ sind Wärmekapazitäten, $G=kA$ ist in beiden Phasen gleich. Alle Zeiten in konsistenten Einheiten.

[Folgerung] (hoch) Aus Mischen und anschließendem Abkühlen liest man direkt

$$
F(s)=T_u+\left(\frac{C_K K(s)+C_M M}{C_G}-T_u\right)e^{-G(D-s)/C_G},
\qquad C_K K'(s)=-G(K(s)-T_u).
$$

Beim Verschieben ändern sich die Temperatur **vor** der Mischung und die restliche Kühlzeit **nach** der Mischung. Beide Beiträge zusammen liefern

$$
F'(s)=\frac{G C_M}{C_G^2}
\underbrace{e^{-G(D-s)/C_G}}_{w(s)}
\bigl(M-K(s)\bigr).
$$

Alle Faktoren vor der Klammer sind positiv, solange $G,C_K,C_M,D>0$ gelten. Für den abkühlenden Kaffee wächst die Klammer streng. Also fällt $F$ durchgehend, steigt durchgehend oder fällt erst und steigt dann. Ein innerer Vorzeichenwechsel liefert ein Minimum. Der höchste Wert liegt an einem Rand, bei Gleichstand an beiden. Die Form „immer zuerst schlechter, dann besser“ wäre für kalte Milch falsch. Liegt $M$ schon unter $K(D)$, fällt $F$ über den ganzen Bereich.

**Von der lokalen zur ganzen Frage.** Die vielen kleinen Änderungen von $F$ summieren sich zu $F(D)-F(0)$. Deren Vorzeichen ist das von $M-M_*$ mit

$$
M_*=\frac{\int_0^D w(s)K(s)\,ds}{\int_0^D w(s)\,ds},
\qquad
w(s)=e^{-(D-s)/\tau_G},\qquad \tau_G=C_G/G.
$$

Der konstante Faktor $e^{-D/\tau_G}$ kürzt sich heraus. Das erklärt das scheinbar andere Gewicht $e^{s/\tau_G}$ in 05. Der Mittelwert liegt strikt zwischen $K(D)$ und $K(0)$. An der Schwelle gilt für jedes echte Dazwischen $F(s)<F(0)=F(D)$. Für das Blatt ist die Vorzeichenbetrachtung in Worten genug, die beiden Formeln sind eine Absicherung für die TL.

**Warum späte Minuten mehr zählen.** Verschiebt man die Zugabe um einen winzigen Schritt, haben gleich danach beide gedachten Varianten dieselbe Wärmekapazität. Der gerade entstandene Temperaturvorsprung klingt für die restliche Zeit nach c2 ab. Ein früher Vorsprung hat lange Zeit zu schrumpfen, ein später bleibt bis zur Ablesung fast erhalten. Das Gewicht multipliziert jeden lokalen Vorteil. Es besagt weder, dass später mehr Wärme abgegeben wird, noch dass man möglichst spät eingießen sollte.

[Beobachtung] Im Blattfall ist das einfache Zeitmittel 64,2 °C, der gewichtete Wert 63,2 °C (05, Abschnitt 3). [Folgerung] (hoch) Das spätere, kältere Stück zählt mehr, daher die Richtung des Unterschieds. Auch das Mittel bloß aus Start und Ende ist kein Zeitmittel der gekrümmten Kurve. Die Zahlen des Experiments auf S. 9 enthalten zudem einen eigenen Tasseneffekt. Sie taugen nicht als genaue Herleitung des Kipppunkts.

## P03 | Wovon hängt er wirklich ab?

[Beobachtung] Lösung g4 sagt „Die Milchmenge kommt in $T_K(t)$ nicht vor“ und dann „sie bestimmt nur, wie groß der Unterschied der Tassen ist“. Die Hinweise TL unter den Fehlvorstellungen sagen sogar „nicht wo er kippt“. Die eigene Tabelle nennt für 50 und 200 ml verschiedene Schwellen von 63,0 und 63,5 °C.

[Folgerung] (hoch) Das erste Zitat stimmt, das „nur“ im zweiten nicht. **Zwei Versuche können genau dieselbe schwarze Kurve und verschiedene Kipppunkte haben.** Das ist die sauberste Gegenprobe zu g4. Wer aus der Abwesenheit der Milch in $K(s)$ auf eine fehlende Wirkung schließt, hat einen richtigen Beobachtungsschritt und einen falschen Folgeschritt gemacht.

|Einzelne Änderung bei sonst festen Größen|Was folgt und warum?|Was darf man aus c2 allein sagen?|
|:--|:--|:--|
|Heißerer Start oder wärmerer Raum|Die schwarze Kurve liegt während der Wartezeit höher, die Gewichte bleiben gleich. Die Schwelle steigt.|Die Verschiebung der Kurve ist direkt sichtbar. Bei verändertem Raum bleibt der Startwert gleich.|
|Längeres Warten oder größeres $G$|Die Schwelle sinkt. In der normierten Zeit $x=s/D$ tritt nur $GD$ auf. Die Kurve fällt stärker, die Gewichtung bevorzugt spätere Anteile stärker.|Die fallende Kurve motiviert die Vermutung. Die Gleichwertigkeit für die Schwelle folgt aus beiden Phasen oder (19).|
|Mehr Kaffee bei gleichem $G$|Der Kaffee bleibt länger heiß, und ein größeres $C_G$ flacht die Gewichte ab. Beides hebt die Schwelle.|Den ersten Effekt erkennt man sofort. Auch die Probe in d zum Füllstand ist relevant.|
|Mehr Milch bei gleichem $G$|Die schwarze Kurve bleibt gleich. Das größere $C_G$ schwächt den Vorteil später Minuten im Gewicht. Die heißen frühen Anteile zählen relativ mehr, die Schwelle steigt hier leicht.|Aus der schwarzen Kurve folgt nur, dass sie selbst gleich bleibt. Die Stärke des Effekts braucht einen Vergleich.|
|Milchtemperatur verändern|Das verschiebt den Betriebspunkt zwischen den beiden Gewinnern. Bei festen übrigen Größen bleibt die Schwelle dieselbe.|Der Suchregler ist keine zweite Einflussgröße auf die gesuchte Schwelle.|

[Beobachtung] 05 hält $kA$ bei diesen Gegenproben gezielt fest. [Folgerung] (hoch) Bei verändertem Start oder Füllstand darf man nicht jedes Mal dieselbe Messung 72 °C in d neu auswerten. Sonst ändert man $kA$ mit. In der lokalen Simulation setzt die Funktion „modell“ einen zum eingestellten $kA$ passenden Messwert ein. Dieser Unterschied ist vor allem für die Person wichtig, die zu Hause ohne Simulation rechnet.

[Vorschlag] Lösung g4 „Sie verschiebt den Kipppunkt kaum … nur, wie groß der Unterschied …“ und Hinweise TL „Die Milchmenge bestimmt … nicht wo er kippt.“ → „Mehr Milch lässt die schwarze Kaffeekurve unverändert. Nach dem Mischen kühlt die größere Menge langsamer ab. Frühe Unterschiede halten länger vor. Deshalb steigt der Kipppunkt hier leicht.“ In der Lösung etwas länger, im Blatt gleich lang. Die Gewichtung als Satz gehört in die Lösung, den Beweis nur in die Hinweise.

## P04 | Wann die Regel trägt und wann sie kippt

[Folgerung] (hoch) Für die Modellprüfung ist entscheidend, ob vor und nach dem Mischen dieselbe temperaturabhängige Verlustleistung gilt, ob der schwarze Kaffee wirklich abkühlt und ob die Milch bei jeder Zugabe gleich temperiert ist. Die Fälle folgen aus P02 und den jeweils genannten Modelländerungen.

|Fall|Urteil zur lokalen Regel und zum besten Zeitpunkt|Grenze des Mittelwerts|
|:--|:--|:--|
|b3 und g mit konstantem $G$ und idealem Mischen|Beides gilt exakt im Modell.|P02 gilt. „Kaum“ gilt für den geprüften Bereich aus 05.|
|Andere, für beide Inhalte gleiche, streng mit $T$ zunehmende Verlustleistung|Direkt nach einer kleinen Verschiebung entscheidet wieder, welches Getränk im kurzen Intervall mehr verliert. Anschließend bleibt die Reihenfolge bei gleicher, eindeutiger Dynamik erhalten. Bei fallendem $K$ bleibt das Randmaximum.|Die Exponentialgewichte und die lineare Interpolation aus g3 sind nicht gesichert. Bei konstanter, temperaturunabhängiger Leistung und gleicher Dauer werden alle Zeitpunkte gleich gut.|
|Voller Becher mit anderem $kA$ schon durch die Zugabe, vgl. d|Jetzt sind die Leistungen vor und nach dem Mischen zu vergleichen. Selbst bei $M=K$ können sie verschieden sein. Das einfache Vorzeichenargument entfällt.|Gerade bei fast gleichen Ergebnissen ist die Näherung aus d kritischer als in e.|
|Tasse mit Wärmekapazität, vorgewärmt und stets auf Inhaltstemperatur|Wie in der lokalen Simulation wird $C_K$ und $C_G$ jeweils dieselbe Tassenkapazität zugeschlagen. Der Beweis bleibt gültig. Eine thermisch verzögerte Wand hätte einen eigenen Zustand.|Die Grenze verschiebt sich. Bei eigener Wandtemperatur genügt die schwarze Flüssigkeitskurve allein nicht.|
|Derselbe konstante Wärmestrom in beiden Varianten von Beginn an|$T_u$ wird im Verlauf durch $T_\infty$ ersetzt. Fällt $K$, bleibt die Regel. Steigt $K$ durch starke Heizung und überholt $M$, wechselt $F'$ von positiv nach negativ. Dann ist gerade ein innerer Zeitpunkt optimal.|Das ist eine Gegenprobe zu „immer“. h auf S. 6 heizt nur Tasse 1 ab dem Mischen. Die Simulation heizt beide. Ein erst mit der Milch eingeschalteter Wärmer ändert außerdem die Heizdauer.|
|Offene Tasse i|Mit Dampf entweichen Masse und Enthalpie. Die gleiche Endmasse und das gemeinsame Verlustgesetz sind nicht gesichert.|Kein Übertrag ohne erweitertes Modell. „Ohne Deckel“ allein garantiert auch keine bestimmte Verschiebungsrichtung.|

**Grenzfälle.** [Folgerung] (hoch) Bei kurzer positiver Wartezeit liegen beide Grenzen des gewichteten Mittels nahe am Startwert. Das ist der überzeugendste Einstieg, weil schon die Lage zwischen zwei Temperaturen genügt. Bei sehr langer Zeit nähert sich die Schwelle der Raumtemperatur, die letzten, fast raumwarmen Minuten bestimmen das Gewicht. Halbes $G$ und halbe Dauer liefern in diesem Modell denselben Kipppunkt. Beim perfekt isolierten Becher oder bei Wartezeit null ist jede Milchtemperatur für die Randwahl gleich gut. Im Grenzübergang wird eine bestimmte Schwelle erreicht, **am Grenzfall selbst** ist sie nicht eindeutig. Dasselbe Identifikationsproblem entsteht ohne Milch. Sehr kleine Differenzen erschweren die Suche schon deutlich vor diesen Grenzen.

## P05 | Die 70-°C-Falle besprechen

[Beobachtung] Die Lösung g5 erklärt das lokale „besser jetzt“ am Fall der Schwelle. Die Tabelle in 05, Abschnitt 3, enthält die wirksamere Gegenprobe für 70 °C. Bei Zugabe sofort, bei 5 min und bei 45 min ergeben sich am Ende 56,78 °C, 56,69 °C und 57,55 °C. Die Temperatur des schwarzen Kaffees fällt von 80 auf 51,51 °C.

[Folgerung] (mittel) Wer zuerst „70 ist kälter als 80“ denkt, kann die erste Verschiebung richtig beurteilen und die ganze Entscheidung falsch treffen. „Nie dazwischen“ schließt das Zwischenmaximum aus, entscheidet aber noch nicht, welcher Rand gewinnt. Die Lösung sollte die zwei Vergleiche nebeneinander aussprechen.

[Vorschlag] Jeweils als Ersatz für den Anfang „Ob die Milch besser jetzt oder einen Moment später hineinkommt …“ in Lösung oder Gespräch. Blatt jeweils gleich lang. Jede Variante bleibt bei höchstens drei Sätzen.

|Für wen|Mit Energie|Mit Alltagsbild|
|:--|:--|:--|
|P1|→ „Vergleichen Sie zwei fast gleiche Zugabezeiten. Ist die Milch kälter als der schwarze Kaffee, verliert die schon gemischte Tasse in diesem kurzen Stück weniger Wärme. Für die Wahl zwischen Anfang und Schluss zählen die Vorteile über die ganze Wartezeit.“|→ „Verschieben Sie den Milchpfeil in Abb. 1 ein winziges Stück nach rechts. Bei 70 °C kostet dieser erste Schritt Wärme, später kann ein Schritt nach rechts Wärme sparen. Welches Ende höher liegt, zeigt erst der ganze Weg.“|
|P2|→ „Gieße ich jetzt kühlere Milch ein, ist die Tasse im nächsten Augenblick weniger heiß und verliert weniger Wärme. Bei wärmerer Milch ist Warten für diesen Augenblick besser. Für das ganze Telefonat vergleiche ich die Milch mit dem Kipppunkt.“|→ „Stell dir den Weg durch eine Senke vor. Vom ersten Rand geht es bergab, und der andere Rand kann trotzdem höher liegen. Die Höhe zeigt, wie warm dein Getränk nach dem Telefonat ist.“|

[Vorschlag] P2 mit Energie zuerst, im Kurs das Bild der Senke erst bei einem inneren Minimum. Mündlicher Ersatz für „Ist sie wärmer, besser später.“ → „Bei 70 °C verliert schon der erste Aufschub gegen sofort. Wer gewinnt trotzdem nach dem ganzen Telefonat?“ Dann die drei Werte aus 05 nebeneinander zeigen. Kein Zusatz auf dem Blatt.

## P06 | g4 zwischen Anleitung und Entdeckung

[Beobachtung] Alt, S. 5, g4 „Wovon hängt dieser Kipppunkt ab? Er ist ein Mittelwert … Lesen Sie an Ihrer Lösung aus c2) ab … Prüfen Sie zwei Vorhersagen …“. [Vorschlag] Drei Alternativen für den ganzen Absatz, jeweils anstelle des alten. Aufwand und Lernertrag sind [Folgerung] (mittel).

**A. Die Wartezeit verkürzen.** [neu aufrollen] T14. Die unbestimmte Art des Mittels macht einen richtigen einfachen Mittelwert zu einem scheinbaren Rechenfehler. → „Das Telefonat dauert nur noch 5 Minuten. Zwischen welchen Temperaturen des schwarzen Kaffees erwarten Sie den Kipppunkt? Prüfen Sie mit der Simulation für 5 und 45 Minuten, jeweils mit Zugabe ganz am Ende. Welche Temperatur könnte die ganze Wartezeit vertreten?“ Kürzer, zwei Suchläufe. 05 nennt 77,9 und 63,2 °C. Entdeckt wird eine plausible Lage, kein Beweis der Gewichtung. Der Einfluss der Milchmenge fehlt. G1 gut, G2 mit c2 und g3 machbar, G3 nur bei richtig eingestellten Zeiten.

**B. Über die Wärmeverluste.** [neu aufrollen] T14. Die bereits in f2 begründete Gleichheit der Verluste bietet eine andere Herleitung als der fertige Hinweis. → „Am Kipppunkt sind beide Getränke gleich warm. Was folgt nach f2) für die abgegebenen Wärmen bei gleicher Energie der Milchportionen beim Zugießen? Vergleichen Sie die Flächen zwischen den beiden Abkühlkurven und der Raumtemperatur. Welche konstante Milchtemperatur gleicht die frühen und späten Vorteile aus?“ Etwa gleich lang, deutlich mehr Besprechungszeit. Man bilanziert gedanklich die gleich temperierten Milchportionen ab ihrer Bereitstellung, ohne eine einseitige Heizenergie zu unterschlagen. Die gleichen Verlustflächen erklären den Ausgleich. Sie liefern noch keine Gewichte für die schwarze Kurve allein. G1 und G2 schwächer, als gemeinsamer Versuch in der Lösung ergiebig.

**C. Gewählter Ersatz für das Blatt.** → „Der Kipppunkt ist ein gewichtetes Mittel der Temperatur des schwarzen Kaffees. Späte Minuten zählen stärker. Was erwarten Sie nach c2) bei halbem $kA$? Was vermuten Sie bei doppelter Milchmenge? Prüfen Sie beides getrennt in der Simulation. Beginnen Sie jedes Mal mit den Standardwerten. Suchen Sie bei 45 min Zugabe und Ablesung den Vorzeichenwechsel der Temperaturdifferenz beim Ändern der Milchtemperatur.“ Leicht länger, durch H15 ausgeglichen. Der letzte Satz lässt sich für G3 teilen. „Suchen Sie bei 45 min Zugabe und Ablesung …“ → „Zugabe und Ablesung bleiben bei 45 min. Bei welcher Milchtemperatur wechselt die Differenz das Vorzeichen?“ Gleich lang. Zwei getrennte Durchgänge, nur eine Wirkung pro Durchgang. **Diese geteilte Form wählen.** Man verrät die Art der Mittelung, lässt die Richtungen und die Stärke offen. Ohne Simulation ist die g3-Methode für beide Änderungen wiederholbar. Der Zusatz zu P07 nennt diesen Weg ausdrücklich.

[Beobachtung] Die Kontrollwerte in 05 sind 71,0 °C bei halbem $kA$ und 63,5 °C bei 200 ml Milch. [Folgerung] (hoch) Der zweite Effekt ist ähnlich klein wie ein Reglerschritt. Wer die Bewegung am Schieber allein beurteilt, kann ihn übersehen. Ein korrekt eingegrenzter Vorzeichenwechsel genügt. Die Modellrechnung kann den kleinen Unterschied auflösen.

## P07 | g5, ein Gegenbeispiel mit zwei Uhren

[Vorschlag] S. 6 „Ihr Mitbewohner möchte eine Regel … Testen Sie es im Simulationstool mit der Zugabe nach 20 Minuten.“ → „Ihr Mitbewohner möchte nach 45 min möglichst warm trinken. Wann raten Sie zur sofortigen Zugabe, wann zum Warten bis zum Schluss? Ist am Kipppunkt jeder Zeitpunkt gleich gut? Wählen Sie Standardwerte und geben Sie den Wert aus g3) ins Milchtemperaturfeld ein. Ändern Sie nur die Zugabe auf 20 min. Vergleichen Sie bei 45 min.“ Länger. Kürzung durch H15 und den Tipp R07. Um „jeder Zeitpunkt“ zu widerlegen, genügt eine Gegenprobe. Die beiden Randfälle bleiben der Maßstab.

[Vorschlag] Ein gemeinsamer Ersatz am QR-Kasten auf S. 5. „Simulation zu Teil e: Die Seite rechnet mit den Werten dieses Blatts. Sie zeigt beide Tassen und die abgegebene Wärme.“ → „Simulation zu e, g4 und g5. Ohne Simulation wiederholen Sie für g4 die Rechnung aus g3). Für g5 rechnen Sie bis zur Zugabe, mischen und rechnen bis zum Ende weiter.“ Länger, durch H15 ausgeglichen. Der folgende fett gesetzte Satz zur Modellprüfung bleibt. Wer die Regel prüfen möchte, kann so auch ohne Webzugang alle drei Endwerte erhalten. Für g4 gilt das $kA$ der jeweiligen Variante, keine Neukalibrierung mit d.

[Beobachtung] Das lokale HTML enthält getrennte Felder für Zeit und Zugabe. „blatt“ und „knopf-blatt“ setzen beide auf 45 min, „aktualisiere“ kürzt die Zugabe beim Verkleinern der Zeit mit. Ein späteres Erhöhen hebt diese Kürzung nicht automatisch auf. „kasten“ zeigt die vorzeichenbehaftete Differenz Tasse 1 minus Tasse 2 mit zwei Dezimalstellen. „REGLER“ setzt für Milch 0,5 °C Schrittweite, das Textfeld erlaubt über „liesZahl“, „ausFeld“, „setze“ und „begrenze“ feinere Zahlen mit Komma oder Punkt. Die Feldanzeige formatiert auf eine Nachkommastelle. Dies ist ein Befund aus dem lokalen Quelltext und den mitgelieferten Werten, kein Live-Test.

[Folgerung] (hoch) Die Anweisung in den Hinweisen TL „bis die Temperaturdifferenz null ist (63,0 °C)“ widerspricht 05. Für 63,0 °C stehen dort 0,03 K am Rand und 0,40 K bei Zugabe nach 20 min. Eine angezeigte Null wäre ohnehin gerundet. 63,2 °C kann ins Feld, auch wenn der Schieber diesen Wert überspringt. Die beiden exakten Anzeigen aus 05 für **63,0** dürfen nicht als Anzeigen für **63,2** ausgegeben werden.

[Vorschlag] Hinweise TL, „bis die Temperaturdifferenz null ist (63,0 °C)“ → „Grenzen Sie den Vorzeichenwechsel ein. Mit 63,0 °C liegt die Anzeige noch bei 0,03 K. Für g5 können Sie 63,2 °C direkt eintippen.“ Blatt gleich lang. Bei geänderter Wartezeit zuerst die Zeit und anschließend die Zugabe einstellen. Für die vorgeschlagenen beiden g4-Proben entfällt dieser Bedienwechsel.

[Folgerung] (hoch) 20 min behalten. Im Modell für die Schwelle stehen bei 20 min Zugabe 54,95 °C und am Minimum nahe 23 min 54,94 °C, bei beiden Rändern 55,34 °C. Die einfache Zwischenprobe zeigt praktisch denselben Effekt. Eine einzige Abweichung genügt gegen „jeder“. Sie beweist weder das Minimum bei 20 min noch die globale Regel für andere Temperaturen. Der strenge Beweis ist P02. Bei gerundeter Eingabe ist die Simulation eine Veranschaulichung. Zur Gegenprobe den Restunterschied bei der späten Zugabe mit dem Unterschied nach Verschieben der Zugabe vergleichen.

## P08 | Zwei Bilder mit verschiedenen Flächen

[Vorschlag] Für Lösung oder Projektion, Blatt gleich lang. Alt „Daraus folgt auch der Mittelwert aus g4) …“ → Bild mit der Bildunterschrift „Frühe und späte Vorteile gleichen sich am Kipppunkt nach Gewichtung aus.“ In der Lösung länger, nur bei wiederkehrender Nachfrage.

1. Oben waagerecht die mögliche **Zugabezeit** von 0 bis 45 min, senkrecht die Temperatur. Die schwarze Kurve fällt von 80 auf 51,51 °C. Waagerechte Linie bei 63,2 °C, Schnitt nahe 23 min markieren. Abstand oberhalb und unterhalb verschieden schraffieren, keine Gleichheitszeichen zwischen diese rohen Flächen setzen.
2. Direkt darunter auf derselben Zeitachse die Größe $w(s)[K(s)-M_*]$ gegen null zeichnen. Positive Fläche links mit „früher hilft“, negative rechts mit „später hilft“ beschriften. Erst hier sind die Flächen betragsgleich. Die senkrechte Achse nennt den gewichteten Temperaturunterschied, keine Wärmemenge. Farbunabhängig helfen entgegengesetzte Schraffuren.
3. Soll genau **ein** Bild mit horizontaler Ausgleichslinie und geometrisch gleichen Flächen entstehen, die Zeitachse durch $x(s)=\int_0^s w(v)\,dv/\int_0^D w(v)\,dv$ ersetzen. Gleich lange späte Zeitabschnitte erscheinen breiter. Achse als „gewichteter Zeitanteil“ kennzeichnen. Mathematisch sauber, für P2 wegen der verzerrten Zeit weniger hilfreich.

[Folgerung] (mittel) Für das Blatt gewinnt der Satz über späte Minuten. Für die TL gewinnt die zweiteilige Zeichnung. Die in f benutzte Fläche zwischen Getränketemperatur und Raumtemperatur mal $kA$ beschreibt wirkliche Wärmeverluste. Hier werden dagegen die Folgen benachbarter Zugabeentscheidungen verglichen. Eine unveränderte f-Grafik mit horizontalem Strich würde die falsche Fläche nahelegen.

## P09 | Was die Selbstkontrolle leisten muss

[Beobachtung] S. 9, g1 bis g5, bietet eine gemeinsame Zeile. [Vorschlag] Folgende Diagnosen sind ein Auswahlvorrat. Jeweils die angegebene Stelle ersetzen, nicht alle zugleich. Die Sätze in Anführungszeichen in der ersten Spalte sind erwartbare Irrtümer [Folgerung] (mittel), keine erhobenen Antworten.

|Typischer Satz oder falsches Ergebnis|Stelle, alt → neuer Hinweis|Länge und Ort|
|:--|:--|:--|
|„Ich mittlere Kaffee und Milch.“|g4 „ein Mittelwert der Temperatur des schwarzen Kaffees“ → „Mitteln Sie entlang der schwarzen Kurve. Die Milchtemperatur wird gesucht.“|länger, Lösung|
|„64,2 °C ist doch mein Mittelwert.“|g4 „ein Mittelwert …“ → „64,2 °C gewichtet alle Minuten gleich. Späte zählen stärker.“|länger, Lösung|
|„Mehr Milch wirkt gar nicht oder sehr stark.“|g4 „Milchmenge kaum“ → „200 ml Milch allein ergeben 63,5 °C.“|länger, Kontrolle zusammen mit dem halbierten $kA$|
|„70 °C ist kälter als 80 °C, also sofort.“|g5 „kalte Milch sofort“ → „Vergleichen Sie mit 63,2 °C, nicht mit dem Startwert.“|länger, Hinweise|
|„Kalte Milch am besten während des Telefonats.“|g5 „kalte Milch sofort“ → „Unter der Schwelle gewinnt sofort, darüber der Schluss.“|ähnlich lang, Kontrolle|
|„Bei Minute 20 ist Tasse 2 kälter.“|g5 „nach 20 min ist Tasse 2 0,4 K kälter“ → „Zugabe bei 20 min. Bei 45 min ist Tasse 2 etwa 0,4 K kälter.“|länger, Kontrolle und rote Ergebnisse|
|„0,03 K ist kein Gleichstand, ich finde keine Lösung.“|Hinweise „null ist (63,0 °C)“ → „Zwischen zwei Einstellungen kann das Vorzeichen wechseln. Nutzen Sie das Zahlenfeld.“|Blatt gleich, Hinweise|

[Vorschlag] **Kompakter Gesamtersatz** S. 9 ab „Kipppunkt 63,2 °C …“ bis Ende Ergebniszelle einschließlich der Diagnose „Jeder Zeitpunkt egal“. Die Werte aus g2 und der Fehler 36,31 °C bleiben. → „Kipppunkt 63,2 °C. Halbes $kA$ allein 71,0 °C, doppelte Milchmenge allein 63,5 °C. Darunter sofort, darüber am Schluss, genau am Kipppunkt beide Randzeiten.“ Diagnose → „Milch aus g3), Zugabe bei 20 min. Bei 45 min ist Tasse 2 etwa 0,4 K kälter.“ Etwa gleich lang. „Darunter“ bezieht sich jeweils auf den gültigen Kipppunkt. Den vollständigen Katalog der Richtungen in der Lösung belassen. In der Fassung mit Ergebnissen g5 „nach 20 Minuten wird Tasse 2 kälter“ → „Bei Zugabe nach 20 Minuten ist Tasse 2 nach 45 Minuten kälter.“ Leicht länger.

## P10 | Was messbar wäre

[Beobachtung] S. 7, Experiment 2, setzt ±0,5 K je Ablesung an. S. 9 nennt den sicheren Abstand jenseits von 1 K. Die Beispielwerte sind berechnet. 05 nennt 0,78 K für g2 und rund 0,4 K für den Zwischenversuch.

[Folgerung] (hoch) Für die Differenz können sich die beiden Ablesefehler ungünstig addieren. Weder der kleine Zwischenabstand noch der Abstand aus g2 erlaubt unter diesen Vorgaben eine sichere Reihenfolge. Eine einzelne scheinbare Gleichheit bestimmt keinen Kipppunkt. Ein realer Versuch müsste einen Wechsel der Reihenfolge beiderseits der Schwelle zeigen, mit jeweils eindeutigem Abstand und kontrollierten systematischen Unterschieden. Damit würde er zunächst nur einen Bereich eingrenzen. Wiederholung allein beseitigt einen konstanten Unterschied der Fühler nicht.

[Vorschlag] Nur Hinweise TL, anschließend an „Tasse 2 ist dann etwa 0,4 K kälter als Tasse 1.“ → „Tasse 2 liegt im Modell etwa 0,4 K tiefer. Könnten wir das mit den Thermometern aus Experiment 2 entscheiden?“ Erwartung „Nein, die Ablesebereiche überlappen.“ Blatt gleich lang. Kein neuer Messauftrag.

## P11 | Wie weit die Alltagsregel reicht

[Vorschlag] Lösung g5 „Kalte Milch sofort hinein, Milch über dem Kipppunkt … ganz zum Schluss, nie dazwischen.“ → „Für möglichst warmen Milchkaffee im Modell aus g gilt bei fester Milchtemperatur unterhalb der Schwelle sofort, oberhalb ganz am Schluss. Genau an der Schwelle sind diese beiden Zeiten gleich gut. Jede Zwischenzeit ergibt dann einen kälteren Milchkaffee.“ Lösung leicht länger, Blatt gleich lang. Gegen die kürzere Variante „Wähle immer einen Rand“ spricht das ansteigende $K$ in P04. Für eine möglichst rasch trinkbare Tasse wäre sogar ein anderes Ziel maßgeblich.

## P12 | Der letzte Gesprächsimpuls braucht eine Korrektur

[Beobachtung] Hinweise TL, unmittelbar vor „Erwartungshorizont zu i“. „Nur Milch, die immer so warm wäre wie der Kaffee gerade, wäre zu jedem Zeitpunkt neutral.“

[Folgerung] (hoch) Als Antwort auf die dort gestellte Frage nach gleicher **Endtemperatur** ist dieser Satz falsch. Wird die Milch jeweils so temperiert wie der Kaffee beim Zugießen, entsteht zwar kein Sprung. Bei sofortiger Zugabe beginnt aber die ganze größere Wärmekapazität auf der hohen Starttemperatur. Bei Zugabe am Schluss kühlt die kleinere Kaffeemenge die ganze Zeit schneller ab und die dann gleich warme Milch hebt ihre Temperatur nicht mehr an. Schon die Ränder sind verschieden. Die lokale Regel setzte dasselbe $M$ bei beiden Entscheidungen voraus.

Für die Fachprüfung lässt sich der fehlende Term benennen. Ist $M=M(s)$, kommt zu $F'$ aus P02 der Term $w(s)C_M M'(s)/C_G$ hinzu. Bei $M=K$ verschwindet nur der erste Teil, während $K'<0$ bleibt. Für eine wirklich zeitunabhängige Endtemperatur müsste künstlich $M'(s)=G[K(s)-M(s)]/C_G$ gelten. Das ist keine Bedingung für die Studierenden.

[Vorschlag] Hinweise TL „Antwort: bei keiner, denn der Kaffee kühlt ab. Nur Milch, die immer so warm wäre wie der Kaffee gerade, wäre zu jedem Zeitpunkt neutral.“ → „Bei keiner festen Milchtemperatur, solange der schwarze Kaffee hier abkühlt. Gleich warme Milch vermeidet nur den Sprung beim Eingießen. Danach kühlt mehr Flüssigkeit gemeinsam ab.“ Blatt gleich lang. Noch kürzer wäre das Streichen des letzten Satzes. Die Ersatzfassung ist vorzuziehen, weil sie eine gut gemeinte Gegenfrage der Studierenden beantwortet.
