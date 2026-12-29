**Tutorium 5: Wärmebilanzen (instationär, global)**

*Grundlagen: instationäre globale Energiebilanz*

<img src="pruefung/Astra_Gegenpruefung_Kaffee_2026-12-15/material/A_blatt/text/bilder_Aufgabe/media/bild1.png" style="width:3.14961in;height:1.92621in" />*Mit einer Energiebilanz lassen sich zeitliche Temperaturverläufe bestimmen. Global heißt: Der Bilanzraum umfasst den ganzen Inhalt, etwa einer Tasse. Achten Sie darauf, wo Wärme- und Enthalpieströme ein- und austreten.*

*Hier nehmen wir an, dass der Inhalt ideal durchmischt ist. Dann genügt eine Temperatur* $T(t)$ *für den ganzen Inhalt. Die Energiebilanz lautet:*

| $$\frac{dU}{dt} = {\dot{H}}_{zu} - {\dot{H}}_{ab} + {\dot{Q}}_{zu} - {\dot{Q}}_{ab} + {\dot{Q}}_{KV}$$ | *(1)* |
|--------------------------------------------------------------------------------------------------------|-------|

- ${\dot{H}}_{zu}$*,* ${\dot{H}}_{ab}$*: Enthalpieströme, also Energie, die mit Stoff über die Grenze strömt. Ohne Stoffstrom entfallen sie (Vorlesung 05, Folie 8).*

- ${\dot{Q}}_{zu}$*,* ${\dot{Q}}_{ab}$*: Wärmeströme über die Grenze.*

- ${\dot{Q}}_{KV}$*: Wärmestrom, der im Inneren durch Umwandlung entsteht, etwa durch eine Reaktion (innere Wärmequelle).*

*Für einen inkompressiblen Inhalt mit konstanten Stoffdaten gilt* $dU = mc_{p}dT$*. Ohne Stoffströme, Arbeit und innere Quellen gilt über eine Zeitspanne* $mc_{p}\Delta T = \Delta U = Q_{zu} - Q_{ab}$*.*

*Die Wärmeabgabe an die Umgebung beschreibt der Wärmedurchgang:*

| $${\dot{Q}}_{ab} = kA\left( T - T_{u} \right)$$ | *(2)* |
|-------------------------------------------------|-------|

$kA$ *(in* $\frac{W}{K}$*) ist das Produkt aus Wärmedurchgangskoeffizient* $k$ *und Fläche* $A$*. Es fasst alle Wege nach außen zusammen.*

***Lösungsweg:** Eingesetzt entsteht eine DGL erster Ordnung in der Zeit. Sie hat die Form aus der Formelsammlung (Nr. 5.1, mit* $y = T$ *und* $x = t$*):*

| $$\frac{dT}{dt} + aT = b\quad \Rightarrow \quad T(t) = \frac{b}{a} + Ce^{- at}$$ | *(3)* |
|----------------------------------------------------------------------------------|-------|

*Die Konstante* $C$ *folgt aus der Anfangsbedingung* $T(t = 0) = T_{0}$*. Für* $a > 0$ *nähert sich* $T$ *dem stationären Endwert* $b/a$*. Hier ist* $a$ *ein Koeffizient, nicht die Temperaturleitfähigkeit aus der Skizze.*

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><p><strong>Lernziele</strong></p>
<p>Nach diesem Tutorium können Sie …</p>
<ul>
<li><p>eine instationäre globale Energiebilanz aufstellen, mit Anfangsbedingungen lösen und daraus Temperaturen, Zeiten und stationäre Endwerte berechnen und an der Lösung ablesen, wovon sie abhängen.</p></li>
<li><p>Temperaturverläufe über den Ort und über die Zeit qualitativ skizzieren.</p></li>
<li><p>für ein Modell selbst sinnvolle Annahmen treffen, sie begründen und einschätzen, wo sie an ihre Grenzen kommen.</p></li>
<li><p>mit der Energiebilanz beurteilen, ob es bei kalter und bei erwärmter Milch auf den Zeitpunkt der Zugabe ankommt.</p></li>
<li><p><span class="math inline"><em>k</em><em>A</em></span> aus einer Messung bestimmen, Ihre Rechnung mit Messung und Simulation vergleichen und Abweichungen mit den Annahmen des Modells begründen.</p></li>
<li><p>ein Experiment entwerfen, das eine im Modell vernachlässigte Größe bestimmt.</p></li>
</ul></th>
</tr>
</thead>
<tbody>
</tbody>
</table>

