**Tutorium 5: Wärmebilanzen (instationär, global)**

*Grundlagen: instationäre globale Energiebilanz*

<img src="bilder_Aufgabe_mit_Ergebnissen/media/bild1.png" />*Mit einer Energiebilanz lassen sich zeitliche Temperaturverläufe bestimmen. Global heißt: Der Bilanzraum umfasst den ganzen Inhalt, etwa einer Tasse. Achten Sie darauf, wo Wärme- und Enthalpieströme ein- und austreten.*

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

<img src="bilder_Aufgabe_mit_Ergebnissen/media/bild2.png" />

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

**<u>Hinweis:</u>** Rechnen Sie allgemein und setzen Sie Zahlenwerte erst zum Schluss ein. Zeiten gehen in Sekunden in die Rechnung ein. Temperaturdifferenzen sind in K und °C gleich. Werte in °C heißen auf dem Blatt $\vartheta$.

**a1)** Welche vereinfachenden Annahmen brauchen Sie, um die Temperaturen in beiden Tassen mit Energiebilanzen zu berechnen? Nennen Sie mindestens vier und begründen Sie jeweils kurz, warum die Annahme hier sinnvoll ist.

Für alle weiteren Teile gelte:

1\. Der Tasseninhalt sei ideal durchmischt; die Milch mische sich sofort und ohne Wärmeverlust.

2\. Unter dem Deckel entweiche kein Wasserdampf; die Masse des Inhalts bleibe konstant.

3\. Die Wärme gehe über Wand, Boden und Deckel an die Umgebung; die gesamte Wärmeabgabe sei ${\dot{Q}}_{ab} = kA\left( T - T_{u} \right)$ mit konstantem $kA$.

4\. Die Umgebungstemperatur sei konstant.

5\. Die Wärmekapazität von Tasse und Deckel sei vernachlässigbar.

6\. Kaffee (Stoffdaten von Wasser) und Milch seien inkompressibel ($c_{p} = c_{v}$), ihre Stoffdaten konstant.

**a2)** Bestimmen Sie mit einer Energiebilanz um Kaffee und Milch die Mischtemperatur $\vartheta_{1,0}$ direkt nach dem Zugießen der Milch in Tasse 1. Welche Annahmen aus a1) nutzen Sie dabei?

$$\vartheta_{1,0} = 55,49{^\circ}C$$

**b1)** Zeichnen Sie in Abbildung 1 den Bilanzraum um den Inhalt von Tasse 1 nach dem Zugießen ein und kennzeichnen Sie alle Energieströme über seine Grenze.

**b2)** Skizzieren Sie qualitativ den Temperaturverlauf zu einem festen Zeitpunkt vom Inneren der Tasse durch die Tassenwand bis in die Umgebung. Woran erkennen Sie die Annahme „ideal durchmischt“?

**b3)** Vereinfachen Sie die allgemeine Energiebilanz (1) zur instationären globalen Energiebilanz für den Inhalt einer Tasse und begründen Sie mit den Annahmen aus a1), welche Terme entfallen.

$$mc_{p}\frac{dT}{dt} = - kA\left( T - T_{u} \right)$$

**c1)** Bringen Sie die Bilanz aus b3) in die Form $\frac{dT}{dt} + aT = b$ und geben Sie $a$ und $b$ an.

$$a = \frac{kA}{mc_{p}},\quad\quad b = \frac{kA}{mc_{p}}T_{u}$$

**c2)** Wie lautet die Anfangsbedingung? Lösen Sie die DGL mit der Formelsammlung (Nr. 5.1) oder durch Trennung der Variablen.

$$T(t) = T_{u} + \left( T_{0} - T_{u} \right) \cdot \exp\left( - \frac{kA}{mc_{p}}t \right)$$

**c3)** Welche Temperatur stellt sich nach sehr langer Zeit ($t \rightarrow \infty$) ein, und warum?

$$T(t \rightarrow \infty) = T_{u}$$

**d)** Bestimmen Sie $kA$ aus der Messung in Tasse 2. Welche Annahme brauchen Sie, um diesen Wert auch für Tasse 1 zu verwenden? Ist sie plausibel?

$$kA = 0,1994\frac{W}{K}$$

**e1)** Berechnen Sie die Temperatur $\vartheta_{1}$ in Tasse 1 nach 45 Minuten.

$$\vartheta_{1} = 43,01{^\circ}C$$

**e2)** Berechnen Sie die Temperatur $\vartheta_{K}(45min)$ des schwarzen Kaffees in Tasse 2 nach 45 Minuten.

$$\vartheta_{K}(45min) = 51,51{^\circ}C$$

