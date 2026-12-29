**Tutorium 5: Wärmebilanzen (instationär, global)**

*Grundlagen: instationäre globale Energiebilanz*

<img src="bilder_Aufgabe/media/bild1.png" />*Mit einer Energiebilanz lassen sich zeitliche Temperaturverläufe bestimmen. Global heißt: Der Bilanzraum umfasst den ganzen Inhalt, etwa einer Tasse. Achten Sie darauf, wo Wärme- und Enthalpieströme ein- und austreten.*

*Eine globale Bilanz setzt voraus, dass der Inhalt ideal durchmischt ist. Dann ändert sich seine Temperatur nur mit der Zeit:* $T = T(t)$*. Die Energiebilanz lautet:*

| $$\frac{dU}{dt} = {\dot{H}}_{zu} - {\dot{H}}_{ab} + {\dot{Q}}_{zu} - {\dot{Q}}_{ab} + {\dot{Q}}_{KV}$$ | *(1)* |
|--------------------------------------------------------------------------------------------------------|-------|

- ${\dot{H}}_{zu}$*,* ${\dot{H}}_{ab}$*: Enthalpieströme, also Energie, die mit Stoff über die Grenze strömt. Ohne Stoffstrom entfallen sie (Vorlesung 05, Folie 8).*

- ${\dot{Q}}_{zu}$*,* ${\dot{Q}}_{ab}$*: Wärmeströme über die Grenze.*

- ${\dot{Q}}_{KV}$*: Wärmestrom, der im Inneren durch Umwandlung entsteht, etwa durch eine Reaktion (innere Wärmequelle).*

*Für einen inkompressiblen Inhalt mit konstanten Stoffdaten gilt* $dU = mc_{p}dT$*. Über eine Zeitspanne gilt ohne Arbeit* $Q = \Delta U = mc_{p}\Delta T$*.*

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
<col />
</colgroup>
<thead>
<tr class="header">
<th><p><strong>Lernziele</strong></p>
<p>Nach diesem Tutorium können Sie …</p>
<ul>
<li><p>eine instationäre globale Energiebilanz aufstellen, mit Anfangsbedingungen lösen und daraus Temperaturen, Zeiten und stationäre Endwerte berechnen.</p></li>
<li><p>Temperaturverläufe über den Ort und über die Zeit qualitativ skizzieren.</p></li>
<li><p>für ein Modell selbst sinnvolle Annahmen treffen, sie begründen und einschätzen, wo sie an ihre Grenzen kommen.</p></li>
<li><p>mit der Energiebilanz begründen, warum der Zeitpunkt der Milch die Temperatur nach 45 Minuten beeinflusst, und das auf erwärmte Milch übertragen.</p></li>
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

Sonntagmorgen in der WG-Küche: Sie haben Filterkaffee gekocht und zwei gleiche Tassen mit je 200 ml gefüllt, für sich und Ihren Mitbewohner. Da klingelt das Telefon, und das Gespräch wird 45 Minuten dauern. Ihr Mitbewohner gießt seine Milch sofort in den Kaffee (Tasse 1). Sie stellen Ihre Tasse daneben und wollen die Milch erst nach dem Telefonat hineingießen (Tasse 2), damit der Kaffee „länger heiß bleibt“. Die Milch kommt in beiden Fällen direkt aus dem Kühlschrank. Auf beide Tassen kommt ein Deckel. Damit Sie die Abkühlung berechnen können, messen Sie nach 10 Minuten die Temperatur in Tasse 2, noch ohne Milch. Den Messwert finden Sie unter „Gegeben“.

<img src="bilder_Aufgabe/media/bild2.png" />

*Abbildung 1: Die beiden Tassen mit Deckel  
*

**Vorab-Frage:** Ihr Mitbewohner meint: „Ob man die Milch sofort oder später hineingießt, ist egal. Die Energie bleibt ja erhalten.“ Welche Tasse ist nach 45 Minuten wärmer? Kreuzen Sie Ihre Vermutung an und begründen Sie sie in einem Satz, bevor Sie rechnen. In e3) kommen Sie darauf zurück.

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
| erwärmte Milch       | $\vartheta_{M,h} = 70{^\circ}C$   | Trinktemperatur        | $\vartheta_{Tr} = 50{^\circ}C$       |

**<u>Gesucht:</u>**

