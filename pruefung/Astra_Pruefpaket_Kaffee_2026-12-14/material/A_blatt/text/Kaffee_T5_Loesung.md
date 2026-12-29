**Tutorium 5: Wärmebilanzen (instationär, global)**

*Grundlagen: instationäre globale Energiebilanz*

<img src="bilder_Loesung/media/bild1.png" />*Mit einer Energiebilanz lassen sich zeitliche Temperaturverläufe bestimmen. Global heißt: Der Bilanzraum umfasst den ganzen Inhalt, etwa einer Tasse. Achten Sie darauf, wo Wärme- und Enthalpieströme ein- und austreten.*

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

<img src="bilder_Loesung/media/bild2.png" />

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

<u>Lösung:</u>

**a1)** Begründung und Grenze jeder Annahme; vier mit Begründung genügen.

- *Ideal durchmischt:* Umrühren gleicht Unterschiede im Kaffee aus; der größte Temperaturabfall liegt außen in der Luft (b2). Nur so hat jede Tasse eine Temperatur $T(t)$, und die globale Bilanz gilt.

- *Mischen sofort und ohne Wärmeverlust:* Das Zugießen dauert Sekunden, das Abkühlen viele Minuten (Zeitkonstante etwa 103,8 min, Teil d).

- *Kein Dampf entweicht:* Der Deckel hält den Dampf zurück; was unter dem Deckel kondensiert, tropft zurück. Ohne Deckel käme ein Enthalpiestrom des Dampfes hinzu (Teil j).

- *Wärmeabgabe* $kA\left( T - T_{u} \right)$ *mit konstantem* $kA$*:* Konvektion und Strahlung wachsen mit der Temperaturdifferenz. In Wirklichkeit hängt $kA$ leicht von der Temperatur ab (Experiment 4). Ob $kA$ für beide Tassen gleich ist, prüfen Sie in d).

- *Umgebungstemperatur konstant:* Die abgegebenen höchstens rund 25 kJ würden selbst die Luft einer kleinen Küche (50 m³) nur um etwa 0,4 K erwärmen; Wände und Möbel nehmen das meiste auf.

- *Wärmekapazität von Tasse und Deckel vernachlässigbar:* Die Tasse ist vorgewärmt und nimmt zu Beginn keine Wärme auf. Klein ist ihre Wärmekapazität aber nicht (300 g Keramik: etwa 255 J/K, rund 31 % von $m_{K}c_{p,K}$); diese Vereinfachung prüft das Experiment.

- *Stoffdaten konstant:* $c_{p}$ von Wasser ändert sich zwischen 20 und 80 °C um weniger als 1 %.

Nicht sinnvoll sind zum Beispiel „keine Wärmeverluste“ (dann bliebe der Kaffee heiß), „Strahlung vernachlässigen“ oder „Tasse ideal isoliert“: Strahlung und Wärmeleitung durch die Wand stecken in $kA$.

**a2)** Energiebilanz um Kaffee und Milch zusammen (geschlossenes System, keine Wärmeabgabe während des Mischens): Die innere Energie bleibt gleich, $U_{nachher} = U_{vorher}$. Genutzt werden die Annahmen 1 (ideal durchmischt, Mischen ohne Wärmeverlust) und 6 (Stoffdaten konstant).

| $$m_{K}c_{p,K}\left( T_{1,0} - T_{K,0} \right) + m_{M}c_{p,M}\left( T_{1,0} - T_{M} \right) = 0$$ | \(4\) |
|---------------------------------------------------------------------------------------------------|-------|

Mit $m_{K} = \rho_{K}V_{K} = 0,2000kg$ und $m_{M} = \rho_{M}V_{M} = 0,1030kg$ ist $m_{K}c_{p,K} = 836,0\frac{J}{K}$ und $m_{M}c_{p,M} = 405,8\frac{J}{K}$. Umstellen nach $T_{1,0}$:

| $$T_{1,0} = \frac{m_{K}c_{p,K}T_{K,0} + m_{M}c_{p,M}T_{M}}{m_{K}c_{p,K} + m_{M}c_{p,M}}$$                                          | \(5\) |
|------------------------------------------------------------------------------------------------------------------------------------|-------|
| $$T_{1,0} = \frac{836,0\frac{J}{K} \cdot 353,15K + 405,8\frac{J}{K} \cdot 278,15K}{1241,8\frac{J}{K}} = 328,64K = 55,49{^\circ}C$$ |       |

**b1)** Zeichnen Sie in Abbildung 1 den Bilanzraum um den Inhalt von Tasse 1 nach dem Zugießen ein und kennzeichnen Sie alle Energieströme über seine Grenze.

**b2)** Skizzieren Sie qualitativ den Temperaturverlauf zu einem festen Zeitpunkt vom Inneren der Tasse durch die Tassenwand bis in die Umgebung. Woran erkennen Sie die Annahme „ideal durchmischt“?

**b3)** Vereinfachen Sie die allgemeine Energiebilanz (1) zur instationären globalen Energiebilanz für den Inhalt einer Tasse und begründen Sie mit den Annahmen aus a1), welche Terme entfallen.

$$mc_{p}\frac{dT}{dt} = - kA\left( T - T_{u} \right)$$

<u>Lösung:</u>

**b1)** Bilanzraum ist der Inhalt von Tasse 1 (Kaffee und Milch, dazu der Luftraum unter dem Deckel), knapp innerhalb von Wand, Boden und Deckel. Über seine Grenze geht nur der Wärmestrom ${\dot{Q}}_{ab}$ an die Umgebung, durch Wand, Boden und Deckel; Stoff tritt weder ein noch aus (Verdunstung und Kondensation unter dem Deckel bleiben im Bilanzraum). Die Wärmekapazität der Luft ist vernachlässigbar.

<img src="bilder_Loesung/media/bild3.png" />

*Abbildung 2: Bilanzraum um den Inhalt von Tasse 1*

**b2)** Im Inhalt ist die Temperatur überall gleich (waagerechte Linie): Das ist die Annahme „ideal durchmischt“ und die Voraussetzung der globalen Bilanz. An der Innenseite der Wand fällt die Temperatur in einer dünnen Grenzschicht wenig ab, in der Wand linear (Wärmeleitung), in der Luftgrenzschicht außen am stärksten, bis auf $\vartheta_{u}$; außen liegt der größte Wärmewiderstand. Ohne Umrühren bildet sich auch im Kaffee ein Temperaturgefälle zur Wand (gestrichelt).

