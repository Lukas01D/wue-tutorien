# E4 Andere Wege und bessere Erklärungen

Stand 14.12.2026 · Codex, GPT-6 in der Rolle Astra · Einzellauf ohne Dauerlauf  
Grundlage sind Aufgabe, 04 und 05, Lösung b bis j, Hinweise TL, Formelsammlung 5.1, Simulationsbeschreibung und E1 bis E3.  
**Kurzfassung.** Am besten trägt ein Vergleich der abgegebenen Wärme über die ganze Wartezeit. Für die Herleitung hilft die Frage, wo sich die zweite Milch in der Bilanz befindet. Ein Gegenversuch mit gleicher Verlustleistung zeigt, welche Annahme den Unterschied erzeugt.

## Ausgangspunkt und Geltung

[Beobachtung] S. 4 trennt e2 und e3, f1 fragt nach den Tasseninhalten, f2 nach Kaffee und Milch. Die Lösung zu f3 beschreibt den schwarzen Kaffee während der 45 Minuten als durchgehend heißer. Nach 05 bleibt die zweite Milch bis zum Mischen bei ihrer vorgegebenen Temperatur. Die beiden Modellwege haben dasselbe konstante $kA$, dieselben Stoffmengen und weder Verdunstung noch Tassenwärmekapazität.

[Folgerung] (hoch) Zwei Fragen sind getrennt zu beantworten. **Wer gibt in der Wartezeit mehr ab?** Das entscheidet der Verlauf. **Warum ist diese Tasse nach dem Mischen kälter?** Das entscheiden gleiche Ausgangsenergie und gleiche Wärmekapazität der fertigen Getränke. Eine Aussage nur über die Geschwindigkeit der Abkühlung reicht für keine der beiden Fragen.

[Vorschlag] W01 bis W19 sind Alternativen, keine Zusatzaufträge. Die empfohlene Verwendung außerhalb des Blatts lässt dessen Länge jeweils gleich. Wo ein Ersatz auf dem Blatt sinnvoll ist, steht der Wortlaut dabei. Die Risiken und die Eignung sind [Folgerung] (mittel), die physikalischen Aussagen gelten unter den genannten Modellannahmen.

## Drei Wege ohne Exponentialfunktion

### W01 · Beim Raum anfangen

Der Raum bekommt aus Tasse 2 während der 45 Minuten mehr Wärme. Der schwarze Kaffee ist bis zum Eingießen heißer und gibt bei gleichem Wärmedurchgang in jedem Zeitabschnitt mehr ab. Bei gleichen Ausgangsportionen fehlt diese Energie am Ende im zweiten Milchkaffee.

**Für P3 und P4, Hinweise TL nach f3.** Risiko ist das Wort „heißer“ ohne Zeitgrenze. Hier stützt sich die Erklärung auf den Verlauf aus e und der Kurvenskizze. Bei längeren Wartezeiten muss man erneut auf die Kurven sehen.

### W02 · Beide Portionen auf ein gedachtes Tablett stellen

Auf jedem Tablett stehen anfangs derselbe Kaffee und dieselbe Milch, auf dem zweiten bleibt die Milch getrennt bei Kühlschranktemperatur. Mischen verteilt Energie innerhalb eines Tabletts. Nach f1 ist vom zweiten mehr Energie in die Umgebung gelangt. Nach dem Mischen haben beide gleich viel von jedem Stoff, also muss der zweite Milchkaffee kälter sein.

**Für P2 und P4, Lösung vor f2.** Risiko ist die Vorstellung einer offen wartenden Milch auf dem Tisch. Das Tablett bezeichnet nur die mitgezählten Portionen, der zweite Milchanteil bleibt im Kühlschrank. Dieser Weg erklärt den Schluss aus f1, er setzt den Wärmevergleich voraus.

### W03 · Kann der frühe Vorteil wieder verschwinden?