Welcher Milchkaffee ist nach 45 Minuten wärmer, und warum?

**Der Weg:** Annahmen und Mischtemperatur (**a**), Gleichung für eine Tasse (**b**, **c**), $kA$ aus der Messung (**d**), Temperaturen nach 45 Minuten (**e**), abgegebene Wärmen (**f**). Danach übertragen Sie das Gelernte: erwärmte Milch (**g**), Tassenwärmer (**h**), Badewanne (**i**), Verdunstung ohne Deckel (**j**).

**<u>Hinweis:</u>** Rechnen Sie allgemein und setzen Sie Zahlenwerte erst zum Schluss ein. Zeiten gehen in Sekunden in die Rechnung ein. Temperaturdifferenzen sind in K und °C gleich. Werte in °C heißen auf dem Blatt $\vartheta$. Annahmen, Ergebnisse und häufige Fehler stehen auf der letzten Seite: erst rechnen, dann vergleichen.

**a1)** Welche vereinfachenden Annahmen brauchen Sie, um die Temperaturen in beiden Tassen mit Energiebilanzen zu berechnen? Nennen Sie mindestens vier und begründen Sie jeweils kurz, warum die Annahme hier sinnvoll ist.

**a2)** Bestimmen Sie mit einer Energiebilanz um Kaffee und Milch die Mischtemperatur $\vartheta_{1,0}$ direkt nach dem Zugießen der Milch in Tasse 1. Welche Annahmen aus a1) nutzen Sie dabei?

**b1)** Zeichnen Sie in Abbildung 1 den Bilanzraum um den Inhalt von Tasse 1 nach dem Zugießen ein und kennzeichnen Sie alle Energieströme über seine Grenze.

**b2)** Skizzieren Sie qualitativ den Temperaturverlauf zu einem festen Zeitpunkt vom Inneren der Tasse durch die Tassenwand bis in die Umgebung. Woran erkennen Sie die Annahme „ideal durchmischt“?

**b3)** Vereinfachen Sie die allgemeine Energiebilanz (1) zur instationären globalen Energiebilanz für den Inhalt einer Tasse und begründen Sie mit den Annahmen aus a1), welche Terme entfallen.

**c1)** Bringen Sie die Bilanz aus b3) in die Form $\frac{dT}{dt} + aT = b$ und geben Sie $a$ und $b$ an.

**c2)** Wie lautet die Anfangsbedingung? Lösen Sie die DGL mit der Formelsammlung (Nr. 5.1) oder durch Trennung der Variablen.

**c3)** Welche Temperatur stellt sich nach sehr langer Zeit ($t \rightarrow \infty$) ein, und warum?

**d)** Bestimmen Sie $kA$ aus der Messung in Tasse 2. Welche Annahme brauchen Sie, um diesen Wert auch für Tasse 1 zu verwenden? Ist sie plausibel?

**e1)** Berechnen Sie die Temperatur $\vartheta_{1}$ in Tasse 1 nach 45 Minuten.

**e2)** Berechnen Sie die Temperatur $\vartheta_{K}(45min)$ des schwarzen Kaffees in Tasse 2 nach 45 Minuten.

**e3)** Berechnen Sie die Mischtemperatur $\vartheta_{2}$ in Tasse 2 direkt nach dem Zugießen der Milch. Welche Tasse ist wärmer? Stimmt Ihre Vermutung aus der Vorab-Frage?

<table>
<colgroup>
<col />
<col />
</colgroup>
<thead>
<tr class="header">
<th><img src="bilder_Aufgabe/media/bild3.png" /></th>
<th><p><strong>Simulation zu Teil e:</strong> Die Seite rechnet mit den Werten dieses Blatts. Sie zeigt beide Tassen und die abgegebene Wärme.</p>
<p><strong>Stimmt die Simulation mit Ihrer Rechnung überein, ist nur die Rechnung bestätigt, nicht das Modell. Das prüft nur das Experiment.</strong></p></th>
</tr>
</thead>
<tbody>
</tbody>
</table>

**f1)** Berechnen Sie die Wärmen $Q_{1}$ und $Q_{2}$, die die Inhalte von Tasse 1 und Tasse 2 in den 45 Minuten an die Umgebung abgeben.