**Aufgabe 1: Kaffee mit Milch**

**<u>Ausgangssituation:</u>**

Sonntagmorgen in der WG-Küche: Sie haben Filterkaffee gekocht und zwei gleiche Tassen mit je 200 ml gefüllt, für sich und Ihren Mitbewohner. Das Telefon klingelt. Ihr Mitbewohner gibt sofort Milch in Tasse 1. Sie geben Ihre Milch erst nach dem Telefonat in Tasse 2, nach 45 Minuten. Beide Portionen kommen direkt aus dem Kühlschrank. Beide Tassen stehen mit Deckel nebeneinander. Nach 10 Minuten misst Ihr Mitbewohner die Temperatur des schwarzen Kaffees in Tasse 2. Den Messwert finden Sie unter „Gegeben“.

<img src="pruefung/Astra_Gegenpruefung_Kaffee_2026-12-15/material/A_blatt/text/bilder_Aufgabe/media/bild2.png" style="width:5.11811in;height:2.73564in" />

*Abbildung 1: Die beiden Tassen mit Deckel  
*

**Vorab-Frage:** Ihr Mitbewohner meint: „Ob man die Milch sofort oder später hineingießt, ist egal. Die Energie bleibt ja erhalten.“ Welcher Milchkaffee ist nach 45 Minuten wärmer, sobald auch Tasse 2 ihre Milch hat? Kreuzen Sie Ihre Vermutung an und begründen Sie sie in einem Satz, bevor Sie rechnen. In e3) kommen Sie darauf zurück.

**☐ Tasse 1    ☐ Tasse 2    ☐ beide gleich warm**

Begründung: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**<u>Gegeben:</u>**

| **Kaffee**           |                                   | **Milch**              |                                      |
|----------------------|-----------------------------------|------------------------|--------------------------------------|
| Volumen              | $V_{K} = 200ml$                   | Volumen                | $V_{M} = 100ml$                      |
| Dichte               | $\rho_{K} = 1000\frac{kg}{m^{3}}$ | Dichte                 | $\rho_{M} = 1030\frac{kg}{m^{3}}$    |
| Spez. Wärmekapazität | $c_{p,K} = 4,18\frac{kJ}{kgK}$    | Spez. Wärmekapazität   | $c_{p,M} = 3,94\frac{kJ}{kgK}$       |
| Anfangstemperatur    | $\vartheta_{K,0} = 80{^\circ}C$   | Temperatur             | $\vartheta_{M} = 5{^\circ}C$         |
| **Umgebung**         |                                   | **Messung in Tasse 2** |                                      |
| Temperatur           | $\vartheta_{u} = 20{^\circ}C$     | nach 10 min            | $\vartheta_{K}(10min) = 72{^\circ}C$ |
| **Teil g**           |                                   | **Teil h**             |                                      |
| erwärmte Milch       | $\vartheta_{M,w} = 70{^\circ}C$   | Trinktemperatur        | $\vartheta_{Tr} = 50{^\circ}C$       |

**<u>Gesucht:</u>**

Welcher Milchkaffee ist nach 45 Minuten wärmer, und warum?

**Der Weg:** Annahmen und Mischtemperatur (**a**), Gleichung für das Abkühlen (**b**, **c**), $kA$ aus der Messung (**d**), Temperaturen nach 45 Minuten (**e**), Erklärung mit den abgegebenen Wärmen (**f**). Danach übertragen Sie das Gelernte in drei Abschnitten: erwärmte Milch (**g**), Tassenwärmer (**h**), ohne Deckel (**i**).