Vergleichen Sie gedanklich zu jedem Zeitpunkt beide *fertig gemischten* Getränke, indem Sie nur für diesen Vergleich die zweite Milch sofort einrühren. Zu Beginn wären sie gleich warm. Bei jedem möglichen Gleichstand oberhalb der Milchtemperatur müsste der noch schwarze Kaffee wärmer sein als das erste Gemisch, weil die kalte Milch ihn beim Einrühren abkühlt. Genau dann verliert die zweite Portion pro Zeit mehr Energie, der Abstand wächst zugunsten der ersten und kann so keinen ersten Wechsel zugunsten der zweiten vollziehen.

**Für P1 und starke P2, Vertiefung der Lösung.** Risiko ist das Verwechseln des gedachten Mischens mit einer wirklichen Unterbrechung. Der Vergleich funktioniert bei gleichem positivem $kA$, gleicher Gesamtwärmekapazität, unverändert kalter Milch und stetigem Abkühlen. Er benötigt keine Behauptung über den Verlauf des schwarzen Kaffees während beliebig langer Zeiten.

### W04 · Die Bilanz als Gegenrechnung lesen

Die Endwerte in e sind bekannt. Kühlen wir beide fertigen Getränke gedanklich auf dieselbe tiefere Temperatur ab, gibt das wärmere noch mehr ab. Zusammen mit den Verlusten während der Wartezeit müssen die Gesamtbeträge gleich sein, weil Anfang und Ende nun gleich sind.

**Für P2, Hinweise TL als Rückfrage nach f2.** Risiko eines Zirkelschlusses. Dieser Weg prüft das Vorzeichen ausgehend von e. Er ist keine unabhängige Vorhersage des Siegers.

## Zwei Skizzen für zwei verschiedene Fragen

### W05 · Den letzten Sprung und die Zeit davor trennen

Zeichnen Sie bei der Kurve von Tasse 2 zwei Punkte übereinander bei 45 Minuten. Führen Sie den Blick erst senkrecht zum zweiten Punkt, dann waagerecht zum Vergleich mit Tasse 1. Für f schraffieren Sie ausschließlich die Fläche zwischen den Kurven während des Wartens. Der senkrechte Sprung hat keine Breite und trägt keine zusätzliche Wärmeabgabe an den Raum bei.

~~~text
Modell aus e, nur die Enden der Kurven, schematisch

                                    45 min
Tasse 2, schwarzer Kaffee  ───────────○  51,51 °C  vor der Milch
                                      │
Tasse 1, Milchkaffee      ────────────●  43,01 °C  Vergleichswert
                                      │
Tasse 2, Milchkaffee                  ▼  36,31 °C  nach der Milch
~~~

**Für P2 bis P5, Lösung oder Tafel neben der vollständigen Kurve.** Die kurzen Striche markieren hier die Höhe des Endwerts, keine konstante Temperatur im Zeitverlauf. Ein Kreuzungspunkt am Sprung ist kein Zeitpunkt, an dem die beiden ungemischten Verläufe einander einholen.

[Folgerung] (hoch) Der Flächenbezug folgt durch Integration von (2), für gleiche konstante Werte von $kA$ und dieselbe Raumtemperatur.

$$Q_2-Q_1=kA\int_0^{t_\mathrm{Ende}}\bigl(T_K(t)-T_1(t)\bigr)\,dt.$$

Die Einzelverluste verwenden die Fläche zur Raumtemperatur. Die Differenz verwendet die vorzeichenbehaftete Fläche zwischen den Kurven. Die Fläche allein hat die Einheit K·s. Bei ungleichen $kA$ sind die Wärmeströme getrennt zu integrieren. Bei g können Anteile verschiedene Vorzeichen haben.

### W06 · Zwei gleich lange Energiebalken

