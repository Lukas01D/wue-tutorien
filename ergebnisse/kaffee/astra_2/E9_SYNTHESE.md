# E9 Entscheidungsvorlage für die TL

Stand 16.12.2026 · GPT-6 in der Rolle Astra · Codex, Einzellauf ohne Dauerlauf  
Grundlage sind das Kaffee-Blatt vom 15.12.2026 mit Begleittexten, die dokumentierten Änderungen gegenüber dem 14.12., die Rückmeldung der TL, die Rückmeldung vom Lehrstuhl, die lokale Simulation und die [Blindprüfung](E1_BLIND.md) bis zur [Gegenprobe](E8_ROTSTIFT.md).  
**Kurzfassung.** [Vorschlag] Die neue Fassung als Grundlage behalten. Zuerst g4 und g5 samt Kontrolle und Hinweisen berichtigen, dann f2 und h4 schärfen. Die Kürzung auf acht Seiten getrennt erproben.

## Gesamturteil

[Beobachtung] Gegenüber dem 14.12. markieren b3 und c2 den Kühlabschnitt deutlicher, f2 zeigt das Ziel und g3 beschränkt den Gleichstand auf zwei Zugabezeiten. [Folgerung] (hoch) Die neue Fassung ist besser, vor allem weil das Gespräch mit dem Mitbewohner bis zur Gegenprobe in g5 trägt. Das größte verbleibende Problem ist g4. Wer die Kurve des schwarzen Kaffees richtig liest, kann trotzdem fälschlich folgern, dass die Milchmenge den Kipppunkt gar nicht beeinflusst. Der letzte Gesprächsimpuls in den Hinweisen TL verwechselt außerdem einen fehlenden Temperatursprung mit einer unveränderten Endtemperatur.

## Zehn Änderungen nach Wirkung

Die alten Textanfänge und Fundstellen sind [Beobachtung]. Die Pfeile ersetzen den bezeichneten Satz oder Abschnitt [Vorschlag]. Gründe sind [Folgerung] (hoch bei Bilanz und Wortlaut, mittel beim Leserverhalten). Wirkung, Aufwand und Risiko sind Einschätzungen vor dem Test. Die Länge bezieht sich auf das Aufgabenblatt.