**<u>Hinweis:</u>** Rechnen Sie allgemein und setzen Sie Zahlenwerte erst zum Schluss ein. Zeiten gehen in Sekunden in die Rechnung ein. Temperaturdifferenzen sind in K und °C gleich. Werte in °C heißen auf dem Blatt $\vartheta$. Annahmen, Ergebnisse und häufige Fehler stehen auf der letzten Seite: erst rechnen, dann vergleichen.

**a1)** Nennen Sie mindestens vier Annahmen für die Energiebilanzen beider Tassen. Begründen Sie jede kurz mit der Situation.

**a2)** Bestimmen Sie mit einer Energiebilanz um Kaffee und Milch die Mischtemperatur $\vartheta_{1,0}$ direkt nach dem Zugießen der Milch in Tasse 1. Welche Annahmen aus a1) nutzen Sie dabei?

*Ab jetzt kühlen die Tassen ab: Tasse 1 als Milchkaffee ab dem Zugießen, Tasse 2 als schwarzer Kaffee bis zum Zugießen nach 45 Minuten. Für dieses Abkühlen stellen Sie eine Gleichung auf.*

**b1)** Zeichnen Sie in Abbildung 1 den Bilanzraum um den Inhalt von Tasse 1 während des Abkühlens ein und kennzeichnen Sie alle Energieströme über seine Grenze.

**b2)** Skizzieren Sie qualitativ den Temperaturverlauf zu einem festen Zeitpunkt vom Inneren der Tasse durch die Tassenwand bis in die Umgebung. Woran erkennen Sie die Annahme „ideal durchmischt“?

**b3)** Vereinfachen Sie die allgemeine Energiebilanz (1) für das Abkühlen, also für die Zeit, in der keine Milch zugegossen wird: Streichen Sie jeden Term, der dabei null ist, und begründen Sie das mit den Annahmen aus a1). Setzen Sie dann $dU = mc_{p}dT$ und (2) ein. Welcher Term beschreibt das Zugießen der Milch, und warum fehlt er hier?

**c1)** Bringen Sie die Bilanz aus b3) in die Form $\frac{dT}{dt} + aT = b$ und geben Sie $a$ und $b$ an.

**c2)** Ziel ist eine Formel $T(t)$, mit der Sie die Temperatur zu jeder Zeit berechnen. Lösen Sie dazu die DGL mit der Formelsammlung (Nr. 5.1) oder durch Trennung der Variablen. Die Konstante $C$ folgt aus der Anfangsbedingung, der Temperatur zu Beginn des Abkühlens: $T(t = 0) = T_{0}$. Welches $T_{0}$ gilt für Tasse 1, welches für den schwarzen Kaffee in Tasse 2?

**c3)** Welche Temperatur stellt sich nach sehr langer Zeit ($t \rightarrow \infty$) ein? Begründen Sie mit der DGL aus b3): Was gilt für $dT/dt$, wenn sich die Temperatur nicht mehr ändert?

*Die Gleichung steht, für Zahlen fehlt noch* $kA$*.*

**d)** Bestimmen Sie $kA$ aus der Messung in Tasse 2. Welche Annahme brauchen Sie, um diesen Wert auch für Tasse 1 zu verwenden? Ist sie plausibel?

*Nach 45 Minuten ist das Telefonat vorbei, und Tasse 2 bekommt ihre Milch. Jetzt entscheiden Sie die Vorab-Frage.*

**e1)** Berechnen Sie die Temperatur $\vartheta_{1}$ in Tasse 1 nach 45 Minuten.

**e2)** Berechnen Sie die Temperatur $\vartheta_{K}(45min)$ des schwarzen Kaffees in Tasse 2 nach 45 Minuten.

**e3)** Berechnen Sie die Mischtemperatur $\vartheta_{2}$ in Tasse 2 direkt nach dem Zugießen der Milch. Welcher Milchkaffee ist wärmer? Passt das zu Ihrem Kreuz und Ihrer Begründung?