<img src="bilder_Loesung/media/bild4.png" />

*Abbildung 3: Temperaturverlauf von der Tassenmitte bis in die Umgebung*

**b3)** In der allgemeinen Energiebilanz (1) entfallen ${\dot{H}}_{zu} = {\dot{H}}_{ab} = 0$ (geschlossenes System: Deckel, kein Dampf entweicht, kein Zu- oder Ablauf), ${\dot{Q}}_{zu} = 0$ (der gesamte Austausch mit der Umgebung steckt in ${\dot{Q}}_{ab}$) und ${\dot{Q}}_{KV} = 0$ (keine Wärmequelle im Inhalt). Mit $dU = mc_{p}dT$ und ${\dot{Q}}_{ab} = kA\left( T - T_{u} \right)$ folgt:

| $$mc_{p}\frac{dT}{dt} = - kA\left( T - T_{u} \right)$$ | \(6\) |
|--------------------------------------------------------|-------|

Für $T > T_{u}$ ist die rechte Seite negativ, der Inhalt kühlt ab. Für Tasse 1 ist $mc_{p} = m_{K}c_{p,K} + m_{M}c_{p,M}$, für den schwarzen Kaffee in Tasse 2 bis zum Zugießen $mc_{p} = m_{K}c_{p,K}$. Genutzt werden die Annahmen 1 (eine Temperatur $T(t)$), 2 (keine Enthalpieströme), 3 (Wärmeabgabe), 5 (nur der Inhalt speichert) und 6 ($dU = mc_{p}dT$).

**c1)** Bringen Sie die Bilanz aus b3) in die Form $\frac{dT}{dt} + aT = b$ und geben Sie $a$ und $b$ an.

$$a = \frac{kA}{mc_{p}},\quad\quad b = \frac{kA}{mc_{p}}T_{u}$$

**c2)** Wie lautet die Anfangsbedingung? Lösen Sie die DGL mit der Formelsammlung (Nr. 5.1) oder durch Trennung der Variablen.

$$T(t) = T_{u} + \left( T_{0} - T_{u} \right) \cdot \exp\left( - \frac{kA}{mc_{p}}t \right)$$

**c3)** Welche Temperatur stellt sich nach sehr langer Zeit ($t \rightarrow \infty$) ein, und warum?

$$T(t \rightarrow \infty) = T_{u}$$

<u>Lösung:</u>

**c1)** Division durch $mc_{p}$ und Umstellen:

| $$\frac{dT}{dt} + \frac{kA}{mc_{p}}T = \frac{kA}{mc_{p}}T_{u}$$ | \(7\) |
|-----------------------------------------------------------------|-------|
| $$a = \frac{kA}{mc_{p}},\quad\quad b = \frac{kA}{mc_{p}}T_{u}$$ |       |

**c2)** Anfangsbedingung: $T(t = 0s) = T_{0}$, die Temperatur direkt nach dem Eingießen bzw. Zugießen. Allgemeine Lösung nach Formelsammlung Nr. 5.1:

| $$T(t) = \frac{b}{a} + Ce^{- at} = T_{u} + C \cdot \exp\left( - \frac{kA}{mc_{p}}t \right)$$ | \(8\) |
|----------------------------------------------------------------------------------------------|-------|

Aus der Anfangsbedingung folgt $T_{0} = T_{u} + C$, also $C = T_{0} - T_{u}$:

| $$T(t) = T_{u} + \left( T_{0} - T_{u} \right) \cdot \exp\left( - \frac{kA}{mc_{p}}t \right)$$ | \(9\) |
|-----------------------------------------------------------------------------------------------|-------|

Gleichwertig durch Trennung der Variablen: $\int_{T_{0}}^{T}\frac{dT}{T - T_{u}} = - \frac{kA}{mc_{p}}\int_{0}^{t}dt$, also $\ln\frac{T - T_{u}}{T_{0} - T_{u}} = - \frac{kA}{mc_{p}}t$.

**c3)** Für $t \rightarrow \infty$ geht die e-Funktion gegen null, $T$ nähert sich dem stationären Endwert $b/a = T_{u}$. Begründung mit der Bilanz: Stationär ist $dT/dt = 0$, also $kA\left( T - T_{u} \right) = 0$ und $T = T_{u}$. Solange der Inhalt wärmer als die Umgebung ist, gibt er Wärme ab und kühlt weiter ab.

**d)** Bestimmen Sie $kA$ aus der Messung in Tasse 2. Welche Annahme brauchen Sie, um diesen Wert auch für Tasse 1 zu verwenden? Ist sie plausibel?

$$kA = 0,1994\frac{W}{K}$$

<u>Lösung:</u>

**d)** Lösung (9) für den schwarzen Kaffee ($mc_{p} = m_{K}c_{p,K}$, $T_{0} = T_{K,0}$) nach $kA$ umstellen und die Messung einsetzen ($t = 600s$):

| $$kA = - \frac{m_{K}c_{p,K}}{t}\ln\frac{T_{K}(t) - T_{u}}{T_{K,0} - T_{u}}$$   | \(10\) |
|--------------------------------------------------------------------------------|--------|
| $$kA = - \frac{836,0\frac{J}{K}}{600s}\ln\frac{52K}{60K} = 0,1994\frac{W}{K}$$ |        |

Annahmen für Tasse 1: Beide Tassen und Deckel sind baugleich, und $kA$ ist mit und ohne Milch gleich. Das stimmt nur grob: Mit Milch steht der Inhalt höher (bei 8 cm Innendurchmesser 6,0 statt 4,0 cm). Die Wärme abgebende Fläche und damit $kA$ sind also bis zu etwa 25 % größer, der Unterschied in e3) sinkt dann auf etwa 4,3 K. Für die Frage ist das unkritisch: Erst ein um 79,3 % größeres $kA$ in Tasse 1 würde die Aussage aus e) umdrehen.

Zur Einordnung: $mc_{p}/kA$ ist die Zeitkonstante der Abkühlung, 69,9 min ohne und 103,8 min mit Milch. Bezogen auf rund 200 cm² Oberfläche ist $kA/A \approx 10\frac{W}{m^{2}K}$, ein typischer Wert für freie Konvektion und Strahlung.

**e1)** Berechnen Sie die Temperatur $\vartheta_{1}$ in Tasse 1 nach 45 Minuten.

$$\vartheta_{1} = 43,01{^\circ}C$$