|Rang|Kennung|Stelle|Änderung, alt → neu|Grund|Wirkung|Aufwand|Länge|Risiko|
|:--|:--|:--|:--|:--|:--|:--|:--|:--|
|1|[P03, P06](E4_KIPPPUNKT.md)|S. 5 g4|„Wovon hängt dieser Kipppunkt ab? …“ → „Der Kipppunkt ist ein gewichtetes Mittel der Temperatur des schwarzen Kaffees. Späte Minuten zählen stärker. Was erwarten Sie nach c2) bei halbem $kA$? Was vermuten Sie bei doppelter Milchmenge? Prüfen Sie beides getrennt in der Simulation. Beginnen Sie jedes Mal mit den Standardwerten. Zugabe und Ablesung bleiben bei 45 min. Bei welcher Milchtemperatur wechselt die Differenz das Vorzeichen?“|Die Kurve stützt die erste Vermutung. Die Milch verändert die Gewichtung nach dem Mischen.|hoch|mittel|leicht länger|Weniger freie Wahl|
|2|[P07](E4_KIPPPUNKT.md)|S. 6 g5|„Ihr Mitbewohner möchte eine Regel …“ → „Ihr Mitbewohner möchte nach 45 min möglichst warm trinken. Wann raten Sie zur sofortigen Zugabe, wann zum Warten bis zum Schluss? Ist am Kipppunkt jeder Zeitpunkt gleich gut? Wählen Sie Standardwerte und geben Sie die Milchtemperatur aus g3) ein. Verschieben Sie nur die Zugabe auf 20 min. Vergleichen Sie bei 45 min.“|g4 hinterlässt geänderte Werte. Eingießzeit und Ablesezeit sind verschiedene Größen.|hoch|klein|länger|Klicken ohne Vorhersage|
|3|[P03, P05, P12](E4_KIPPPUNKT.md)|Lösung g4 und g5, Hinweise TL zum Kipppunkt|„nicht wo er kippt“ bzw. „nur“ → „Mehr Milch verschiebt hier den Kipppunkt leicht nach oben.“ „Nur Milch, die immer so warm wäre wie der Kaffee gerade …“ → „Gleich warme Milch verhindert nur den Sprung. Je früher sie dazukommt, desto länger kühlt die größere Menge gemeinsam ab.“|Beide absoluten Aussagen sind fachlich falsch. Eine Entscheidung über den nächsten Augenblick beantwortet noch keine Frage über 45 min.|hoch|klein|gleich|Die lokale Regel muss an feste Milchtemperatur gebunden bleiben.|
|4|[R07](E2_RUECKMELDUNG.md)|S. 5 f2, Zielformel bleibt|„Zeigen Sie …“ → „Zeigen Sie die Beziehung durch Subtraktion zweier Energiebilanzen.“ Ganzer Tipp → „Zählen Sie zu jedem Kaffee von Anfang an seine Milch. Die zweite Portion bleibt bis zum Zugießen im Kühlschrank. Was fällt beim Subtrahieren weg?“|„Am Ende ist … dasselbe“ lässt gleiche Energie vermuten. Die neuen Sätze verlangen den Schritt, den Einsetzen überspringt.|hoch|klein|kürzer|Rechenweg stärker gelenkt|
|5|[L02](E5_FORMELN_LESEN.md)|S. 6 h4, S. 9 h|„Von welchen Größen …“ → „Wovon hängt der Endwert in h2) ab, wovon nicht? Ändern Sie gegenüber h3) jeweils nur eine Größe. Welcher Endwert folgt bei halbem $kA$? Was ändert mehr Milchkaffee (größeres $mc_p$) am Endwert und am Verlauf?“ Kontrolle „halbes $kA$: 80 °C“ → „Halbes $kA$ ergibt 80 °C. Mehr Inhalt allein ergibt weiter 50 °C, die Annäherung dauert länger.“|Beide Proben starten in h3. Sonst sind 50 und 80 °C als Bezug plausibel.|hoch|klein|leicht länger|Füllstand aus d im Gespräch aufgreifen|
|6|[P09](E4_KIPPPUNKT.md)|S. 9 g und rote Ergebnisse|Ab „Kipppunkt 63,2 °C …“ → „Kipppunkt 63,2 °C. Halbes $kA$ allein 71,0 °C, doppelte Milchmenge allein 63,5 °C. Unter dem jeweiligen Kipppunkt sofort, darüber am Schluss, genau dort beide Randzeiten.“ „nach 20 min …“ → „Zugabe bei 20 min. Bei 45 min ist Tasse 2 etwa 0,4 K kälter.“|Zwei konkrete Proben helfen zu Hause. „Kalt“ lässt den Bereich unterhalb der Schwelle offen.|hoch|klein|etwa gleich|Die übrigen Trends bleiben in der Lösung.|
|7|[P07](E4_KIPPPUNKT.md)|S. 5 QR-Kasten und Hinweise TL zur Bedienung|„Simulation zu Teil e …“ bis zur fett gesetzten Warnung → „Simulation zu e, g4 und g5. Ohne Simulation wiederholen Sie für g4 die Rechnung aus g3). Für g5 rechnen Sie bis zur Zugabe, mischen und rechnen bis zum Ende weiter.“ Hinweise „null ist (63,0 °C)“ → „Bei 63,0 °C bleiben 0,03 K. Für g5 können Sie 63,2 °C eintippen.“|Der Schieber springt um 0,5 °C. Das Zahlenfeld erlaubt feinere Eingaben. Auch der Rechenweg bleibt verfügbar.|hoch|klein|länger|Rechnung ohne Tool dauert länger.|
|8|[B26](E1_BLIND.md), [X21](E8_ROTSTIFT.md)|S. 3 Hinweis und Hinweise TL, Ergebnisse|„auf der letzten Seite“ → „in der Selbstkontrolle am Ende“. Den Verweis im Experiment auf die Beispielwerte lassen.|a bis f und die Annahmen stehen auf der vorletzten Seite.|mittel|sehr klein|gleich|gering|
|9|[R03, R05](E2_RUECKMELDUNG.md)|S. 4 b3 und c2|„Welcher Term beschreibt das Zugießen …?“ → „Welcher Term in (1) erfasst Milch beim Eintritt in die Tasse? Warum fehlt er hier?“ „zu jeder Zeit“ → „während des Abkühlens“.|Auch ein kurzer Zustrom transportiert Energie. Die Kühlgleichung gilt abschnittsweise.|mittel|klein|etwa gleich|Der Bezug zu (1) darf beim Kürzen nicht entfallen.|
|10|[H14, H15, H17](E3_GESCHICHTE.md)|S. 4 bis 6 vor e, f, h|„… Tasse 2 bekommt ihre Milch“ → „Nach 45 min endet das Telefonat. Noch ist Tasse 2 schwarz.“ Vor f „Das klären die Wärmen …“ → streichen. Vor h „steht jetzt …“ → „Wieder Tasse 1 mit kalter Milch. Erst ohne Wärmer, dann mit konstantem $\dot Q_W$ ab dem Mischen bei gleichem $kA$.“|Die Handlungen folgen der Reihenfolge e2, e3 und h1, h2. Die Frage vor f trägt allein.|mittel|klein|kürzer|Zeitanker vor e erhalten|