<table>
<colgroup>
<col style="width: 14%" />
<col style="width: 85%" />
</colgroup>
<thead>
<tr class="header">
<th><img src="pruefung/Astra_Gegenpruefung_Kaffee_2026-12-15/material/A_blatt/text/bilder_Aufgabe/media/bild3.png" style="width:0.94488in;height:0.94488in" /></th>
<th><p><strong>Simulation zu Teil e:</strong> Die Seite rechnet mit den Werten dieses Blatts. Sie zeigt beide Tassen und die abgegebene Wärme.</p>
<p><strong>Stimmt die Simulation mit Ihrer Rechnung überein, ist nur die Rechnung bestätigt, nicht das Modell. Das prüft nur das Experiment.</strong></p></th>
</tr>
</thead>
<tbody>
</tbody>
</table>

*Wie passt Ihr Ergebnis aus e3) zur Energieerhaltung? Das klären die Wärmen, die beide Tassen an den Raum abgeben.*

**f1)** Berechnen Sie die Wärmen $Q_{1}$ und $Q_{2}$ (positiv), die jeder Tasseninhalt in den 45 Minuten an die Umgebung abgibt.

**f2)** Zeigen Sie, dass der Unterschied am Ende allein von den abgegebenen Wärmen kommt:

$$\vartheta_{1} - \vartheta_{2} = \frac{Q_{2} - Q_{1}}{m_{K}c_{p,K} + m_{M}c_{p,M}}$$

Tipp: Für jede Tasse gilt Energie am Ende gleich Energie am Anfang minus abgegebene Wärme. Am Anfang sind es in beiden Fällen derselbe Kaffee und dieselbe Milch (die Milch für Tasse 2 wartet im Kühlschrank, ihre Energie ändert sich nicht), am Ende ist in beiden Tassen dasselbe.

**f3)** Was stimmt an der Aussage Ihres Mitbewohners, und wo liegt der Denkfehler?

**Erwärmte Milch**

*Am nächsten Tag erwärmt Ihr Mitbewohner jede Milchportion kurz vor dem Zugießen auf* $\vartheta_{M,w}$*. Sonst bleibt alles wie in a bis f: Tasse 1 bekommt die Milch sofort, Tasse 2 nach 45 Minuten.*

**g1)** Welche Tasse ist jetzt nach 45 Minuten wärmer? Sagen Sie es ohne Rechnung voraus und begründen Sie kurz.

**g2)** Berechnen Sie wie in e) beide Milchkaffees nach 45 Minuten: $\vartheta_{1}$ in Tasse 1 (Milch zu Beginn) und $\vartheta_{2}$ in Tasse 2 direkt nach dem Zugießen.

**g3)** Bei welcher Milchtemperatur sind beide Milchkaffees nach 45 Minuten gleich warm? Dann ist es egal, ob die Milch sofort oder erst nach 45 Minuten hineinkommt.

**<u>Hinweis:</u>** Der Unterschied $\vartheta_{1} - \vartheta_{2}$ hängt linear von der Milchtemperatur ab. Sie kennen ihn aus e3) und g2).

**g4)** Wovon hängt dieser Kipppunkt ab? Er ist ein Mittelwert der Temperatur des schwarzen Kaffees in Tasse 2 während der Wartezeit. Lesen Sie an Ihrer Lösung aus c2) ab, welche Größen ihn heben oder senken und welche Rolle die Milchmenge spielt. Prüfen Sie zwei Vorhersagen im Simulationstool, indem Sie mit dem Regler für die Milchtemperatur den neuen Kipppunkt suchen.

**g5)** Ihr Mitbewohner möchte eine Regel: Wann gehört die Milch sofort hinein, wann erst ganz zum Schluss? Ist bei Milch mit dem Kipppunkt jeder Zeitpunkt egal? Testen Sie es im Simulationstool mit der Zugabe nach 20 Minuten.

**Tassenwärmer**

*Zurück zur kalten Milch: Tasse 1 wie in a bis f steht jetzt auf einem Tassenwärmer. Er liefert ihr ab dem Mischen den konstanten Wärmestrom* ${\dot{Q}}_{W}$*;* $kA$ *bleibt gleich.*

**h1)** Wie lange dauert es ohne Wärmer, bis der Kaffee in Tasse 1 auf $\vartheta_{Tr}$ abgekühlt ist?