**e2)** Berechnen Sie die Temperatur $\vartheta_{K}(45min)$ des schwarzen Kaffees in Tasse 2 nach 45 Minuten.

$$\vartheta_{K}(45min) = 51,51{^\circ}C$$

**e3)** Berechnen Sie die Mischtemperatur $\vartheta_{2}$ in Tasse 2 direkt nach dem Zugießen der Milch. Welche Tasse ist wärmer? Stimmt Ihre Vermutung aus der Vorab-Frage?

$$\vartheta_{2} = 36,31{^\circ}C$$

<u>Lösung:</u>

**e1)** Tasse 1: Anfangsbedingung $T(0s) = T_{1,0}$ und $mc_{p} = m_{K}c_{p,K} + m_{M}c_{p,M} = 1241,8\frac{J}{K}$ in (9):

<table>
<colgroup>
<col />
<col />
</colgroup>
<thead>
<tr class="header">
<th><span class="math display">$$T_{1} = T_{u} + \left( T_{1,0} - T_{u} \right) \cdot \exp\left( - \frac{kAt}{m_{K}c_{p,K} + m_{M}c_{p,M}} \right)$$</span></th>
<th>(11)</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><span class="math display">$$T_{1} = 293,15K + 35,49K \cdot \exp\left( - \frac{0,1994\frac{W}{K} \cdot 2700s}{1241,8\frac{J}{K}} \right)$$</span></p>
<p><span class="math display"><em>T</em><sub>1</sub> = 293, 15<em>K</em> + 35, 49<em>K</em> ⋅ 0, 64823 = 316, 16<em>K</em> = 43, 01<sup>∘</sup><em>C</em></span></p></td>
<td></td>
</tr>
</tbody>
</table>

**e2)** Tasse 2 bis zum Zugießen: Anfangsbedingung $T(0s) = T_{K,0}$ und $mc_{p} = m_{K}c_{p,K} = 836,0\frac{J}{K}$:

| $$T_{K}(45min) = T_{u} + \left( T_{K,0} - T_{u} \right) \cdot \exp\left( - \frac{kAt}{m_{K}c_{p,K}} \right)$$ | \(12\) |
|---------------------------------------------------------------------------------------------------------------|--------|
| $$T_{K}(45min) = 293,15K + 60,00K \cdot 0,52521 = 324,66K = 51,51{^\circ}C$$                                  |        |

**e3)** Mischen wie in a2), jetzt mit $T_{K}(45min)$ statt $T_{K,0}$:

| $$T_{2} = \frac{m_{K}c_{p,K}T_{K}(45min) + m_{M}c_{p,M}T_{M}}{m_{K}c_{p,K} + m_{M}c_{p,M}}$$                                     | \(13\) |
|----------------------------------------------------------------------------------------------------------------------------------|--------|
| $$T_{2} = \frac{836,0\frac{J}{K} \cdot 324,66K + 405,8\frac{J}{K} \cdot 278,15K}{1241,8\frac{J}{K}} = 309,46K = 36,31{^\circ}C$$ |        |

Tasse 1 ist um 6,69 K wärmer. Beim Zugießen sinkt die Temperatur in Tasse 2 nur um 15,20 K, in Tasse 1 (a2) um 24,51 K, weil der Kaffee dann der Milch näher ist. Trotzdem ist Tasse 2 am Ende kälter; warum, zeigt Teil f. Zur Vorab-Frage: Häufige Vermutungen sind „gleich warm“ (die Energie bleibt erhalten) und „Tasse 2“ (der schwarze Kaffee bleibt heißer, und der Sprung beim Zugießen ist kleiner); warum beide nicht zutreffen, zeigt Teil f.

<table>
<colgroup>
<col />
<col />
</colgroup>
<thead>
<tr class="header">
<th><img src="bilder_Loesung/media/bild5.png" /></th>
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

<u>Lösung:</u>

**f1)** Ohne Arbeit und bei konstanter Masse ist die abgegebene Wärme gleich der Abnahme der inneren Energie während des Abkühlens:

| $$Q_{1} = \left( m_{K}c_{p,K} + m_{M}c_{p,M} \right)\left( T_{1,0} - T_{1} \right) = 1241,8\frac{J}{K} \cdot 12,48K = 15,50kJ$$ | \(14\) |
|---------------------------------------------------------------------------------------------------------------------------------|--------|
| $$Q_{2} = m_{K}c_{p,K}\left( T_{K,0} - T_{K}(45min) \right) = 836,0\frac{J}{K} \cdot 28,49K = 23,82kJ$$                         | \(15\) |

**f2)** Energiebilanz um Kaffee und Milch über die ganze Wartezeit: Beide Tassen starten mit derselben inneren Energie $U_{an} = m_{K}c_{p,K}T_{K,0} + m_{M}c_{p,M}T_{M}$ (bis auf denselben Bezugswert; das Mischen ändert $U$ nicht). Am Ende enthalten beide dieselben Massen, also $U_{end,i} = \left( m_{K}c_{p,K} + m_{M}c_{p,M} \right)T_{i}$, und jede hat ihre Wärme abgegeben: $U_{end,i} = U_{an} - Q_{i}$. Die Differenz beider Bilanzen ergibt:

| $$\left( m_{K}c_{p,K} + m_{M}c_{p,M} \right)\left( T_{1} - T_{2} \right) = Q_{2} - Q_{1}$$                       | \(16\) |
|------------------------------------------------------------------------------------------------------------------|--------|
| $$T_{1} - T_{2} = \frac{Q_{2} - Q_{1}}{m_{K}c_{p,K} + m_{M}c_{p,M}} = \frac{8,31kJ}{1241,8\frac{J}{K}} = 6,69K$$ |        |

Der Temperaturunterschied entsteht also allein dadurch, dass Tasse 2 mehr Wärme abgegeben hat.

**f3)** Richtig ist: Beim Mischen bleibt die Energie erhalten (a2), und über die Wartezeit bleibt die Energie von Tasseninhalt und Umgebung zusammen erhalten. Der Denkfehler ist der Schluss, deshalb sei der Zeitpunkt egal: Der Tasseninhalt ist kein abgeschlossenes System, er gibt Wärme an die Umgebung ab, und wie viel, hängt vom Temperaturverlauf ab, denn ${\dot{Q}}_{ab} = kA\left( T - T_{u} \right)$ wächst mit der Temperatur. Der schwarze Kaffee in Tasse 2 ist die ganze Wartezeit heißer als Tasse 1 (Wärmestrom zu Beginn 11,96 W gegenüber 7,08 W; die Kurven schneiden sich erst nach etwa 112 min, Abbildung 4) und gibt deshalb mehr Wärme ab. Wärme ist eine Prozessgröße: Wie viel abgegeben wird, entscheidet der Ablauf. Merksatz: Wer heißer ist, gibt mehr Wärme ab; kalte Milch deshalb sofort hinein.

