# E8 Entscheidungsvorlage für das Kaffee-Blatt

Stand 14.12.2026 · Codex, GPT-6 in der Rolle Astra · Einzellauf ohne Dauerlauf  
Grundlage sind die [Blindprüfung](E1_STOLPERSTELLEN.md), die Etappen 2 bis 7, das Aufgabenblatt, die Rückmeldung vom Lehrstuhl sowie 03 bis 06 und 08.  
**Kurzfassung.** Ich empfehle den Feinschliff. Wenn nur drei Änderungen möglich sind, würde ich den Vergleichszeitpunkt, die Bilanzgrenze in f2 und den Geltungsbereich der Energiegleichung klären.

## Gesamturteil

[Beobachtung] Die Rückmeldung vom Lehrstuhl lobt den Weg von der Vermutung zur Erklärung und die typischen Fehler in der Selbstkontrolle. Sie nennt keine Einzelstellen. [Folgerung] (hoch) Wer bei 45 Minuten den schwarzen Kaffee mit dem Milchkaffee vergleicht, kann korrekt rechnen und die entgegengesetzte Antwort erhalten. In f wechselt außerdem unauffällig, welche Portionen zur Bilanz gehören. [Vorschlag] Diese beiden Übergänge ausdrücklich benennen und die Erklärung weiterhin den Studierenden überlassen.

## Zehn Änderungen nach Wirkung und Aufwand

[Vorschlag] Jede Zeile ist eine zusammengehörige Änderung. Die Kennungen verweisen auf die ausführlichen Vorschläge in den verlinkten Etappen. [Folgerung] (mittel) Wirkung, Aufwand und Risiken sind Einschätzungen vor dem Lesetest. Die Länge bezieht sich auf die jeweilige Änderung im Blatt.

| Rang | Kennung | Stelle | Änderung | Grund | Wirkung | Aufwand | Länge | Risiko |
|---|---|---|---|---|---|---|---|---|
| 1 | F01, F36, A39 | S. 3, 4, 8 | „Welche Tasse ist nach 45 Minuten wärmer?“ → „Welcher Milchkaffee ist nach 45 Minuten wärmer, direkt nach der Zugabe in Tasse 2?“ In der Datentabelle „45“ → „45 vor“ und „0“ → „0 nach“. Darunter 44,8 °C und 38,9 °C als fertige Milchkaffees im berechneten Beispiel zusammen nennen. | Die letzte Spalte zeigt Tasse 2 vor der Zugabe. | hoch | klein | länger | Der Sprung wird betont. |
| 2 | F06, G17, W17 | S. 4 f1/f2 | f1 auf die positive Abgabe der Tasseninhalte begrenzen. In f2 beide Portionen von Beginn an zählen. Kurztext unten. | Verhindert eine Bilanz mit zwei verschiedenen Anfangsenergien. | hoch | klein | kürzer | Zu viel Hilfe, mit K17 testen. |
| 3 | F04, F05, G17 | S. 1 | „Eine globale Bilanz setzt voraus …“ → „Hier nehmen wir ideale Durchmischung an.“ Die Energiegleichung auf den passenden Fall begrenzen. | Gilt sonst scheinbar auch für die Wanne mit Zulauf. | hoch | klein | gleich | Zu viele Bedingungen in einem Satz. |
| 4 | M20, M21, M24 | S. 7 f, S. 8 h | In f2 neben den Zahlen die Beziehung mit der Wärmekapazität zeigen. In h auf den Ausgleich der Wärmeströme im Endzustand hinweisen. | Die Zahlen allein prüfen keine Herleitung. | hoch | klein | länger | Platz in der Tabelle. |
| 5 | F10, F18, F19 | S. 4 b1 bis c2 | „nach dem Zugießen“ → „während der Abkühlung“. In c2 je Tasse eine Anfangsbedingung, dann eine allgemeine Lösung verlangen. | Die Skizze zeigt den Milchpfeil, die Bilanz beschreibt das Warten. | hoch | klein | gleich | Zwei vollständige Lösungen könnten vermutet werden. |
| 6 | A38, F12, F31, F39 | S. 6 und 8 | „Vor der Messung“ → „Vor dem Vergleich der Endwerte“. Vorher und nachher in der Tabelle kennzeichnen. Gefragt ist ein auflösbarer Abstand. | e liegt erst während des Versuchs vor. Ein kleiner Abstand beweist keine Gleichheit. | hoch | mittel | gleich | Zu späte Vorhersage. [neu aufrollen] R25 nur für die Überschrift. |
| 7 | F15, F17, A37 | S. 2 und 3 | „warum der Zeitpunkt … beeinflusst“ → „ob es … auf den Zeitpunkt der Zugabe ankommt“. Geschichte kürzen, ersten Durchgang und Übung im vorhandenen Wegweiser trennen. | Lässt alle drei Vermutungen zu und schafft Platz. | hoch | klein | kürzer | Ein freiwilliges i wird öfter übersprungen. |
| 8 | F08, F09, F27 | S. 5 h | „einer Tasse wie Tasse 1“ → „Tasse 1 aus a2 mit kalter Milch“. Die Trinktemperatur als stationären Endwert vorgeben. | Trennt den Fall g vom Wärmer und den Grenzwert vom Wert nach 45 Minuten. | hoch | klein | kürzer | „Stationär“ kann mit fehlendem Wärmestrom verwechselt werden. |
| 9 | F07, F28, G13 | S. 5 i | „Welcher Weg braucht weniger Energie?“ → „Welcher Weg braucht insgesamt weniger Energie zum Erwärmen des Wassers, einschließlich der Erstfüllung?“ Gleiche Kaltwassertemperatur und gleiches konstantes $kA$ ansetzen. | Bei Betrachtung nur des Nachfüllens wird eine andere Frage beantwortet. | hoch | klein | länger | Das vereinfachte Wannenmodell braucht eine klare Grenze. |
| 10 | F11, F25, F35 | S. 4, 5, 8 g | „Wirkungen der Milch“ → „Wärmekapazität des Gemischs und die Milchtemperatur“. Beide Endwerte in der Kontrolle zuordnen. | Eine Regel soll den Wechsel begründen können. | mittel | klein | kürzer | Die beiden Größen sind als Denkanstoß vorgegeben. |