**h2)** Erweitern Sie die Bilanz aus b3) um den Wärmestrom des Tassenwärmers, bringen Sie sie in die Form (3) und lösen Sie sie für die Anfangsbedingung $T(t = 0s) = T_{1,0}$. Welche Temperatur stellt sich nach langer Zeit ein? Welche Annahme kommt hier hinzu?

**h3)** Welchen Wärmestrom ${\dot{Q}}_{W}$ muss der Tassenwärmer liefern, damit sich nach langer Zeit genau die Trinktemperatur $\vartheta_{Tr}$ einstellt? Wie warm ist der Kaffee dann nach 45 Minuten?

**h4)** Von welchen Größen hängt die Endtemperatur ab, von welchen nicht? Auf Ihrem Wärmer aus h3) steht jetzt ein besser isolierter Becher mit halbem $kA$: Wie warm wird der Kaffee nach langer Zeit? Was ändert dagegen mehr Kaffee in der Tasse?

**Ohne Deckel**

*Bisher hatten beide Tassen einen Deckel. Eine offene Tasse verliert zusätzlich Energie durch Verdunstung. Wie viel Energie* $Q_{V}$ *verliert eine offene Tasse Kaffee so in 60 Minuten?*

**i1)** Entwerfen Sie dazu ein Experiment. Skizzieren Sie den Aufbau und nennen Sie die Messgrößen und Messgeräte. Welche Annahme aus a1) geben Sie dabei auf?

**i2)** Geben Sie an, wie Sie $Q_{V}$ aus Ihren Messwerten berechnen. Welcher Term der allgemeinen Energiebilanz (1) beschreibt diesen Energiestrom?

**i3)** Nennen Sie zwei Fehlerquellen und wie Sie diese klein halten.

**i4)** Was halten Sie bei Ihrem Experiment konstant, und wie groß erwarten Sie den Effekt? Reicht die Auflösung Ihrer Messgeräte dafür?

**Experiment: zwei Tassen mit Deckel**

Zwei gleiche, vorgewärmte Tassen mit Deckel stehen auf Filzuntersetzern und bekommen je 200 ml heißen Kaffee. In jedem Deckel steckt ein Thermometer, der Fühler reicht bis in die Mitte. Sobald sich die Anzeige am Thermometer eingestellt hat, starten Sie die Uhr ($t = 0$). Tasse 1 bekommt dann sofort 100 ml kalte Milch, Tasse 2 erst nach 45 Minuten. Schwenken Sie jede Tasse nach der Milch kurz. Notieren Sie die Temperatur beider Tassen bei $t = 0$ und danach alle 5 Minuten. Ohne eigenes Experiment nutzen Sie die Beispielwerte auf der letzten Seite.

Raumtemperatur: \_\_\_\_\_\_\_\_ °C Milchtemperatur: \_\_\_\_\_\_\_\_ °C

| **Zeit** $t$ **in min** | **Tasse 1:** $\vartheta$ **in °C** | **Tasse 2:** $\vartheta$ **in °C** |
|-------------------------|------------------------------------|------------------------------------|
| 0, vor der Milch        |                                    |                                    |
| 0, nach der Milch       |                                    |                                    |
| 5                       |                                    |                                    |
| 10                      |                                    |                                    |
| 15                      |                                    |                                    |
| 20                      |                                    |                                    |
| 25                      |                                    |                                    |
| 30                      |                                    |                                    |
| 35                      |                                    |                                    |
| 40                      |                                    |                                    |
| 45, vor der Milch       |                                    |                                    |
| 45, nach der Milch      |                                    |                                    |

**Vor dem Vergleich bei 45 Minuten:**

1\) Warum werden die Tassen vorgewärmt, abgedeckt und auf Filz gestellt, und warum sitzt der Fühler in der Mitte? Ordnen Sie jedem Schritt eine Annahme aus a1) zu.

2\) Skizzieren Sie mit Ihren Ergebnissen aus e) den erwarteten Verlauf beider Tassen in einem $\vartheta$-$t$-Diagramm. Ab welchem Unterschied können Sie die beiden Milchkaffees sicher unterscheiden? Rechnen Sie mit ±0,5 K je Ablesung.

**Nach dem Vergleich:**