<img src="bilder_Loesung/media/bild6.png" />

*Abbildung 4: Temperaturverlauf beider Tassen*

**Erwärmte Milch:** Am nächsten Tag wird die Milch für jede Tasse kurz vor dem Zugießen auf $\vartheta_{M,h}$ erwärmt (gleiche Masse und Stoffdaten). Sonst bleibt alles wie in a bis f.

**g1)** Welche Tasse ist jetzt nach 45 Minuten wärmer? Sagen Sie es ohne Rechnung voraus und begründen Sie kurz.

**g2)** Berechnen Sie $\vartheta_{1}$ und $\vartheta_{2}$ nach 45 Minuten.

$56,78{^\circ}C$ und $57,55{^\circ}C$ (Zuordnung selbst bestimmen)

**g3)** Bei welcher Milchtemperatur $\vartheta_{M,g}$ sind beide Tassen nach 45 Minuten gleich warm?

**<u>Hinweis:</u>** Der Unterschied $\vartheta_{1} - \vartheta_{2}$ hängt linear von der Milchtemperatur ab. Sie kennen ihn aus e3) und g2).

$$\vartheta_{M,g} = 63,2{^\circ}C$$

**g4)** Erklären Sie Ihre Ergebnisse aus e3) und g2) mit den Wirkungen der Milch und formulieren Sie daraus eine Regel für Ihren Mitbewohner.

<u>Lösung:</u>

**g1)** Eine gute Vorhersage nennt beide Wirkungen: Die erwärmte Milch bringt ihre Wärme in Tasse 2 erst am Ende mit, in Tasse 1 geht ein Teil davon während der Wartezeit an die Umgebung (spricht für Tasse 2). Die größere Wärmekapazität von Tasse 1 spricht weiter für Tasse 1. Welche Wirkung überwiegt, entscheidet erst die Rechnung in g2); bei Milch mit 30 °C wäre Tasse 1 noch 3,8 K wärmer. Häufig wird wie in e) Tasse 1 vorhergesagt.

**g2)** Rechnung wie in a2) und e), nur mit $T_{M,h} = 343,15K$ statt $T_{M}$:

<table>
<colgroup>
<col />
<col />
</colgroup>
<thead>
<tr class="header">
<th><span class="math display">$$T_{1,0} = \frac{m_{K}c_{p,K}T_{K,0} + m_{M}c_{p,M}T_{M,h}}{m_{K}c_{p,K} + m_{M}c_{p,M}} = 349,88K$$</span></th>
<th>(17)</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><span class="math display"><em>T</em><sub>1</sub> = <em>T</em><sub><em>u</em></sub> + (<em>T</em><sub>1, 0</sub>−<em>T</em><sub><em>u</em></sub>) ⋅ 0, 64823 = 329, 93<em>K</em> = 56, 78<sup>∘</sup><em>C</em></span></p>
<p><span class="math display">$$T_{2} = \frac{m_{K}c_{p,K}T_{K}(45min) + m_{M}c_{p,M}T_{M,h}}{m_{K}c_{p,K} + m_{M}c_{p,M}} = 330,70K = 57,55{^\circ}C$$</span></p></td>
<td></td>
</tr>
</tbody>
</table>

Jetzt ist Tasse 2 um 0,78 K wärmer.

**g3)** Weil $\vartheta_{1}$ und $\vartheta_{2}$ linear von der Milchtemperatur abhängen, gilt das auch für ihren Unterschied: $6,69K$ bei 5 °C und $- 0,78K$ bei 70 °C. Null wird er bei

| $$\vartheta_{M,g} = 5{^\circ}C + 65K \cdot \frac{6,69K}{6,69K + 0,78K} = 63,2{^\circ}C$$ |     |
|------------------------------------------------------------------------------------------|-----|

Geschlossen aus $T_{1} = T_{2}$, mit $e_{1} = \exp\left( - kAt/\left( m_{K}c_{p,K} + m_{M}c_{p,M} \right) \right) = 0,64823$ und $e_{K} = \exp\left( - kAt/\left( m_{K}c_{p,K} \right) \right) = 0,52521$:

| $$\vartheta_{M,g} = \vartheta_{u} + \frac{m_{K}c_{p,K}\left( \vartheta_{K,0} - \vartheta_{u} \right)\left( e_{1} - e_{K} \right)}{m_{M}c_{p,M}\left( 1 - e_{1} \right)}$$ | \(18\) |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------|

**g4)** Die Milch wirkt zweimal. Erstens macht sie Tasse 1 während der Wartezeit träger (größere Wärmekapazität bei gleichem $kA$); das spricht immer für „sofort“ (Anteil 4,97 K). Zweitens zählt die Temperatur der Milch gegenüber dem Raum: Kalte Milch senkt die Temperatur von Tasse 1 gleich zu Beginn; Tasse 1 gibt dadurch die ganze Wartezeit weniger Wärme ab, und nach 45 Minuten ist von dieser Absenkung nur noch der Anteil $e_{1} = 0,64823$ übrig. In Tasse 2 wirkt die kalte Milch am Ende voll. Das spricht ebenfalls für „sofort“ (1,72 K; zusammen mit dem ersten Anteil 6,69 K wie in e, Abweichung in der letzten Stelle durch Rundung). Erwärmte Milch hebt die Temperatur von Tasse 1 zu Beginn an, Tasse 1 gibt dadurch mehr Wärme ab, und von der Anhebung bleibt nur der Anteil $e_{1}$; in Tasse 2 bringt die Milch ihre Wärme am Ende voll mit. Das spricht für „später“ ($- 5,75K$). Regel für den Mitbewohner: Kalte Milch sofort hinein, heiße Milch erst kurz vor dem Trinken. Die Grenze zwischen „sofort“ und „später“ liegt nicht bei Raumtemperatur, sondern hier bei etwa 63 °C, weil der erste Effekt immer für „sofort“ spricht; auch Milch mit Raumtemperatur kommt deshalb besser sofort hinein (Tasse 1 nach 45 Minuten 5,0 K wärmer).