### Drei Textentscheidungen, die zusammenpassen

[Vorschlag] **Zu Rang 2** in f2 den ganzen Satz „Zeigen Sie mit einer Energiebilanz um Kaffee und Milch, dass die Differenz $Q_2-Q_1$ den Temperaturunterschied $\vartheta_1-\vartheta_2$ aus e) ergibt.“ ersetzen → „Bilanzieren Sie für jede Tasse Kaffee und Milch gemeinsam, auch vor der Zugabe. Drücken Sie $\vartheta_1-\vartheta_2$ durch $Q_2-Q_1$ aus.“ Etwa gleich. In f1 kühlt in Tasse 2 nur der Kaffee ab. Die zugehörige Milch bleibt im Kühlschrank auf ihrer vorgegebenen Temperatur.

[Vorschlag] **Zu Rang 3** unter (1) die Fassung G17 verwenden. „Über eine Zeitspanne gilt ohne Arbeit $Q=\Delta U=mc_p\Delta T$.“ → „Ohne Stoffaustausch, Arbeit und innere Quellen gilt $mc_p\Delta T=\Delta U=Q_\mathrm{zu}-Q_\mathrm{ab}$.“ Länger. Die feste Masse und die Stoffannahmen im Satz davor nennen. F04 gleicht den Zusatz weitgehend aus.

[Vorschlag] **Zu Rang 4** erst in der Selbstkontrolle die bloße Differenz „$\vartheta_1-\vartheta_2=6{,}69$ K“ ersetzen → „$\displaystyle\vartheta_1-\vartheta_2=\frac{Q_2-Q_1}{m_Kc_{p,K}+m_Mc_{p,M}}=6{,}69$ K“. Länger. Die vorhandenen Fehlerwerte bleiben. Platz über die kurze f3-Antwort und den Vorspann aus E5 gewinnen. Bei Platzmangel zuerst die neue Zusatzdiagnose zu h zurückstellen.

## Zwei Wege

**Feinschliff A41, empfohlen.** [Vorschlag] Die zehn Eingriffe auf sechs Aufgabenseiten und zwei Seiten Kontrolle verteilen. Die kürzere Geschichte F17, a1 nach F37 und die verkürzten Einleitungen zu g und h gleichen Mehrtext aus. Auf S. 3 „auf der letzten Seite“ → „auf S. 7 und 8“, gleich. QR nach e, zweite Vorhersage vor g2 und fünf Experimentfragen bleiben. Die genaue Seitenpassung ist ohne Neusatz offen.