Beginnen Sie je mit einem gleich langen Balken für die Energie beider Portionen bezogen auf denselben Referenzzustand. Markieren Sie rechts die Verluste aus f1, links bleibt die Endenergie. Der Unterschied der Verluststücke ist genau der Unterschied der Reststücke mit umgekehrter Zuordnung.

**Für P3, Tafel oder Lösung f2.** Risiko ist die Gleichsetzung der Balkenlänge mit Temperatur. Erst am Ende sind die Wärmekapazitäten gleich. W05 ist für e stärker, W06 bei einer hartnäckigen Frage nach dem Vorzeichen.

## Was die Grenzfälle entscheiden

| ID und Stelle | [Vorschlag] Gedankenexperiment und Schluss | Für wen und wohin | Risiko |
|---|---|---|---|
| W07, g4 | Beide Milchportionen haben Raumtemperatur. Dann bringt die Milch keinen eigenen Überschuss gegenüber dem Raum mit. Bei früher Zugabe verteilt sich der Energieüberschuss des Kaffees auf mehr Wärmekapazität und wird langsamer abgebaut. Tasse 1 gewinnt weiterhin. | P2, Austrittsfrage wie in den Hinweisen TL | Raumtemperatur ist kein Kipppunkt. Der Abstand zum Kaffee beim Mischen bleibt groß. |
| W08, g und Versuch 5 | Vergrößern wir beide kalten Portionen gedanklich unbegrenzt bei festem Kaffee, fester Zeit und festem $kA$, nähern sich beide Endtemperaturen der Milchtemperatur. Die endliche Energieänderung verteilt sich auf immer mehr Masse. „Mehr Milch“ vergrößert den Abstand also nicht unbegrenzt. | P1, P5, Lösung als Grenze der Empfehlung | Die reale Tasse läuft vorher über. Bei einer Mischung unter Raumtemperatur kehrt sich der Wärmestrom um. |
| W09, Versuch 5 | Lassen wir $kA$ bei fester Wartezeit gegen null gehen, geht der Austausch mit dem Raum gegen null. Beide Mischungen enden gleich warm. Genau im isolierten Grenzfall trägt die Folgerung des Mitbewohners. | P3, Hinweise TL oder Simulation mit kleinem $kA$ | Der Regler beginnt laut Kurzbeschreibung über null. Kleine Differenz und mathematische Gleichheit unterscheiden. |
| W10, f3 | Beide Tassen geben während der Wartezeit unabhängig von ihrer Temperatur Wärme mit derselben konstanten Leistung ab. Dann geben sie trotz verschiedener Temperaturverläufe gleich viel Energie ab. Die beiden fertigen Getränke sind gleich warm. | P2 bis P5, Hinweise TL | Gleiches $kA$ bedeutet gerade keine gleiche Leistung. Nur über eine sinnvolle begrenzte Zeit betrachten. |
| W11, g4 | Bei 70 °C ist die Milch kühler als der frisch eingeschenkte Kaffee, aber wärmer als der schwarze Kaffee nach dem Warten. Spät zugegebene warme Milch kann also am Ende wärmen. Der Vorteil der größeren Wärmekapazität bei früher Zugabe bleibt und wird hier knapp übertroffen. | P2, Lösung nach g2 | Die Grenze lässt sich weder am Anfangskaffee noch am schwarzen Endkaffee ablesen. Beide Effekte zählen. |

[Folgerung] (hoch) **W10 erklärt am meisten.** W09 entfernt jeden Austausch. W10 lässt Austausch zu und zeigt, dass für den Unterschied seine Abhängigkeit vom Verlauf entscheidend ist. Eine konstante Leistung für jede Tasse muss dabei auch für beide gleich groß sein.

## Wie weit tragen Alltagsvergleiche?

### W12 · Badewanne