3\) Tragen Sie die Messwerte in Ihre Skizze ein. Wo weichen Messung und Rechnung am stärksten ab, und warum?

4\) Welche Annahmen machen den Unterschied der Tassen eher größer oder kleiner als in der Realität?

5\) Wie fiele das Ergebnis mit einem Thermobecher aus, wie ohne Deckel? Was würden Sie ändern, um den Unterschied deutlicher zu messen?

**Selbstkontrolle: erst rechnen, dann vergleichen**

**Annahmen aus a1)**

1\. Der Tasseninhalt ist ideal durchmischt; die Milch mischt sich sofort und ohne Wärmeverlust.

2\. Unter dem Deckel entweicht kein Wasserdampf; die Masse des Inhalts bleibt konstant.

3\. Die gesamte Wärmeabgabe über Wand, Boden und Deckel ist ${\dot{Q}}_{ab} = kA\left( T - T_{u} \right)$ mit konstantem $kA$.

4\. Die Umgebungstemperatur ist konstant.

5\. Die Wärmekapazität von Tasse und Deckel ist vernachlässigbar.

6\. Kaffee (wie Wasser) und Milch sind inkompressibel, ihre Stoffdaten konstant.

| **Teil**  | **Annahmen**                         | **Ergebnis**                                                                                                                                                                                                                                                                               | **Wenn es nicht passt**                                                                                         |
|-----------|--------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------|
| a2        | 1, 5, 6                              | $\vartheta_{1,0} = 55,49{^\circ}C$                                                                                                                                                                                                                                                         | 55,00 °C: nach dem Volumen statt nach $mc_{p}$ gewichtet                                                        |
| b1, b2    |                                      | Bilanzraum: Inhalt von Tasse 1, über die Grenze nur ${\dot{Q}}_{ab}$. Profil: im Inhalt waagerecht (ideal durchmischt), in der Wand linear fallend, außen in der Luft der größte Abfall                                                                                                    |                                                                                                                 |
| b3        | 1, 2, 3, 5, 6                        | $mc_{p}\frac{dT}{dt} = - kA\left( T - T_{u} \right)$; Zugießen: kurzer ${\dot{H}}_{zu}$, steckt im Mischen (a2, e3)                                                                                                                                                                        | Temperatur steigt: Vorzeichen von ${\dot{Q}}_{ab}$ prüfen. ${\dot{H}}_{zu}$ gehört nicht in die DGL             |
| c1 bis c3 | wie b3                               | $a = \frac{kA}{mc_{p}}$, $b = aT_{u}$; $T(t) = T_{u} + \left( T_{0} - T_{u} \right) \cdot \exp( - at)$, $T_{0} = T_{1,0}$ bzw. $T_{K,0}$; $T(t \rightarrow \infty) = T_{u}$, denn dann ist $dT/dt = 0$                                                                                     | Tasse 2 startet bei $T_{K,0}$, nicht bei $T_{1,0}$                                                              |
| d         | 3; gleiches $kA$ für Tasse 1         | $kA = 0,1994\frac{W}{K}$; gleiches $kA$ nur grob (Tasse 1 ist voller, ihr $kA$ etwas größer), für die Antwort unkritisch                                                                                                                                                                   | 11,96 W/K: Zeit in Minuten                                                                                      |
| e1 bis e3 | wie d                                | $\vartheta_{1} = 43,01{^\circ}C$, $\vartheta_{K}(45min) = 51,51{^\circ}C$, $\vartheta_{2} = 36,31{^\circ}C$                                                                                                                                                                                | 38,64 °C: in Tasse 1 nur mit $m_{K}c_{p,K}$ gerechnet                                                           |
| f1, f2    | 2, 5, 6                              | $Q_{1} = 15,50kJ$, $Q_{2} = 23,82kJ$; $\vartheta_{1} - \vartheta_{2} = \frac{Q_{2} - Q_{1}}{m_{K}c_{p,K} + m_{M}c_{p,M}} = 6,69K$                                                                                                                                                          | $Q_{2}$ = 35,38 kJ: Milch in Tasse 2 zu früh mitgerechnet. f2: Die Milch im Kühlschrank zählt am Anfang mit     |
| f3        |                                      | Richtig: Die Energie von Inhalt und Umgebung zusammen bleibt erhalten. Denkfehler: Der heißere schwarze Kaffee gibt beim Warten mehr Wärme ab.                                                                                                                                             |                                                                                                                 |
| g1 bis g5 | wie e                                | Tasse 1: 56,78 °C, Tasse 2: 57,55 °C; Kipppunkt 63,2 °C, ein Mittelwert der Temperatur des schwarzen Kaffees. Höher bei heißerem Kaffee, mehr Kaffee, kleinerem $kA$; tiefer bei längerer Wartezeit; Milchmenge kaum. Regel: kalte Milch sofort, Milch über dem Kipppunkt ganz zum Schluss | 36,31 °C: in Tasse 2 die erwärmte Milch vergessen. „Jeder Zeitpunkt egal“: nach 20 min ist Tasse 2 0,4 K kälter |
| h1        | wie e                                | $t = 17,4min$                                                                                                                                                                                                                                                                              | 72,0 min: mit $\vartheta_{K,0}$ statt $\vartheta_{1,0}$                                                         |
| h2 bis h4 | neu: Der Wärmer heizt nur den Inhalt | $T(t \rightarrow \infty) = T_{u} + \frac{{\dot{Q}}_{W}}{kA}$, unabhängig von $mc_{p}$; ${\dot{Q}}_{W} = 5,98W$, $\vartheta(45min) = 53,56{^\circ}C$; halbes $kA$: 80 °C                                                                                                                    | 50 °C gilt erst nach langer Zeit: dort Zufuhr = Abfuhr                                                          |
| i         | 2 entfällt                           | mehrere Wege richtig; am direktesten die Wägung: $Q_{V} = \Delta m \cdot \Delta h_{v}$, etwa 10 g in 60 min; Term ${\dot{H}}_{ab}$ (Dampf)                                                                                                                                                 |                                                                                                                 |