**f2)** Zeigen Sie mit einer Energiebilanz um Kaffee und Milch, dass die Differenz $Q_{2} - Q_{1}$ den Temperaturunterschied $\vartheta_{1} - \vartheta_{2}$ aus e) ergibt.

**f3)** Was stimmt an der Aussage Ihres Mitbewohners, und wo liegt der Denkfehler?

**Erwärmte Milch:** Am nächsten Tag wird die Milch für jede Tasse kurz vor dem Zugießen auf $\vartheta_{M,h}$ erwärmt (gleiche Masse und Stoffdaten). Sonst bleibt alles wie in a bis f.

**g1)** Welche Tasse ist jetzt nach 45 Minuten wärmer? Sagen Sie es ohne Rechnung voraus und begründen Sie kurz.

**g2)** Berechnen Sie $\vartheta_{1}$ und $\vartheta_{2}$ nach 45 Minuten.

**g3)** Bei welcher Milchtemperatur $\vartheta_{M,g}$ sind beide Tassen nach 45 Minuten gleich warm?

**<u>Hinweis:</u>** Der Unterschied $\vartheta_{1} - \vartheta_{2}$ hängt linear von der Milchtemperatur ab. Sie kennen ihn aus e3) und g2).

**g4)** Erklären Sie Ihre Ergebnisse aus e3) und g2) mit den Wirkungen der Milch und formulieren Sie daraus eine Regel für Ihren Mitbewohner.

**Tassenwärmer:** Ohne Wärmer kühlt Tasse 1 unter die Trinktemperatur $\vartheta_{Tr}$ ab. Ein Tassenwärmer führt einer Tasse wie Tasse 1 (gleicher Inhalt, gleiches $kA$) von Anfang an den konstanten Wärmestrom ${\dot{Q}}_{W}$ zu.

**h1)** Wie lange dauert es ohne Wärmer, bis der Kaffee in Tasse 1 auf $\vartheta_{Tr}$ abgekühlt ist?

**h2)** Erweitern Sie die Bilanz aus b3) um den Wärmestrom des Tassenwärmers, bringen Sie sie in die Form (3) und lösen Sie sie für die Anfangsbedingung $T(t = 0s) = T_{1,0}$. Welche Temperatur stellt sich nach langer Zeit ein? Welche Annahme kommt hier hinzu?

**h3)** Welchen Wärmestrom ${\dot{Q}}_{W}$ muss der Tassenwärmer liefern, damit sich die Trinktemperatur $\vartheta_{Tr}$ einstellt? Wie warm ist der Kaffee dann nach 45 Minuten?

**Badewanne:** Sie baden 30 Minuten, am Ende soll das Wasser noch 37 °C haben. Weg A: Sie lassen die Wanne mit 40 °C voll laufen, sie kühlt auf 37 °C ab. Weg B: Sie starten mit weniger Wasser bei 37 °C und lassen heißes Wasser so nachlaufen, dass es immer 37 °C hat. Am Ende ist in beiden Wannen gleich viel Wasser.

**i1)** Skizzieren Sie qualitativ den Temperaturverlauf $\vartheta(t)$ beider Wege in einem Diagramm, zusammen mit der Raumtemperatur $\vartheta_{u}$.

**i2)** Welcher Weg braucht weniger Energie? Begründen Sie mit einer Energiebilanz um das Wasser in der Wanne. Welche Idee aus diesem Blatt steckt darin?

**Ohne Deckel:** Eine offene Tasse verliert zusätzlich Energie durch Verdunstung. Sie wollen die Energie $Q_{V}$ bestimmen, die eine offene Tasse Kaffee in 60 Minuten durch Verdunstung verliert.

**j1)** Entwerfen Sie dazu ein Experiment. Skizzieren Sie den Aufbau und nennen Sie die Messgrößen und Messgeräte. Welche Annahme aus a1) geben Sie dabei auf?

**j2)** Geben Sie an, wie Sie $Q_{V}$ aus Ihren Messwerten berechnen. Welcher Term der allgemeinen Energiebilanz (1) beschreibt diesen Energiestrom?

**j3)** Nennen Sie zwei Fehlerquellen und wie Sie diese klein halten.

**j4)** Was halten Sie bei Ihrem Experiment konstant, und wie groß erwarten Sie den Effekt? Reicht die Auflösung Ihrer Messgeräte dafür?

**Experiment: zwei Tassen mit Deckel**