**Tassenwärmer:** Ohne Wärmer kühlt Tasse 1 unter die Trinktemperatur $\vartheta_{Tr}$ ab. Ein Tassenwärmer führt einer Tasse wie Tasse 1 (gleicher Inhalt, gleiches $kA$) von Anfang an den konstanten Wärmestrom ${\dot{Q}}_{W}$ zu.

**h1)** Wie lange dauert es ohne Wärmer, bis der Kaffee in Tasse 1 auf $\vartheta_{Tr}$ abgekühlt ist?

$$t = 1047s = 17,4min$$

**h2)** Erweitern Sie die Bilanz aus b3) um den Wärmestrom des Tassenwärmers, bringen Sie sie in die Form (3) und lösen Sie sie für die Anfangsbedingung $T(t = 0s) = T_{1,0}$. Welche Temperatur stellt sich nach langer Zeit ein? Welche Annahme kommt hier hinzu?

$$T(t) = T_{u} + \frac{{\dot{Q}}_{W}}{kA} + \left( T_{1,0} - T_{u} - \frac{{\dot{Q}}_{W}}{kA} \right) \cdot \exp\left( - \frac{kA}{mc_{p}}t \right)$$

$$T(t \rightarrow \infty) = T_{u} + \frac{{\dot{Q}}_{W}}{kA}$$

**h3)** Welchen Wärmestrom ${\dot{Q}}_{W}$ muss der Tassenwärmer liefern, damit sich die Trinktemperatur $\vartheta_{Tr}$ einstellt? Wie warm ist der Kaffee dann nach 45 Minuten?

$${\dot{Q}}_{W} = 5,98W,\quad\quad\vartheta(45min) = 53,56{^\circ}C$$

<u>Lösung:</u>

**h1)** Lösung (9) für Tasse 1 ohne Wärmer ($mc_{p} = m_{K}c_{p,K} + m_{M}c_{p,M}$, $T_{0} = T_{1,0}$) mit $T(t) = T_{Tr}$ nach $t$ umstellen:

| $$t = - \frac{m_{K}c_{p,K} + m_{M}c_{p,M}}{kA}\ln\frac{T_{Tr} - T_{u}}{T_{1,0} - T_{u}}$$    | \(19\) |
|----------------------------------------------------------------------------------------------|--------|
| $$t = - \frac{1241,8\frac{J}{K}}{0,1994\frac{W}{K}}\ln\frac{30K}{35,49K} = 1047s = 17,4min$$ |        |

Zum Vergleich: Der schwarze Kaffee in Tasse 2 bräuchte bis zur Trinktemperatur 48,4 min. Wer früh trinken will, profitiert also ebenfalls von der kalten Milch am Anfang.

**h2)** Der Tassenwärmer führt den Wärmestrom ${\dot{Q}}_{W}$ über die Grenze zu, also ${\dot{Q}}_{zu} = {\dot{Q}}_{W}$ (ein Tauchsieder im Inhalt wäre ${\dot{Q}}_{KV}$, mit derselben Gleichung). Neue Annahme: Der Wärmer gibt seinen Wärmestrom vollständig an den Inhalt ab, und $kA$ bleibt wie ohne Wärmer.

| $$mc_{p}\frac{dT}{dt} = {\dot{Q}}_{W} - kA\left( T - T_{u} \right)$$            | \(20\) |
|---------------------------------------------------------------------------------|--------|
| $$\frac{dT}{dt} + \frac{kA}{mc_{p}}T = \frac{kAT_{u} + {\dot{Q}}_{W}}{mc_{p}}$$ | \(21\) |

Allgemeine Lösung nach Nr. 5.1, $T(t) = b/a + Ce^{- at}$; aus der Anfangsbedingung $T(0s) = T_{1,0}$ folgt $C = T_{1,0} - b/a$:

| $$T(t) = T_{u} + \frac{{\dot{Q}}_{W}}{kA} + \left( T_{1,0} - T_{u} - \frac{{\dot{Q}}_{W}}{kA} \right) \cdot \exp\left( - \frac{kA}{mc_{p}}t \right)$$ | \(22\) |
|-------------------------------------------------------------------------------------------------------------------------------------------------------|--------|

Stationärer Endwert ($t \rightarrow \infty$, oder aus der Bilanz mit $dT/dt = 0$):

| $$T(t \rightarrow \infty) = \frac{b}{a} = T_{u} + \frac{{\dot{Q}}_{W}}{kA}$$ | \(23\) |
|------------------------------------------------------------------------------|--------|

Im stationären Zustand gibt die Tasse genau den zugeführten Wärmestrom an die Umgebung ab. Der Endwert liegt deshalb um ${\dot{Q}}_{W}/kA$ über der Umgebungstemperatur und hängt nicht von $mc_{p}$ ab; $mc_{p}$ bestimmt nur, wie schnell er erreicht wird.

**h3)** Endwert gleich der Trinktemperatur setzen:

| $${\dot{Q}}_{W} = kA\left( T_{Tr} - T_{u} \right) = 0,1994\frac{W}{K} \cdot 30K = 5,98W$$ |     |
|-------------------------------------------------------------------------------------------|-----|

Mit diesem Wärmestrom ist $b/a = T_{Tr}$, und die Lösung aus h2) ergibt nach 45 Minuten ($e_{1} = 0,64823$ wie in e1):

<table>
<colgroup>
<col />
<col />
</colgroup>
<thead>
<tr class="header">
<th><p><span class="math display"><em>T</em>(45<em>m</em><em>i</em><em>n</em>) = <em>T</em><sub><em>T</em><em>r</em></sub> + (<em>T</em><sub>1, 0</sub>−<em>T</em><sub><em>T</em><em>r</em></sub>) ⋅ <em>e</em><sub>1</sub></span></p>
<p><span class="math display"><em>T</em>(45<em>m</em><em>i</em><em>n</em>) = 323, 15<em>K</em> + 5, 49<em>K</em> ⋅ 0, 64823 = 326, 71<em>K</em> = 53, 56<sup>∘</sup><em>C</em></span></p></th>
<th></th>
</tr>
</thead>
<tbody>
</tbody>
</table>

Der Kaffee nähert sich der Trinktemperatur von oben und hat sie nach 45 Minuten noch nicht ganz erreicht.