**Experiment**

Beispielwerte, berechnet mit vorgewärmter Tasse (vorläufig bis zum Probelauf; Raum 20 °C, Milch 5 °C):

| $t$ in min    | 0    | 5    | 10   | 15   | 20   | 25   | 30   | 35   | 40   | 45   |
|---------------|------|------|------|------|------|------|------|------|------|------|
| Tasse 1 in °C | 59,7 | 57,7 | 55,7 | 53,9 | 52,2 | 50,6 | 49,0 | 47,5 | 46,1 | 44,8 |
| Tasse 2 in °C | 80,0 | 75,9 | 72,0 | 68,4 | 65,1 | 62,0 | 59,1 | 56,4 | 53,9 | 51,5 |

Beide Tassen starten mit 80,0 °C; Tasse 2 hat bis 45 min keine Milch. Fertige Milchkaffees: Tasse 1 59,7 °C bei 0 min und 44,8 °C bei 45 min, Tasse 2 38,9 °C bei 45 min.

**Kurzantworten zum Experiment**

| **Nr.** | **Kurzantwort**                                                                                                                                                                  |
|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1       | Vorwärmen: Annahme 5. Deckel: Annahme 2. Filz: Annahme 3. Fühler in der Mitte: Annahme 1 (nach der Milch schwenken).                                                             |
| 2       | Tasse 2 liegt bis 45 min über Tasse 1 und springt beim Zugießen darunter. Erst deutlich über 1 K ist die Reihenfolge sicher (zwei Ablesungen je ±0,5 K).                         |
| 3       | Am stärksten weichen die Mischtemperaturen ab, weil die Tasse mitmischt. Unterschied etwa 5,9 statt 6,69 K, Tasse 1 bleibt wärmer.                                               |
| 4       | Im Modell größer als in der Realität: Tasse ohne Wärmekapazität, gleiches $kA$. Eher kleiner: konstantes $kA$, kein Dampf. Kaum: Boden auf Filz, Durchmischung, Raum.            |
| 5       | Thermobecher: fast kein Unterschied. Ohne Deckel vermutlich größer; das Modell gilt dann nicht mehr. Deutlicher: mehr oder kältere Milch, genaueres Thermometer, Wiederholungen. |