Zwei gleiche, vorgewärmte Tassen mit Deckel stehen auf Filzuntersetzern und bekommen je 200 ml heißen Kaffee. In jedem Deckel steckt ein Thermometer, der Fühler reicht bis in die Mitte. Sobald sich die Anzeige am Thermometer eingestellt hat, starten Sie die Uhr ($t = 0$). Tasse 1 bekommt dann sofort 100 ml kalte Milch, Tasse 2 erst nach 45 Minuten. Schwenken Sie jede Tasse nach der Milch kurz. Notieren Sie die Temperatur beider Tassen bei $t = 0$ und danach alle 5 Minuten. Ohne eigenes Experiment nutzen Sie die Beispielwerte auf der letzten Seite.

Raumtemperatur: \_\_\_\_\_\_\_\_ °C Milchtemperatur: \_\_\_\_\_\_\_\_ °C

| **Zeit** $t$ **in min** | **Tasse 1:** $\vartheta$ **in °C** | **Tasse 2:** $\vartheta$ **in °C** |
|-------------------------|------------------------------------|------------------------------------|
| 0                       |                                    |                                    |
| 0, nach der Milch       |                                    |                                    |
| 5                       |                                    |                                    |
| 10                      |                                    |                                    |
| 15                      |                                    |                                    |
| 20                      |                                    |                                    |
| 25                      |                                    |                                    |
| 30                      |                                    |                                    |
| 35                      |                                    |                                    |
| 40                      |                                    |                                    |
| 45                      |                                    |                                    |
| 45, nach der Milch      |                                    |                                    |

**Vor der Messung:**

1\) Warum werden die Tassen vorgewärmt, abgedeckt und auf Filz gestellt, und warum sitzt der Fühler in der Mitte? Ordnen Sie jedem Schritt eine Annahme aus a1) zu.

2\) Skizzieren Sie mit Ihren Ergebnissen aus e) den erwarteten Verlauf beider Tassen in einem $\vartheta$-$t$-Diagramm. Ab welchem gemessenen Unterschied würden Sie Ihre Antwort auf die Vorab-Frage als bestätigt ansehen?

**Nach der Messung:**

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

| **Teil**  | **Annahmen**                                | **Ergebnis**                                                                                                                                                                                               | **Wenn es nicht passt**                                                        |
|-----------|---------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------|
| a2        | 1, 6                                        | $\vartheta_{1,0} = 55,49{^\circ}C$                                                                                                                                                                         | 55,00 °C: nach dem Volumen statt nach $mc_{p}$ gewichtet                       |
| b1, b2    |                                             | Bilanzraum: Inhalt von Tasse 1, über die Grenze nur ${\dot{Q}}_{ab}$. Profil: im Inhalt waagerecht (ideal durchmischt), in der Wand linear fallend, außen in der Luft der größte Abfall                    |                                                                                |
| b3        | 1, 2, 3, 5, 6                               | $mc_{p}\frac{dT}{dt} = - kA\left( T - T_{u} \right)$                                                                                                                                                       | Temperatur steigt: Vorzeichen von ${\dot{Q}}_{ab}$ prüfen                      |
| c1 bis c3 | wie b3                                      | $a = \frac{kA}{mc_{p}}$, $b = aT_{u}$; $T(t) = T_{u} + \left( T_{0} - T_{u} \right) \cdot \exp( - at)$; $T(t \rightarrow \infty) = T_{u}$, weil erst dann keine Wärme mehr abgegeben wird                  |                                                                                |
| d         | 3; gleiches $kA$ für Tasse 1                | $kA = 0,1994\frac{W}{K}$; gleiches $kA$ nur grob (Tasse 1 voller, $kA$ bis etwa 25 % größer), für die Antwort unkritisch                                                                                   | 11,96 W/K: Zeit in Minuten                                                     |
| e1 bis e3 | wie d                                       | $\vartheta_{1} = 43,01{^\circ}C$, $\vartheta_{K}(45min) = 51,51{^\circ}C$, $\vartheta_{2} = 36,31{^\circ}C$                                                                                                | 38,64 °C: in Tasse 1 nur mit $m_{K}c_{p,K}$ gerechnet                          |
| f1, f2    | 2, 5, 6                                     | $Q_{1} = 15,50kJ$, $Q_{2} = 23,82kJ$; $\vartheta_{1} - \vartheta_{2} = 6,69K$                                                                                                                              | $Q_{2}$ = 35,38 kJ: in Tasse 2 schon während der Wartezeit mit Milch gerechnet |
| f3        |                                             | Richtig: Die Energie von Inhalt und Umgebung zusammen bleibt erhalten, beide Tassen starten gleich. Denkfehler: Der Inhalt allein ist nicht abgeschlossen; der heißere schwarze Kaffee gibt mehr Wärme ab. |                                                                                |
| g1 bis g4 | wie e                                       | 56,78 °C und 57,55 °C (Zuordnung selbst bestimmen); $\vartheta_{M,g} = 63,2{^\circ}C$. Regel: kalte Milch sofort, Milch über dem Kipppunkt erst kurz vor dem Trinken                                       | 36,31 °C: in Tasse 2 die erwärmte Milch vergessen                              |
| h1        | wie e                                       | $t = 17,4min$                                                                                                                                                                                              | 72,0 min: mit $\vartheta_{K,0}$ statt $\vartheta_{1,0}$                        |
| h2, h3    | neu: Der Wärmer heizt nur den Inhalt        | $T(t \rightarrow \infty) = T_{u} + \frac{{\dot{Q}}_{W}}{kA}$; ${\dot{Q}}_{W} = 5,98W$, $\vartheta(45min) = 53,56{^\circ}C$                                                                                 |                                                                                |
| i1, i2    | 1, 3, 4; bei B kommt ${\dot{H}}_{zu}$ hinzu | A fällt leicht gekrümmt von 40 auf 37 °C, B bleibt waagerecht bei 37 °C, beide weit über $\vartheta_{u}$. B braucht weniger Energie: gleicher Endzustand, aber A ist immer wärmer und gibt mehr Wärme ab   | „gleich viel“: Der Endzustand ist gleich, die abgegebene Wärme nicht           |
| j         | 2 entfällt                                  | mehrere Wege richtig; am direktesten die Wägung: $Q_{V} = \Delta m \cdot \Delta h_{v}$, etwa 10 g in 60 min; Term ${\dot{H}}_{ab}$ (Dampf)                                                                 |                                                                                |