**e3)** Berechnen Sie die Mischtemperatur $\vartheta_{2}$ in Tasse 2 direkt nach dem Zugießen der Milch. Welche Tasse ist wärmer? Stimmt Ihre Vermutung aus der Vorab-Frage?

$$\vartheta_{2} = 36,31{^\circ}C$$

<table>
<colgroup>
<col />
<col />
</colgroup>
<thead>
<tr class="header">
<th><img src="bilder_Aufgabe_mit_Ergebnissen/media/bild3.png" /></th>
<th><p><strong>Simulation zu Teil e:</strong> Die Seite rechnet mit den Werten dieses Blatts. Sie zeigt beide Tassen und die abgegebene Wärme.</p>
<p><strong>Stimmt die Simulation mit Ihrer Rechnung überein, ist nur die Rechnung bestätigt, nicht das Modell. Das prüft nur das Experiment.</strong></p></th>
</tr>
</thead>
<tbody>
</tbody>
</table>

**f1)** Berechnen Sie die Wärmen $Q_{1}$ und $Q_{2}$, die die Inhalte von Tasse 1 und Tasse 2 in den 45 Minuten an die Umgebung abgeben.

$$Q_{1} = 15,50kJ,\quad\quad Q_{2} = 23,82kJ$$

**f2)** Zeigen Sie mit einer Energiebilanz um Kaffee und Milch, dass die Differenz $Q_{2} - Q_{1}$ den Temperaturunterschied $\vartheta_{1} - \vartheta_{2}$ aus e) ergibt.

$$\vartheta_{1} - \vartheta_{2} = \frac{Q_{2} - Q_{1}}{m_{K}c_{p,K} + m_{M}c_{p,M}} = 6,69K$$

**f3)** Was stimmt an der Aussage Ihres Mitbewohners, und wo liegt der Denkfehler?

**Erwärmte Milch:** Am nächsten Tag wird die Milch für jede Tasse kurz vor dem Zugießen auf $\vartheta_{M,h}$ erwärmt (gleiche Masse und Stoffdaten). Sonst bleibt alles wie in a bis f.

**g1)** Welche Tasse ist jetzt nach 45 Minuten wärmer? Sagen Sie es ohne Rechnung voraus und begründen Sie kurz.

**g2)** Berechnen Sie $\vartheta_{1}$ und $\vartheta_{2}$ nach 45 Minuten.

$56,78{^\circ}C$ und $57,55{^\circ}C$ (Zuordnung selbst bestimmen)

**g3)** Bei welcher Milchtemperatur $\vartheta_{M,g}$ sind beide Tassen nach 45 Minuten gleich warm?

**<u>Hinweis:</u>** Der Unterschied $\vartheta_{1} - \vartheta_{2}$ hängt linear von der Milchtemperatur ab. Sie kennen ihn aus e3) und g2).

$$\vartheta_{M,g} = 63,2{^\circ}C$$

**g4)** Erklären Sie Ihre Ergebnisse aus e3) und g2) mit den Wirkungen der Milch und formulieren Sie daraus eine Regel für Ihren Mitbewohner.

**Tassenwärmer:** Ohne Wärmer kühlt Tasse 1 unter die Trinktemperatur $\vartheta_{Tr}$ ab. Ein Tassenwärmer führt einer Tasse wie Tasse 1 (gleicher Inhalt, gleiches $kA$) von Anfang an den konstanten Wärmestrom ${\dot{Q}}_{W}$ zu.

**h1)** Wie lange dauert es ohne Wärmer, bis der Kaffee in Tasse 1 auf $\vartheta_{Tr}$ abgekühlt ist?

$$t = 1047s = 17,4min$$

**h2)** Erweitern Sie die Bilanz aus b3) um den Wärmestrom des Tassenwärmers, bringen Sie sie in die Form (3) und lösen Sie sie für die Anfangsbedingung $T(t = 0s) = T_{1,0}$. Welche Temperatur stellt sich nach langer Zeit ein? Welche Annahme kommt hier hinzu?

$$T(t) = T_{u} + \frac{{\dot{Q}}_{W}}{kA} + \left( T_{1,0} - T_{u} - \frac{{\dot{Q}}_{W}}{kA} \right) \cdot \exp\left( - \frac{kA}{mc_{p}}t \right)$$

$$T(t \rightarrow \infty) = T_{u} + \frac{{\dot{Q}}_{W}}{kA}$$

**h3)** Welchen Wärmestrom ${\dot{Q}}_{W}$ muss der Tassenwärmer liefern, damit sich die Trinktemperatur $\vartheta_{Tr}$ einstellt? Wie warm ist der Kaffee dann nach 45 Minuten?

$${\dot{Q}}_{W} = 5,98W,\quad\quad\vartheta(45min) = 53,56{^\circ}C$$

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