Bei gleicher Endfüllung und gleichem Endzustand kostet der Weg mit größeren Verlusten mehr Energie zur Wassererwärmung. Erfasst man Erstfüllung und Nachlauf vom gleichen Kaltwasserzustand aus und vernachlässigt Verluste beim Füllen, bleibt als Unterschied die Wärmeabgabe während des Badens. Bei gleichem konstantem $kA$ ist die Fläche über Raumtemperatur für A größer.

**Für P2, Blatt i2 über F07, dort länger, ausgeglichen durch F08/F38.** Der Zufluss trägt Enthalpie. Eine Bilanz nur während des Badens braucht unterschiedliche Anfangsenergien. Bei B kann die Temperatur trotz wachsender gespeicherter Energie konstant sein.

### W13 · Nachtabsenkung

Vergleichen Sie zwei identische Räume vom gleichen Abendzustand bis zum gleichen wiederhergestellten Morgenzustand. Bleibt einer dazwischen kühler, ist bei gleicher Außentemperatur und gleichem Wärmeverlustkoeffizienten sein Wärmeverlust kleiner. Die zum Wiederaufheizen nötige Energie gehört in den Vergleich.

**Für P4, Hinweise TL als kurzer Transfer.** Raumluft allein beschreibt das Gebäude schlecht. Die Aussage betrifft im vereinfachten Modell zugeführte Wärme, die Stromkosten hängen zusätzlich vom Heizsystem ab.

### W14 · Konto mit Abzug

Eine feste Gebühr für gleich lange Zeiträume lässt aus gleichem Anfangsguthaben gleiche Reste. Ein vom jeweils verfügbaren Guthaben abhängiger Abzug macht den zeitlichen Ablauf wichtig. Damit lässt sich W10 vorbereiten.

**Für P3, Hinweise TL nur bei Bedarf.** Ein Guthaben steht eher für Energie, der Wärmestrom hängt aber vom Temperaturabstand ab. Der Vergleich scheitert, wenn sich die Wärmekapazität ändert. W12 oder W13 sind belastbarer.

## Rechenwege ohne neue Zahlen

### W15 · c2, zuerst den Abstand lösen

Mit (3) liefert $b/a=T_u$ direkt $T=T_u+C\exp(-at)$ und aus $T(0)=T_0$ folgt $C=T_0-T_u$. Alternativ $x=T-T_u$ setzen, dann $\dot x=-ax$, also für $x_0\ne0$ durch Trennung $\ln(x/x_0)=-at$. Bei $x_0=0$ bleibt die Temperatur konstant.

**Für P2 und P3, Lösung.** Hauptweg 5.1 wie in c2, weil er auch h2 trägt. Der Abstand erklärt das Exponentialgesetz. Bei der Trennung geht die konstante Lösung durch Division leicht verloren.

### W16 · d, den verbleibenden Anteil betrachten

Der Anteil $r=(T_m-T_u)/(T_{K,0}-T_u)$ liegt beim Abkühlen zwischen null und eins. Aus $r=\exp(-kA\,t_m/C_K)$ folgt $kA=-(C_K/t_m)\ln r$. Alternativ die in 05 angegebene umgekehrte Quotientenform verwenden, die ohne sichtbares Minuszeichen auskommt.

**Für P2, Lösung.** Der Anteil ist die beste Plausibilitätskontrolle, die positive Logarithmusform der kürzeste Rechenweg. Niemals einen einzelnen Temperaturwert logarithmieren. Eine Gerade aus mehreren Messungen wäre eine andere Aufgabe und bleibt außerhalb des Blatts.

### W17 · f2, zwei Zeilen subtrahieren

Für beide Fälle zählen von Beginn an dieselben Portionen. Unter den Annahmen des Blatts gilt $U_{\mathrm{end},1}=U_\mathrm{an}-Q_1$ und $U_{\mathrm{end},2}=U_\mathrm{an}-Q_2$. Subtraktion ergibt $C_G(\vartheta_1-\vartheta_2)=Q_2-Q_1$, weil $C_G=m_Kc_{p,K}+m_Mc_{p,M}$ in beiden Endzuständen gleich ist. Alternativ die Mischbilanzen aus a2 und e3 in die zwei Abkühlbilanzen aus f1 einsetzen, dann fallen die gemeinsamen Anfangsterme einzeln weg.