**Experiment**

Beispielwerte (vorläufig: berechnet mit dem Modell einschließlich vorgewärmter Tasse, bis Messwerte aus dem Probelauf vorliegen; Raum 20 °C, Milch 5 °C):

| $t$ in min    | 0    | 5    | 10   | 15   | 20   | 25   | 30   | 35   | 40   | 45   |
|---------------|------|------|------|------|------|------|------|------|------|------|
| Tasse 1 in °C | 59,7 | 57,7 | 55,7 | 53,9 | 52,2 | 50,6 | 49,0 | 47,5 | 46,1 | 44,8 |
| Tasse 2 in °C | 80,0 | 75,9 | 72,0 | 68,4 | 65,1 | 62,0 | 59,1 | 56,4 | 53,9 | 51,5 |

Vor der Milch haben beide Tassen 80,0 °C. Nach der Milch: Tasse 1 59,7 °C bei 0 min, Tasse 2 38,9 °C bei 45 min.

**Kurzantworten zum Experiment**

| **Nr.** | **Kurzantwort**                                                                                                                                                              |
|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1       | Vorwärmen: Annahme 5. Deckel: Annahme 2. Filz: Annahme 3. Fühler in der Mitte: Annahme 1 (nach der Milch schwenken).                                                         |
| 2       | Tasse 2 liegt bis 45 min über Tasse 1 und springt beim Zugießen darunter. Bestätigt erst, wenn der Unterschied deutlich größer ist als etwa 1 K (zwei Ablesungen je ±0,5 K). |
| 3       | Am stärksten weichen die Mischtemperaturen ab, weil die Tasse mitmischt. Unterschied etwa 5,9 statt 6,69 K, Tasse 1 bleibt wärmer.                                           |
| 4       | Im Modell größer als in der Realität: Tasse ohne Wärmekapazität, gleiches $kA$. Eher kleiner: konstantes $kA$, kein Dampf. Kaum: Boden auf Filz, Durchmischung, Raum.        |
| 5       | Thermobecher: fast kein Unterschied. Ohne Deckel: größer, aber das Modell gilt nicht mehr. Deutlicher: mehr oder kältere Milch, genaueres Thermometer, Wiederholungen.       |