## Acht Seiten als zweite Probe

[Vorschlag] Zuerst [Satz A, X02 bis X15](E8_ROTSTIFT.md) im Zusammenhang prüfen. Ziel sind Grundlagen auf S. 1, sechs Lernziele, Küche, Bild und Vorab-Frage auf S. 2, Gegeben bis b3 auf S. 3, c bis möglichst g2 auf S. 4, der Rest bis i4 auf S. 5. Experiment und beide Kontrollseiten bleiben erhalten. Die Kürzungen vor f und in f2 bezahlen die zusätzlichen Angaben in g5 und am QR-Code. [neu aufrollen] X05 verschiebt nur die beiden Variantenwerte in ihre neuen eigenständigen Einleitungen, mit den bisherigen Indizes. Dadurch wird auf S. 3 Platz für b3 frei.

[Folgerung] (mittel) Maßgeblich ist, ob die Vorab-Frage vollständig zur Abbildung rückt und g bis i anschließend Platz finden. Ein Neusatz ist nicht erfolgt. [Vorschlag] Bei einem einzelnen Überlauf zunächst X17 oder X19 aus Satz B. Lieber neun Seiten als eine gestrichene Begründung oder eine unbrauchbare Kontrolle.

## Entscheidungen für die TL

|Nr.|Frage|Optionen|[Vorschlag] Empfehlung mit Grund|
|:--|:--|:--|:--|
|1|Wie viel von g4 vorgeben?|Mittel selbst entdecken oder Gewichtung benennen|Gewichtung nennen, Wirkungen vorhersagen lassen. Die schwarze Kurve allein reicht für die Milchmenge nicht.|
|2|Wie offen bleibt f2?|Zahlenvergleich, Nachweis mit Ziel oder freie Herleitung|Nachweis mit Ziel. Im [Testlauf U05](E6_BADEWANNE.md) beobachten, ob die Person die gleiche Anfangsenergie begründet.|
|3|Was passt in 90 Minuten?|g5 gemeinsam oder Abschluss nach g2 mit Vertiefung zu Hause|g1 und g2 gemeinsam, danach je nach Zeit. Bei Reserve [Q01](E7_QUERGEDACHT.md) mit 70 °C und zwei Gesprächsdauern. f3 und die Messauswertung schützen.|
|4|Was hat Vorrang bei Überlauf?|Acht Seiten verbindlich oder Selbstständigkeit sichern|Selbstständigkeit. Besonders g5, h4 und beide Kontrollseiten erhalten.|

## Beibehalten

[Vorschlag] Das Kreuz mit Begründung und Rückbezug in e3, die Annahmenwahl, den QR-Code nach e samt Warnung zur Modellprüfung, f3 und die drei Abschnittstitel lassen. g3 vergleicht weiterhin nur die Ränder. g5 behält die 20-Minuten-Probe als Modellvergleich. Bei ±0,5 K je Ablesung wäre der Abstand von etwa 0,4 K experimentell nicht sicher auflösbar. Die Badewanne bleibt gestrichen. Keine zusätzliche Aufgabe und keine weitere Überschrift für a bis f. Blatt jeweils gleich lang.