**Badewanne:** Sie baden 30 Minuten, am Ende soll das Wasser noch 37 °C haben. Weg A: Sie lassen die Wanne mit 40 °C voll laufen, sie kühlt auf 37 °C ab. Weg B: Sie starten mit weniger Wasser bei 37 °C und lassen heißes Wasser so nachlaufen, dass es immer 37 °C hat. Am Ende ist in beiden Wannen gleich viel Wasser.

**i1)** Skizzieren Sie qualitativ den Temperaturverlauf $\vartheta(t)$ beider Wege in einem Diagramm, zusammen mit der Raumtemperatur $\vartheta_{u}$.

**i2)** Welcher Weg braucht weniger Energie? Begründen Sie mit einer Energiebilanz um das Wasser in der Wanne. Welche Idee aus diesem Blatt steckt darin?

<u>Lösung:</u>

**i1)** Weg A fällt von 40 °C leicht gekrümmt auf 37 °C, wie in c2) mit $\vartheta_{u}$ als Endwert. Weg B ist eine waagerechte Linie bei 37 °C, wie der Tassenwärmer im stationären Zustand (h3). Beide liegen die ganze Zeit deutlich über $\vartheta_{u}$, Weg A immer über Weg B.

<img src="bilder_Loesung/media/bild7.png" />

*Abbildung 5: Temperaturverlauf beider Wege (qualitativ)*

**i2)** Weg B braucht weniger Energie. Bilanzraum ist das Wasser in der Wanne. Bei Weg B strömt heißes Wasser zu, in der Bilanz (1) steht deshalb der Enthalpiestrom ${\dot{H}}_{zu}$; er übernimmt die Rolle des Tassenwärmers. Über das ganze Bad integriert gilt für beide Wege: zugeführte Energie = Änderung der inneren Energie + abgegebene Wärme. Am Ende ist in beiden Wannen gleich viel Wasser mit 37 °C, die innere Energie ist also gleich. Den Unterschied macht die abgegebene Wärme $Q_{ab} = \int kA\left( T - T_{u} \right)dt$: Weg A ist immer wärmer und gibt deshalb mehr Wärme ab.

Das ist die Idee aus f (wer heißer ist, gibt mehr Wärme ab) und aus h (eine Zufuhr hält die Temperatur konstant).

Grenzen: Bei Weg B ist die Wanne anfangs weniger voll, $kA$ ist dann kleiner, und B spart noch mehr. Eine offene Wanne verliert außerdem viel Energie durch Verdunstung (Teil j), bei Weg A mehr, weil sie mit der Temperatur stark zunimmt.

**Ohne Deckel:** Eine offene Tasse verliert zusätzlich Energie durch Verdunstung. Sie wollen die Energie $Q_{V}$ bestimmen, die eine offene Tasse Kaffee in 60 Minuten durch Verdunstung verliert.

**j1)** Entwerfen Sie dazu ein Experiment. Skizzieren Sie den Aufbau und nennen Sie die Messgrößen und Messgeräte. Welche Annahme aus a1) geben Sie dabei auf?

**j2)** Geben Sie an, wie Sie $Q_{V}$ aus Ihren Messwerten berechnen. Welcher Term der allgemeinen Energiebilanz (1) beschreibt diesen Energiestrom?

**j3)** Nennen Sie zwei Fehlerquellen und wie Sie diese klein halten.

**j4)** Was halten Sie bei Ihrem Experiment konstant, und wie groß erwarten Sie den Effekt? Reicht die Auflösung Ihrer Messgeräte dafür?

<u>Lösung:</u>

**j1)** Mehrere Experimente sind richtig. Drei Wege mit Begründung; empfohlen ist Weg 1. Aufgegeben wird Annahme 2 (kein Dampf entweicht).

Weg 1, Wägung (Abbildung 6): offene, vorgewärmte Tasse mit 200 g heißem Wasser (etwa 80 °C) auf einer Waage mit 0,1 g Auflösung und mindestens 1 kg Höchstlast, dazwischen eine Dämmplatte (zum Beispiel Kork); Waage mit Tasse und Platte tarieren. Thermometer in einem Halter neben der Waage, Fühler mittig in halber Tiefe, ohne die Tasse zu berühren; Raumthermometer daneben; Fenster und Türen zu. Messgrößen und Geräte: Masse $m(t)$ (Waage), Temperatur $\vartheta(t)$ und Raumtemperatur $\vartheta_{u}$ (Thermometer), Zeit (Uhr), wenn vorhanden Luftfeuchte (Hygrometer); 60 Minuten lang alle 10 Minuten ablesen.

<img src="bilder_Loesung/media/bild8.png" />

*Abbildung 6: Aufbau zur Wägung der verdunsteten Masse*

Weg 2, Vergleich mit abgedeckter Tasse: zwei gleiche, gleich vorgewärmte und gleich gefüllte Tassen nebeneinander, eine offen, eine mit Frischhaltefolie direkt auf der Wasseroberfläche (ohne Luftblasen, am Rand angedrückt, kleines abgeklebtes Loch für den Fühler); ersatzweise ein leichter Pappdeckel, keine kalte Untertasse und keine Alufolie. Messgrößen: Temperatur beider Tassen alle 10 Minuten, Raumtemperatur, Masse von Wasser und Tasse (Küchenwaage) für die Wärmekapazität.

Weg 3, Heizleistung bei gleicher Temperatur (Labor): In der offenen Tasse und in der Folientasse hält je ein Heizwiderstand an einem Netzgerät mit Kleinspannung (10 bis 50 W) die Temperatur fest, nacheinander bei mehreren Temperaturen zwischen 40 und 80 °C; sanft rühren. Messgrößen: Spannung und Strom, Temperatur.

**j2)** Weg 1: Die Masse nimmt nur durch Verdunstung ab. Jedes Kilogramm Dampf entzieht dem Inhalt die Verdampfungsenthalpie ($\Delta h_{v} = 2382\frac{kJ}{kg}$ bei 50 °C, Dampftafel):

| $$Q_{V} = \Delta m \cdot \Delta h_{v},\quad\quad\Delta m = m(0) - m(60min)$$ | \(24\) |
|------------------------------------------------------------------------------|--------|

$\Delta h_{v}$ sinkt um etwa 0,1 % je Kelvin; mit dem Wert bei 50 °C ist der Fehler kleiner als 1 %. Erwartung für 8 cm Innendurchmesser und ruhige Luft (Abschätzung mit freier Konvektion, Analogie von Wärme- und Stoffübergang und Dampftafel): etwa 10 g in 60 Minuten (7 bis 12 g), also $Q_{V} \approx 24kJ$ (17 bis 29 kJ), etwa die Hälfte der gesamten Wärmeabgabe der offenen Tasse. Fast die Hälfte davon verdunstet in den ersten 10 Minuten: Der Sättigungsdampfdruck steigt stark mit der Temperatur; die Verdunstung kühlt bei 80 °C mit etwa 28 W, bei 50 °C nur noch mit etwa 6 W.