**Mutige Fassung A42.** [Vorschlag] [neu aufrollen] R12, B11, R16 und R18. Vier Aufgabenseiten für Grundlagen, Situation mit Vorab-Frage, Rechnung bis f und Gegenprobe mit Experiment. Dazu zwei Kontrollseiten. g3/g4, h, i und j mit Daten und Kontrolle in eine gesonderte Übungsfolge. Das Experiment käme damit unmittelbar zur Erklärung, die im jetzigen Ablauf durch mehrere Anwendungen von ihm getrennt ist. Das Kernblatt wird kürzer, der gesamte Stoff kaum. [Folgerung] (mittel) Die Seite mit a bis f wäre eng. Erst bei Abbrüchen wegen des Umfangs lohnt dieser Umbau.

## Entscheidungen der Tutoriumsleitung

| Nr. | Frage | Optionen | [Vorschlag] Empfehlung mit Grund |
|---|---|---|---|
| 1 | Wie viel soll f2 vorgeben? | System benennen oder selbst finden lassen | G17 zuerst. K17 ist die offenere Alternative, wenn die getrennte Milch von selbst mitgezählt wird. Etwa gleich. |
| 2 | Wie viele Ziele stehen im Kasten? | Sechs präzisieren oder drei bündeln | Nach dem Test des Originals zunächst F15, kürzer. Bei Überlastung A36 mit drei Zielen, deutlich kürzer. [neu aufrollen] R03/B03/B05 wegen vorweggenommener Antwort und unklarer Prioritäten. |
| 3 | Was ist beim ersten Durchgang verbindlich? | Alles fortlaufend oder ein markierter Kern | Bis f, g1/g2 und Experiment. g3/g4, h und j als Übung sichern. i freiwillig. A37 etwa gleich. |
| 4 | Soll g im Experiment bestätigt werden? | Rechenvergleich oder zweiter Versuch | Rechenvergleich, Länge gleich. Nach 05 beträgt der Abstand bei warmer Milch 0,78 K. Er liegt unter der auf S. 8 genannten Grenze von etwa 1 K. |
| 5 | Was ist vor dem ersten Einsatz zu testen? | Direkt umarbeiten oder eine Person zuerst am Original beobachten | Erst K21. Ein falscher Vergleich trotz richtiger Rechnung ist besonders aufschlussreich. Blatt gleich. |

## Wohin mit den übrigen Ideen?

[Vorschlag] **Lösung** erhält W17 mit beiden Energiebilanzen, W05 mit Kurvensprung und Flächen sowie W19 zum stationären Endwert. **Hinweise TL** erhalten W10 als Gegenfrage zur gleichen Verlustleistung und K14 zum bereits verwendeten Messpunkt. **Simulation** dient dem freiwilligen Vergleich am Kipppunkt und der Änderung nur der Tassenwärmekapazität. Keine neue Pflichtaufgabe, Blatt jeweils gleich. Die Beispielwerte auf S. 8 bleiben bis zum Probelauf als berechnet gekennzeichnet.

## Blick nach vorn

[Folgerung] (mittel) Die wichtigste zusätzliche Frage wäre „Woran erkenne ich bei einem richtigen Kreuz eine falsche Erklärung?“ Eine zweite wäre „An welcher Stelle kann eine Person nach einem eigenen Fehler wieder selbstständig einsteigen?“ Mit mehr Zeit würde ich zwei unabhängige Erstlesungen von G17 und K17 vergleichen und nach der Messung prüfen, ob die Fehlerhinweise noch zu den neuen Werten passen.

[Vorschlag] Für weitere Tutorien dieselbe Folge verwenden. Erst eine begründete Entscheidung, dann eine Rechnung, danach einen Satz zur Ursache. Bei jedem Wechsel von Zeit, System oder Zielgröße den Bezug nennen. Pro zentraler Aufgabe mindestens einen beobachtbaren Fehler mit einem konkreten Prüfschritt verbinden. Durch Ersatz bestehender Hinweise bleibt der Umfang gleich.

**Zum Nachschlagen** · [Lesestellen](E1_STOLPERSTELLEN.md) · [Wortlaut](E2_FORMULIERUNGEN.md) · [Aufbau](E3_AUFBAU.md) · [Erklärungen](E4_WEGE.md) · [Selbstkontrolle](E5_FEHLVORSTELLUNGEN.md) · [Testlauf](E6_QUERGEDACHT.md) · [Gegenprobe](E7_GEGENPROBE.md) · [Protokoll](ASTRA_PROTOKOLL.md)