**Für P2, Lösung und Kontrolle.** Die erste Herleitung gewinnt durch den sichtbaren gemeinsamen Start. Die zweite hilft, wenn die mitgezählte zweite Milch irritiert. Nur deren Energie bleibt bis zur Zugabe gleich, ihre Wärmekapazität steht in keiner Abkühlgleichung des schwarzen Kaffees.

### W18 · g3, eine Gerade durch zwei Ergebnisse

Setzen Sie auf der waagerechten Achse die Milchtemperatur und auf der senkrechten $D=\vartheta_1-\vartheta_2$ an. Verbinden Sie die Punkte aus e3 und g2 mit den Ordinaten $+6{,}69$ K und $-0{,}78$ K. Für die Nullstelle gilt $\vartheta_*=\vartheta_\mathrm{kalt}+(\vartheta_\mathrm{warm}-\vartheta_\mathrm{kalt})D_\mathrm{kalt}/(D_\mathrm{kalt}-D_\mathrm{warm})$. Alternativ beide Endtemperaturformeln gleichsetzen, wie in Lösung (18).

**Für P2 und P3, Lösung.** Die Gerade ist leichter, weil beide Werte schon vorliegen. Die Näherung aus gerundeten Punkten kann in der letzten Stelle abweichen. Die Linearität setzt von der Milchtemperatur unabhängige Stoffdaten und unveränderte Abkühlparameter voraus.

### W19 · h2, zuerst das Gleichgewicht

Setzen Sie in der erweiterten Bilanz die zeitliche Änderung gleich null. Daraus folgt $T_\infty=T_u+\dot Q_W/kA$, und für $x=T-T_\infty$ gilt wieder $\dot x=-ax$. Damit lautet die Lösung $T(t)=T_\infty+(T_{1,0}-T_\infty)\exp(-at)$. Alternativ (3) mit unverändertem $a$ und $b=(kAT_u+\dot Q_W)/C_G$ verwenden.

**Für P2, Lösung h2.** Erst den Endwert zu finden macht h3 verständlicher. Die Form (3) im Arbeitsauftrag bleibt erfüllt, wenn man die beiden Koeffizienten vor dem Verschieben benennt. Stationär verschwindet hier die Speicheränderung, während zwei Wärmeströme weiterlaufen.

## Kernsatz und Auswahl

[Vorschlag] **W01 als Antwort in zwei Sätzen** für die Besprechung nach f3, Blatt gleich lang. Bisheriger Merksatz in Lösung f3 „Wer heißer ist, gibt mehr Wärme ab […] kalte Milch deshalb sofort hinein.“ → „Der schwarze Kaffee bleibt beim Warten heißer und gibt deshalb in den 45 Minuten mehr Wärme an den Raum ab. Nach dem Mischen enthalten beide Tassen gleich viel Kaffee und Milch, doch in Tasse 1 ist mehr Energie geblieben und ihr Milchkaffee ist wärmer.“ Der Ersatz in der Lösung ist länger. Er ersetzt dort zusätzlich die Wiederholung der Anfangsleistungen, falls gekürzt werden muss. Keine neue Teilaufgabe nach B07.

| Rang | Wahl | Warum gerade diese drei |
|---|---|---|
| 1 | W17 mit W02 als Einstieg | Behebt die schwerste Lücke in f2 und erklärt das Vorzeichen. |
| 2 | W05 | Dieselbe Skizze unterscheidet den Sprung in e3 von der Wärmeabgabe in f. |
| 3 | W10 | Trennt Energieerhaltung von einer zeitlich veränderlichen Verlustleistung, ohne weitere Rechnung. |