In der allgemeinen Energiebilanz (1) ist das der Enthalpiestrom ${\dot{H}}_{ab} = {\dot{m}}_{V}h''$ des Dampfes, der mit Deckel (Teil b3) entfiel. Mit der Massenbilanz $dm/dt = - {\dot{m}}_{V}$, $dU/dt = mc_{p}dT/dt + u\, dm/dt$, $u \approx h\prime$ und $h'' - h\prime = \Delta h_{v}$ bleibt für den Inhalt

| $$mc_{p}\frac{dT}{dt} = - {\dot{m}}_{V}\Delta h_{v} - kA\left( T - T_{u} \right)$$ |     |
|------------------------------------------------------------------------------------|-----|

($kA$ für Konvektion und Strahlung der offenen Tasse). Die kühlende Wirkung des Dampfes ist ${\dot{m}}_{V}\Delta h_{v}$; über die Stunde integriert ergibt sie $Q_{V}$.

Weg 2: Der einfache Ansatz $Q_{V} = mc_{p}\left( \vartheta_{Folie}(60min) - \vartheta_{offen}(60min) \right)$ ist deutlich zu klein (Modellrechnungen: um 35 bis 45 %; mit konstantem $kA$ und 64 °C nach 10 min 13,5 statt 22,8 kJ), weil die offene Tasse kälter wird und deshalb durch Konvektion und Strahlung weniger abgibt. Richtig ausgewertet: $kA$ der Folientasse aus allen Messwerten bestimmen (Steigung der Geraden $\ln\left\lbrack \left( \vartheta - \vartheta_{u} \right)/\left( \vartheta_{0} - \vartheta_{u} \right) \right\rbrack$ über $t$, nicht nur aus 0 und 10 Minuten); Annahme: Die Folie ändere Konvektion und Strahlung nicht. Dann gilt für die offene Tasse

| $$Q_{V} = mc_{p}\left( \vartheta_{0} - \vartheta_{offen}(60min) \right) - kA\int_{0}^{60min}\left( \vartheta_{offen} - \vartheta_{u} \right)dt$$ |     |
|--------------------------------------------------------------------------------------------------------------------------------------------------|-----|

mit dem Integral nach der Trapezregel aus den 10-Minuten-Werten. Für $mc_{p}$ die Wärmekapazität von Inhalt und Tasse einsetzen und $kA$ mit derselben Wärmekapazität bestimmen; sonst wird $Q_{V}$ bei 300 g Keramik rund 23 % zu klein. Weil $kA$ mit sinkender Temperatur abnimmt, bleibt $Q_{V}$ so noch etwa 5 bis 10 % zu klein; genauer wird es mit einem Verlustgesetz $c\left( T - T_{u} \right)^{n}$, das an die Kurve der Folientasse angepasst ist.

Weg 3: Stationär liefert die Heizung genau die Verluste, $P_{offen} = {\dot{Q}}_{KS} + {\dot{Q}}_{V}$ und $P_{Folie} = {\dot{Q}}_{KS}$ (${\dot{Q}}_{KS}$: Konvektion und Strahlung), also ${\dot{Q}}_{V}(\vartheta) = P_{offen} - P_{Folie}$ bei gleicher Temperatur. Das ist die Verdunstung bei einer Temperatur; $Q_{V}$ der frei abkühlenden Tasse folgt erst aus Messungen bei mehreren Temperaturen und dem Integral über den Temperaturverlauf der offenen Tasse, $Q_{V} = \int_{0}^{60min}{\dot{Q}}_{V}\left( \vartheta_{offen}(t) \right)dt$.

| Weg         | Annahmen                                                            | erreichbare Genauigkeit                                             | Aufwand     |
|-------------|---------------------------------------------------------------------|---------------------------------------------------------------------|-------------|
| 1 Wägung    | Masse nimmt nur durch Verdunstung ab; $\Delta h_{v}$ aus der Tafel  | etwa 2 % (Waage 0,1 g), etwa 10 % (Küchenwaage 1 g)                 | gering      |
| 2 Vergleich | Folie ändert Konvektion und Strahlung nicht; Wärmekapazität bekannt | etwa 10 % mit Integral; Endtemperaturvergleich 35 bis 45 % zu klein | mittel      |
| 3 Heizung   | gleiche Verluste außer Verdunstung                                  | etwa 5 % je Temperatur; für $Q_{V}$ zusätzlich Integral             | hoch, Labor |

Empfehlung: Weg 1. Er misst die gesuchte Größe am direktesten, braucht nur einen Stoffwert und hängt weder von $kA$ noch von der Wärmekapazität oder vom Temperaturverlauf ab. Steht keine geeignete Waage zur Verfügung, ist Weg 2 die beste Wahl; er zeigt zusätzlich, wie sich die Wärmeabgabe auf Verdunstung sowie Konvektion und Strahlung aufteilt. Weg 3 eignet sich, um die Temperaturabhängigkeit der Verdunstung zu untersuchen.

**j3)** Zwei der folgenden. Weg 1: Auflösung der Waage (bei 1 g Auflösung etwa ±10 %, deshalb 0,1 g); warme Luft und Erwärmung der Waage lassen die Anzeige wandern (Dämmplatte, Nullpunkt am Ende prüfen, Kontrolltasse mit Folie); Tropfen am Thermometer beim Herausnehmen (Thermometer im Halter lassen); Fühler berührt die Tasse und stützt Gewicht ab (Halter neben der Waage); Luftzug erhöht die Verdunstung deutlich, schon 0,3 m/s um etwa ein Viertel (Fenster und Türen zu); $\Delta h_{v}$ bei unpassender Temperatur (Wert bei 50 °C, Fehler unter 1 %). Weg 2: Endtemperaturvergleich statt Integral (35 bis 45 % zu klein); $kA$ nur aus 0 und 10 Minuten (10 bis 17 % zu klein); Wärmekapazität der Tasse vergessen (rund 23 % zu klein); kalte Untertasse als Deckel (30 bis 40 % zu klein) oder Alufolie (bis 15 % zu groß), deshalb Folie oder leichter Pappdeckel; undichte Folie (Folientasse mitwiegen); ungleiche Vorwärmung oder Füllung.

**j4)** Konstant halten: Füllmenge und Starttemperatur, gleiche vorgewärmte Tassen, Raumtemperatur, kein Luftzug (schon 0,3 m/s erhöhen die Verdunstung um etwa ein Viertel); beim Vergleich beide Tassen gleich behandeln. Effekt gegen Auflösung: Bei der Wägung verdunsten etwa 10 g (7 bis 12 g); eine Waage mit 0,1 g löst das auf etwa 2 bis 3 % auf, eine Küchenwaage mit 1 g auf etwa 10 %. Beim Vergleich liegen die Tassen nach 60 Minuten etwa 12 bis 16 K auseinander, gut messbar mit ±0,5 K; weil $Q_{V}$ dort die Differenz zweier ähnlich großer Energien ist, erreicht der Weg trotzdem nur etwa ±10 %.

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

<u>Lösung:</u>

Erwartung nach dem Blattmodell (Start 80 °C, $kA$ aus 72 °C nach 10 min):

| $t$ in min    | 0    | 10   | 20   | 30   | 40   | 45   |
|---------------|------|------|------|------|------|------|
| Tasse 1 in °C | 55,5 | 52,2 | 49,3 | 46,6 | 44,1 | 43,0 |
| Tasse 2 in °C | 80,0 | 72,0 | 65,1 | 59,1 | 53,9 | 51,5 |

Tasse 2 nach der Milch 36,31 °C, Unterschied 6,69 K. Mit vorgewärmten Tassen (300 g Keramik) startet Tasse 1 nach der Milch bei etwa 59,7 °C, und der Unterschied nach dem Zugießen sinkt auf etwa 5,9 K; mit zwei vorher verglichenen Thermometern (Ablesung etwa ±0,5 K) ist er gut messbar.

1\) Vorwärmen: Die Tasse ist schon warm und nimmt zu Beginn kaum Wärme auf (Annahme 5). Deckel: Es entweicht kaum Dampf (Annahme 2). Filz: Über den Boden geht wenig Wärme ab, bei beiden Tassen gleich viel. Ein kalter Tisch würde anfangs viel Wärme ableiten, $kA$ wäre dann nicht konstant (Annahme 3). Fühler in der Mitte: Er misst eine Temperatur $T(t)$ für den ganzen Inhalt. Das gilt nur, wenn der Inhalt überall gleich warm ist (Annahme 1). Deshalb nach der Milch schwenken, sonst sammelt sich die kalte Milch unten. Dazu gehören gleiche Tassen, gleiche Füllung und ein gemeinsamer Platz (Annahmen 3 und 4).

2\) Wie Abbildung 4: Tasse 2 startet bei 80,0 °C und fällt gekrümmt auf 51,5 °C. Beim Zugießen springt sie auf 36,31 °C. Tasse 1 startet bei 55,5 °C und fällt flacher auf 43,0 °C. Bis zum Zugießen liegt Tasse 2 über Tasse 1, erst der Sprung bringt sie darunter.

Bestätigt ist die Antwort erst, wenn der gemessene Unterschied deutlich größer ist als die Messunsicherheit. Jede Ablesung ist auf etwa ±0,5 K genau, der Unterschied zweier Werte also auf etwa ±1 K. Zeigen beide Thermometer vorher im selben Wasser denselben Wert, fällt ein fester Anzeigefehler heraus.

3\) Am stärksten weichen die Mischtemperaturen ab, weil die vorgewärmte Tasse beim Zugießen mitmischt: Tasse 1 liegt bei 0 min etwa 4,2 K, Tasse 2 nach der Milch etwa 2,6 K über der Rechnung. Der gemessene Unterschied ist deshalb kleiner (etwa 5,9 statt 6,69 K), aber größer als die Messunsicherheit. Tasse 1 bleibt wärmer. Später liegen die Messpunkte meist leicht über der Rechnung, weil $kA$ mit sinkender Temperatur etwas kleiner wird. Startet das Experiment nicht bei 80 °C, stellen Sie die eigene Starttemperatur in der Simulation ein.

4\) Die wichtigsten Abweichungen:

| **Annahme**                 | **In der Realität**                                                                                                                    | **Unterschied** $\vartheta_{1} - \vartheta_{2}$ **im Modell** |
|-----------------------------|----------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------|
| 5 Tasse ohne Wärmekapazität | Die Tasse speichert Wärme und mischt beim Zugießen mit.                                                                                | größer (6,69 statt etwa 5,9 K)                                |
| 3 gleiches $kA$             | Tasse 1 ist voller, ihr $kA$ bis zu etwa 25 % größer.                                                                                  | größer (mit Tasse 5,9 statt etwa 3,2 K)                       |
| 3 konstantes $kA$           | Die Wärmeabgabe wächst etwas stärker als linear mit $\vartheta - \vartheta_{u}$; der heißere schwarze Kaffee gibt überproportional ab. | eher kleiner (6,69 statt 7,4 K)                               |
| 2 kein Dampf                | Durch das Loch entweicht etwas Dampf, beim heißeren schwarzen Kaffee mehr.                                                             | eher kleiner                                                  |
| 3 Wärme über den Boden      | Auf Filz wenig und bei beiden gleich; sie steckt im gemessenen $kA$.                                                                   | kaum                                                          |
| 1 ideal durchmischt         | Ohne Umrühren ist es oben etwas wärmer als unten; der Fühler in der Mitte misst etwa den Mittelwert.                                   | kaum                                                          |
| 4 Umgebung konstant         | Ändert sich der Raum, trifft das beide Tassen gleich.                                                                                  | kaum                                                          |

Die Wirkungen heben sich teilweise auf, am stärksten wirkt die Tasse. Tasse 1 bleibt wärmer, die Antwort auf die Vorab-Frage gilt weiter.

5\) Thermobecher: $kA$ ist sehr klein, beide Tassen kühlen kaum ab. Der Unterschied geht gegen null, der Zeitpunkt der Milch ist fast egal. Ohne Deckel: Die Verdunstung kühlt vor allem den heißen schwarzen Kaffee in Tasse 2, der Unterschied wird größer. Das Modell gilt dann aber nicht mehr (Annahme 2, Teil j). Deutlicher messen: mehr oder kältere Milch, ein Digitalthermometer mit 0,1 K für beide Tassen, mehrere Durchgänge oder Gruppen vergleichen, Zugluft vermeiden.
