# Klausuranalyse Wärmeübertragung: So baut der Lehrstuhl Aufgaben zu instationären globalen Energiebilanzen

**Stand:** 07.11.2026
**Zweck:** Orientierung für die neue Tutoriumsaufgabe zu instationären globalen Energiebilanzen (Kaffee-Aufgabe, Variante B). Keine Schablone, sondern belegte Beobachtungen.
**Grundlage:** vier Klausuren des Lehrstuhls für Fluidverfahrenstechnik unter Prof. Riese mit Musterlösungen, Formelsammlung 2026, Übersicht des Lehrstuhls zu Klausuraufgaben und Tutorien. Zur Gegenprobe: die älteren Klausuraufgaben, die in den aktuellen Tutorien 6 und 7 abgedruckt sind. Der Entwurf der Kaffee-Aufgabe kommt erst in Abschnitt 5 vor.

---

## Lesehilfe

### Kürzel

| Kürzel | Bedeutung | Datei |
|---|---|---|
| K 2024-02 | Klausur vom 12.02.2024 (30 P, 60 min) | text/Klausur_2024-02-12.txt, eingang/Klausur_2024-02-12.pdf |
| K 2024-08 | Klausur vom 02.08.2024 (60 P, 60 min) | text/Klausur_2024-08-02.txt, eingang/…pdf |
| K 2025-02 | Klausur vom 11.02.2025 (Deckblatt 60 P, die Einzelpunkte ergeben 62 P) | text/Klausur_2025-02-11.txt, eingang/…pdf |
| K 2025-08 | Klausur vom 01.08.2025 (60 P, 60 min) | text/Klausur_2025-08-01.txt, eingang/…pdf |
| ML | Musterlösung der jeweiligen Klausur | text/Klausur_<Datum>_Loesung.md |
| FS | Formelsammlung 2026 | text/UEB_00_2026_Formelsammlung_final.md |
| Übersicht | „Übersicht Klausuraufgaben, Tutorien NEU“ | text/TUT_Übersicht_Klausuraufgaben_Tutorien.md |
| TUT 5, 6, 7 | aktuelle Tutorien des Lehrstuhls: Bilanzen Teil I, II, III | text/TUT_Tutorium_5…7_….md |
| Entwurf | Kaffee-Aufgabe Variante B und Lösung | material/Kaffee_Aufgabe_Variante_B.md, material/Kaffee_Loesung.md |

**Fundstellen** schreibe ich als „K 2024-08, A2c, 10,5 P“ (Klausur, Aufgabe 2, Teil c, Punkte). „F3“ ist Frage 3 des Fragenteils.

**Kennzeichen**

- **IG**: instationäre globale Energiebilanz im engen Sinn (Temperatur nur von der Zeit abhängig, $T(t)$ aus einer linearen DGL erster Ordnung).
- **IG-P**: instationäre globale Bilanz mit Phasenwechsel bei konstanter Temperatur (lineare Integration statt Exponentialfunktion).
- „(unsicher)“: nicht sicher erkennbar. „(eigene Nachrechnung)“: mit Python nachgerechnet. „(eigene Einordnung)“: meine Klassifikation, nicht Wortlaut des Lehrstuhls.

### Quellenlage und Grenzen

- In allen vier PDF-Fassungen stehen hinter den Teilaufgaben Ergebnisse in roter Schrift (zum Beispiel K 2024-02, A2e: „DGL: T(t) = …“ und „t = … = 3202,33 s = 0,89 h“). Im Aufgabentext der Musterlösungen fehlen diese Zeilen. Vermutlich ist das die zum Üben verteilte Fassung, nicht das Prüfungsblatt (unsicher). Für die Stilanalyse habe ich die roten Zeilen ausgeklammert.
- Der Textauszug aus den PDFs hat in K 2024-08 und K 2025-02 die Umlaute verloren. Wo der Wortlaut zählt, habe ich die PDF-Seiten als Bild geprüft.
- Vier Klausuren sind wenig. Häufigkeiten sind Tendenzen, keine Statistik.
- Die Übersicht des Lehrstuhls ordnet nur Klausuren von 2012 bis 2022 zu. Die vier Klausuren unter Prof. Riese kommen darin nicht vor.
- Die Übungsblätter waren nicht Teil dieses Auftrags. Übung 6 enthält eine instationäre Aufgabe (Wassertank), die habe ich nicht ausgewertet.

---

## 0 Kurzfassung

1. **Selten, aber gewichtig.** Eine IG-Stelle im engen Sinn gibt es in 2 von 4 Klausuren: K 2024-02, A2e (4,75 P, Abkühlzeit eines Rührkessels) und K 2024-08, A2c (10,5 P, notwendige Kühlraumtemperatur für ein Bierfass). Dazu kommen zwei Phasenwechsel-Varianten (K 2024-08, A2d, 9,5 P; K 2025-08, A1c, 4 P). K 2025-02 hat keine. Zusammen 28,75 von 212 P (13,6 %), im engen Sinn 15,25 P (7,2 %).
2. **Position.** Die IG-Stelle ist immer eine einzelne Teilaufgabe am Ende oder kurz vor Ende einer großen Aufgabe, meist nach einer Skizze und nach der Berechnung von α oder k. Oft leitet ein Szenenwechsel ein („Nachdem die Reaktion abgeschlossen ist, …“).
3. **Keine Methodenvorgabe.** Gefragt wird nach einer Zielgröße („Wie lange dauert es …?“, „Bestimmen Sie die dafür notwendige Kühlraumtemperatur“). Das Wort „instationär“ steht in keiner der vier Aufgabenstellungen. Bilanz, Lösungsweg und Anfangsbedingung müssen die Studierenden selbst mitbringen.
4. **Erwarteter Weg laut ML.** $\frac{dU}{dt} = -\dot Q_{ab}$, dann $m\,c_p\,\frac{dT}{dt}$, dann $\dot Q_{ab} = kA\,(T - T_\infty)$, einsetzen, in die Form $\frac{dT}{dt} + aT = b$ bringen (FS 5.1), $T = \frac{b}{a} + C\,e^{-at}$, Anfangsbedingung, $T(t)$, nach $t$ oder $T_\infty$ umstellen, Zahl. Trennung der Variablen ist ausdrücklich als Alternative zugelassen.
5. **Bewertung.** Vor dem ersten Zahlenwert sind rund 90 % der Punkte vergeben (K 2024-02, A2e; K 2024-08, A2c, A2d), beim Eisspeicher 75 % (K 2025-08, A1c). Die Zahl am Ende bringt 0,5 bis 1 P. Seit 2025 verlangen die Klausuren ausdrücklich, Zahlen erst zum Schluss einzusetzen.
6. **Was nie gefragt wird.** Zeitkonstante, stationärer Endwert als eigene Frage, Biot-Zahl, Plausibilitätsprüfung, Aufheizvorgänge, Wärmequellen in der instationären Bilanz, Mischungstemperaturen, kA aus Messwerten.
7. **Kaum Text.** In den Rechenaufgaben bringen verbale Antworten zusammen etwa 1 von 151,5 P. „Begründen“, „Zeigen“, „Vergleichen“, „Diskutieren“ und „Vereinfachen“ kommen in keiner Klausur vor. Qualitatives prüft der Lehrstuhl über Skizzen mit Vorlage (8 % der Aufgabenpunkte), Theorie im Fragenteil (27 bis 33 % der Klausur).
8. **Entkoppelte Teilaufgaben.** Ersatzwerte mit „Machen Sie eindeutig kenntlich, welchen Wert Sie verwenden!“, vorgegebene Werte („Verwenden Sie k_a A = 500 W/K“) und Unabhängigkeitshinweise sorgen dafür, dass jeder Teil allein lösbar ist.
9. **Formel 5.1 als Bindeglied.** Dieselbe Form tritt für $T(t)$ (instationär global) und für $T(x)$ (stationär differentiell mit Enthalpiestrom) auf, in K 2024-02 direkt nacheinander (A2d, A2e) mit fast gleichem Lösungsschema.
10. **Entwurf Kaffee im Vergleich.** Klausurnah sind Bilanz und Lösung (b), die umgekehrte Nutzung der Lösung (c) und die Entscheidungsfrage (d). Es fehlen die häufigste Klausurfrage (Dauer bis zu einer Temperatur), der Weg über FS 5.1 mit a, b und Anfangsbedingung, eine Frage nach einer notwendigen Temperatur, die Profilskizze zur Annahme „homogen“ und eine Phasenwechsel-Variante. Frage 1, g, Hausaufgabe und Versuch haben keine Entsprechung in den Klausuren, a, e und f nur teilweise. Zusammen verlangen sie deutlich mehr verbale Begründung, als eine Klausur je verlangt.

---

## 1 Überblick je Klausur

### 1.1 Gesamtbild

| | K 2024-02 | K 2024-08 | K 2025-02 | K 2025-08 |
|---|---|---|---|---|
| Punkte | 30 | 60 | 60 (Summe der Teile: 62) | 60 |
| Dauer | 60 min | 60 min | 60 min | 60 min |
| Formelsammlung | „Nicht erlaubt sind: … Formelsammlungen!“ | „bereitgesellte (sic) Formelsammlung des FVT“ erlaubt | erlaubt | erlaubt |
| Fragenteil | 2 Fragen, 8 P (27 %) | 6 Fragen, 16 P (27 %) | 6 Fragen, 16,5 P (27 %) | 8 Fragen, 20 P (33 %) |
| Aufgabe 1 | Solarkollektor, 4 P | Rohrbündelwärmeübertrager, 11 P | Bilanzierung, 14,5 P | Wärmespeicher, 16 P |
| Aufgabe 2 | Rührkessel, 18 P | Beer Battle 2024, 33 P | Klimaanlage, 31 P | Elektrisch beheizter Ofen, 24 P |
| **IG** | A2e: 4,75 P (15,8 %) | A2c: 10,5 P (17,5 %) | keine | keine |
| **IG-P** | keine | A2d: 9,5 P (15,8 %) | keine | A1c: 4 P (6,7 %) |
| Besonderheit Deckblatt | | | | „Setzen Sie Zahlenwerte bitte erst zum Schluss der Rechnung ein!“ |

Auf allen vier Deckblättern steht: „Verwenden Sie bei der Lösung der Aufgaben und Fragen die in der Aufgabenstellung vorgegebenen Formelzeichen und Symbole.“

### 1.2 K 2024-02 (12.02.2024, 30 P)

**Fragenteil**

| Teil | P | Inhalt | Operator im Wortlaut |
|---|---|---|---|
| F1 | 4 | Wärme, Wärmestrom, Wärmestromdichte, Temperaturgradient | „Erläutern Sie folgende Grundbegriffe … Geben Sie die jeweils gültigen Einheiten an.“ |
| F2 | 4 | Geschwindigkeits- und Temperaturgrenzschicht | „Erklären Sie die Begriffe … Fertigen Sie zusätzlich zwei Skizzen an und beschriften Sie diese.“ |

**Aufgaben**

| Teil | P | Inhalt | Operator im Wortlaut | Art (eigene Einordnung) | |
|---|---|---|---|---|---|
| A1a | 0,5 | im Wärmeübertrager abgegebener Wärmestrom | „Welcher Wärmestrom wird … abgegeben?“ | stationär global, $\dot Q = \rho \dot V c_p \Delta T$ | |
| A1b | 2,5 | vom Kollektor aufgenommener Strahlungswärmestrom | „Welcher Wärmestrom wird … aufgenommen?“ | Strahlung, grauer Strahler | |
| A1c | 1,0 | Anteil der Strahlung im Wärmeträger | „Welcher Anteil … wird … aufgenommen?“ | Verhältnis | |
| A2a | 1,5 | radialer Temperaturverlauf vom Kühlrohr bis zur Umgebung | „Zeichnen Sie … Es soll gelten T_w < T_U < T_R. Nehmen Sie an, … Beschriften Sie Ihre Skizze.“ | Skizze, Wärmedurchgang | |
| A2b | 3,0 | α_i im Kühlrohr | „Bestimmen Sie den inneren Wärmeübergangskoeffizienten …“ | erzwungene Konvektion | |
| A2c | 2,5 | k_a | „Berechnen Sie … Nehmen Sie … α_i = 6000 W/(m² K) und … α_a = 3000 W/(m² K) an.“ | Wärmedurchgang Zylinder | |
| A2d | 6,25 | Austrittstemperatur des Kühlwassers | „Berechnen Sie … 1) Zeichnen Sie den differentiellen Bilanzraum mit allen ein- und austretenden Strömen auf. 2) Stellen Sie anschließend die axiale, differentielle Wärmebilanz auf. Verwenden Sie k_a A = 500 W/K.“ (0,75 P und 5,5 P) | stationär differentiell, FS 5.1 | |
| A2e | 4,75 | Abkühlzeit des Reaktorinhalts | „Wie lange dauert es das Gemisch auf die Temperatur T = 30 °C abzukühlen?“ | instationär global, FS 5.1 | **IG** |

### 1.3 K 2024-08 (02.08.2024, 60 P)

**Fragenteil**

| Teil | P | Inhalt | Operator im Wortlaut |
|---|---|---|---|
| F1 | 3 | Definition Wärmeleitung, Konvektion, Strahlung | „Geben Sie jeweils eine kurze Definition … an.“ |
| F2 | 2 | Eigenschaften dimensionsloser Kennzahlen | „Nennen Sie zwei Eigenschaften …!“ |
| F3 | 1 | Voraussetzung linearer Temperaturverlauf | „Erläutern Sie unter welchen Voraussetzungen …!“ |
| F4 | 3 | Reflexion, Absorption, Transmission | „Erläutern Sie graphisch … Benennen Sie alle Wärmeströme in Ihrer Skizze eindeutig!“ (Skizzenvorlage) |
| F5 | 2 | Strahlung erst bei hohen Temperaturen relevant | „Erläutern Sie mit Hilfe des Kirchhoff‘schen Gesetz, warum …!“ |
| F6 | 5 | Annahmen der Nusselt'schen Wasserhauttheorie | „Nennen Sie die … zu Grunde liegenden Annahmen!“ |

**Aufgaben**

| Teil | P | Inhalt | Operator im Wortlaut | Art (eigene Einordnung) | |
|---|---|---|---|---|---|
| A1a | 4 | übertragener Wärmestrom, Austrittstemperatur Flusswasser | „Berechnen Sie …“ mit Ersatzwert-Hinweis | stationär global (Wärmeübertrager) | |
| A1b | 6,5 | Fläche, Rohrzahl, Rohrlänge | „Berechnen Sie … Beachten Sie die Definition der logarithmischen mittleren Temperaturdifferenz: …“ | Wärmeübertrager, LMTD | |
| A1c | 0,5 | konstruktive Änderung bei kürzeren Rohren | „Welche konstruktive Änderung schlagen Sie vor, …?“ | verbaler Vorschlag | |
| A2a | 3 | Temperaturprofil Fass für (1) λ_B → ∞ und (2) λ_B ≠ ∞ | „Zeichnen Sie für einen beliebigen Zeitpunkt während des Abkühlvorgangs qualitativ das Temperaturprofil … Nutzen Sie dafür die folgende Vorlage:“ | Skizze zur Annahme „homogen“ | bereitet IG vor |
| A2b | 10 | k_a außen, freie Konvektion | „Berechnen Sie den Wärmedurchgangskoeffizient k_a …“ mit Annahme zur Wandtemperatur und „Erinnerung: R_λ,Hohlzyl. = …“ | freie Konvektion, Wärmedurchgang | bereitet IG vor |
| A2c | 10,5 | notwendige Kühlraumtemperatur für 36 h | „Bestimmen Sie die dafür notwendige Kühlraumtemperatur T_K.“ mit Ersatzwert k_a = 3 W/(m² K) | instationär global, umgekehrte Frage | **IG** |
| A2d | 9,5 | Anteil festes Bier nach 100 h | „Berechnen Sie den volumetrischen Anteil an festem Bier φ zum Zeitpunkt Δt_2 = 100 h.“ | instationär global mit Erstarren | **IG-P** |

### 1.4 K 2025-02 (11.02.2025, 60 P laut Deckblatt)

**Fragenteil**

| Teil | P | Inhalt | Operator im Wortlaut |
|---|---|---|---|
| F1 | 3 | Definition der drei Mechanismen | „Geben Sie jeweils eine kurze Definition … an.“ |
| F2 | 2 | Kirchhoff, Strahlung bei hohen Temperaturen | „Erläutern Sie mit Hilfe des Kirchhoff‘schen Gesetz, warum …!“ |
| F3 | 1 | Begründung der LMTD | „Warum ist es notwendig, …?“ |
| F4 | 3,5 | Temperaturgrenzschicht an der ebenen Platte | „Zeichnen Sie schematisch … und benennen Sie alle relevanten Größen!“ (Skizzenvorlage) |
| F5 | 2 | freie und erzwungene Konvektion | „Erläutern Sie den Unterschied …!“ |
| F6 | 5 | Annahmen der Nusselt'schen Wasserhauttheorie | „Nennen Sie …!“ |

**Aufgaben**

| Teil | P | Inhalt | Operator im Wortlaut | Art (eigene Einordnung) |
|---|---|---|---|---|
| A1a | 1 | Temperaturprofil Zylinder mit Wärmequelle | „Skizzieren Sie das qualitative Temperaturprofil für den stationären Zustand. Nutzen Sie dafür die folgende Vorlage:“ | Skizze |
| A1b | 2,5 | differentieller Bilanzraum | „Zeichnen Sie den Bilanzraum (differentielles Volumenelement) und kennzeichnen Sie die ein- und austretenden Wärmeströme.“ | Bilanzraum-Skizze |
| A1c | 5 | Energiebilanz | „Leiten Sie die allgemeine Energiebilanz für den stationären Zustand her.“ | stationär differentiell, Quelle q |
| A1d | 2 | Randbedingungen | „Geben Sie die notwendigen Randbedingungen für r = 0 und r = R an.“ | Randbedingungen |
| A1e | 4 | Temperaturverteilung | „Bestimmen Sie die stationäre Temperaturverteilung, indem Sie die Differenzialgleichung aus Teil c) lösen.“ mit „Hinweis:“ (Zielgleichung) | DGL 2. Ordnung, direkt integriert |
| A2a | 3 | Wärmestrom durch die Saphirwand | „Wie viel Wärme sollte von Klimaanlage aufgenommen werden, damit …“ | Wärmeleitung |
| A2b | 3 | Temperaturprofil Rohr bis Umgebung | „Zeichnen Sie für stationären Zustand qualitativ das Temperaturprofil … Nutzen Sie dafür die folgende Vorlage:“ | Skizze |
| A2c | 3,5 | α_i | „Berechnen Sie den Wärmeübergangskoeffizienten α_i …“ | erzwungene Konvektion |
| A2d | 2 | α_a aus Bilanz | „Leiten Sie mithilfe einer globalen Energiebilanz für die Rohrwand eine Beziehung für … α_a … her.“ mit „Hinweis 2: Bitte setzen Sie keine Werte ein!“ | stationär global, symbolisch |
| A2e | 4 | α_a aus Korrelation | „Leiten Sie nun mithilfe Nusselt-Zahl eine weitere Beziehung … her.“ | freie Konvektion, symbolisch |
| A2f | 7 | Wandtemperatur | „Stellen Sie mit den Beziehungen aus den Aufgabenteilen d) und e) eine Gleichung … auf und lösen Sie diese Gleichung.“ | iterative Lösung |
| A2g | 5,5 | k_a | „Berechnen Sie …“ mit Ersatzwert T_R.w = 8 °C | Wärmedurchgang |
| A2h | 3 | Fläche, Rohrzahl | „Berechnen Sie …“ mit Ersatzwerten | Auslegung |

Keine IG-Stelle. Die einzige globale Bilanz (A2d) ist stationär. A1c beginnt laut ML mit $\frac{dU}{dt} = \dot Q_r - \dot Q_{r+dr} + q\,dV$ und setzt dann den stationären Zustand.

### 1.5 K 2025-08 (01.08.2025, 60 P)

**Fragenteil**

| Teil | P | Inhalt | Operator im Wortlaut |
|---|---|---|---|
| F1 | 3 | Definition der drei Mechanismen | „Geben Sie jeweils eine kurze Definition … an. (jeweils 1 Punkt)“ |
| F2 | 3 | Temperaturprofile für verschiedene Randbedingungen | „Zeichnen Sie die resultierenden Temperaturprofile … (je 1P)“ |
| F3 | 3 | Reflexion, Absorption, Transmission | „Erläutern Sie graphisch … Benennen Sie alle Wärmeströme in Ihrer Skizze eindeutig.“ |
| F4 | 2 | freie und erzwungene Konvektion | „Erläutern Sie den Unterschied …“ |
| F5 | 3 | Profil bei vernachlässigbarem Widerstand in Bereich 1 | „Zeichnen Sie in die folgende Skizze das resultierende Temperaturprofil …, wenn auf der linken Seite (Bereich 1) der Transportwiderstand vernachlässigt werden kann.“ |
| F6 | 2 | keine optimale Isolationsdicke bei dünnwandigen Rohren | „Warum gibt es …?“ |
| F7 | 3 | Anforderungen an Wärmeübertrager | „Nennen Sie drei Anforderungen …!“ |
| F8 | 1 | Begründung der LMTD | „Warum ist es notwendig, …?“ |

**Aufgaben**

| Teil | P | Inhalt | Operator im Wortlaut | Art (eigene Einordnung) | |
|---|---|---|---|---|---|
| A1a | 6,5 | k des Rohrs | „Berechnen Sie den Wärmedurchgangskoeffizienten des Rohrs.“ | erzwungene Konvektion (k = α) | |
| A1b | 5,5 | reicht L = 2 m? | „Ist die Rohrlänge von L = 2 m ausreichend, damit …? Gehen Sie davon aus, dass **nur ein Rohr** in das Eisbad eingetaucht ist!“ mit Ersatzwert k = 2000 W/(m² K) | LMTD (alternativ differentielle Bilanz), Entscheidung | |
| A1c | 4 | Eismasse für 2 h | „Wie viel Eis ist notwendig um für zwei Stunden die Austrittstemperatur eines Wasserstroms von 5 kg/s auf konstante 38 °C zu halten? Beachten Sie die angegebene Schmelzenthalpie des Eis.“ mit „HINWEIS: Dieser Aufgabenteil ist unabhängig von Aufgabenteil a) und b) lösbar!“ | instationär global mit Schmelzen | **IG-P** |
| A2a | 3 | Verlust durch das Fundament | „Berechnen Sie den Wärmeverlust Q̇_λ, …“ | Wärmeleitung | |
| A2b | 1 | Massenstrom Stahl | „Berechnen Sie den Massenstrom an Stahl ṁ_S, …“ | | |
| A2c | 5 | gesamter Verluststrom | „Berechnen Sie den gesamten Wärmeverluststrom Q̇_V, …“ mit Ersatzwert | Konvektion, Strahlung, Leitung | |
| A2d | 5 | elektrische Leistung | „Berechnen Sie die elektrische Leistung des Ofens (P_el), damit …“ mit Ersatzwerten | stationär global mit Heizleistung | |
| A2e | 9 | notwendige Ofentemperatur | „Berechnen Sie mit Hilfe einer differentiellen Energiebilanz, welche stationäre Temperatur (T_O) im Inneren des Ofens herrschen muss.“ | stationär differentiell, FS 5.1, umgekehrte Frage | |
| A2f | 1 | Temperaturprofile über die Ofenlänge | „Zeichnen Sie die Temperaturprofile … in ein entsprechendes Diagramm. Machen Sie eindeutig kenntlich, welches Profil zu welcher Temperatur gehört!“ | Diagramm | |

### 1.6 Wo die Formel 5.1 der Formelsammlung vorkommt

FS 5.1: $\frac{dy}{dx} + ay = b$ mit $y = \frac{b}{a} + C\,e^{-ax}$. Die FS enthält sonst nur Kennzahlen, Nusselt-Korrelationen, charakteristische Längen und die DGL 5.2 bis 5.4. Energiebilanz, Wärmedurchgang, LMTD und Strahlungsgesetz stehen nicht darin.

| Fundstelle | Bilanztyp | DGL in der ML | Form 5.1 ausdrücklich? | P für „Umstellen“ | gesucht |
|---|---|---|---|---|---|
| K 2024-02, A2d | stationär, differentiell (Kühlwasser im Rohr) | $\frac{dT}{dx} + \frac{kA}{\dot m_{W,R} c_{p,W} L}\,T = \frac{kA}{\dot m_{W,R} c_{p,W} L}\,T_R$ | ja: „Allg Form: dy/dx + ay = b“, a, b und „b/a = T_R“ | 0,5 | $T(x = L)$ |
| K 2024-02, A2e | instationär, global (Reaktorinhalt) | $\frac{dT}{dt} + \frac{kA\,n}{m_G c_{p,G}}\,T = \frac{kA\,n}{m_G c_{p,G}}\,T_W$ | ja, gleiches Schema, „b/a = T_W“ | 0,5 | Zeit $t$ |
| K 2024-08, A2c | instationär, global (Bier) | direkt $T_B = T_K + C\,e^{-at}$ | nein, nur stillschweigend | keine eigene Zeile | $T_K$ |
| K 2025-08, A2e | stationär, differentiell (Stahlblech) | $\frac{dT_S}{dx} + a\,T_S = a\,T_O$ | ja: „und aus der Formelsammlung: T_s(x) = b/a + C exp(-ax)“ | 0,5 | $T_O$ |

Die beiden IG-P-Stellen (K 2024-08, A2d; K 2025-08, A1c) brauchen keine DGL in $T$. Die ML integriert direkt („Integrieren und Randbedingung“). Trennung der Variablen nutzt die ML auch für das Fourier-Gesetz (K 2025-08, A2a; K 2025-02, A2a).

### 1.7 Einordnung in die Übersicht des Lehrstuhls

- Die Übersicht ordnet Aufgaben aus Klausuren von 2012 bis 2022 zu. Sie nutzt ein älteres Schema (Bilanzen Teil I bis III alle unter „Tutorium 5“, Rippen und Wärmeübertrager unter „Tutorium 6“). Die aktuellen Dateien heißen Tutorium 5, 6, 7 (Bilanzen) und 8 (Wärmeübertrager und Verdampfung) (eigene Schlussfolgerung).
- Für die Bilanz-Tutorien nennt sie Titel wie Schaltschrank, Alukugel, Reaktor, Rom (Teil I), Nikolaus, Bremsscheibe, Metallplatte, Thermoskanne, Gesundheitsriegel (Teil II), Fondue, Rührkessel, Rohrreaktor, Chili-Topf, Waffelteig (Teil III). Aus den Titeln allein lässt sich der Bilanztyp nicht sicher ablesen (unsicher). Auffällig: Lebensmittel- und Alltagskontexte sind beim Lehrstuhl üblich.
- Drei dieser älteren Aufgaben stehen im Wortlaut in den aktuellen Tutorien 6 und 7 und enthalten IG-Teile (Abschnitt 3.11).
- Vorschlag zur Zuordnung der vier neuen Klausuren (eigene Einordnung, nur IG-nahe Teile):

| Klausurteil | passt zu |
|---|---|
| K 2024-02, A2e; K 2024-08, A2a und A2c | Tutorium 5 (instationär global) |
| K 2024-08, A2d; K 2025-08, A1c | Tutorium 5 als Variante oder Tutorium 8 (Phasenwechsel) |
| K 2024-08, A2b | Tutorium 2 und 3 (freie Konvektion, Wärmedurchgang) |
| K 2024-02, A2d; K 2025-08, A2e | Tutorium zu differentiellen Bilanzen (je nach neuer Aufteilung) |

---

## 2 Die instationären globalen Stellen im Detail

### 2.1 K 2024-02, A2e: Rührkessel abkühlen (4,75 von 18 P)

**Kontext.** A2 handelt von einem ideal durchmischten Rührkessel (D = 1 m, H = 5 m) mit exothermer Reaktion. Zehn innenliegende Rohre kühlen ihn auf konstant T_R = 95 °C (Einleitung A2, „Abbildung 1: Schematische Darstellung des Rührkessels“). Teile a bis d behandeln den stationären Betrieb. Teil e wechselt die Szene: „Nachdem die Reaktion abgeschlossen ist, soll der Inhalt des Rührkessels abgekühlt werden bevor das Gemisch abgelassen wird.“

**Gegeben (nur im Text, keine eigene Tabelle):** T_W = 5 °C, m_G = 5 t, c_p,G = 2,5 kJ/(kg K), k_a A = 500 W/K, Zieltemperatur T = 30 °C. Aus der Einleitung kommen n = 10 und die Anfangstemperatur T_R = 95 °C, die in e nicht wiederholt wird. Die Stoffdatentabelle (Wasser, Luft) braucht e nicht.

**Vorgegebene Annahmen**

- „Es wird ein hoher Massenstrom eingestellt, sodass die Kühlwassertemperatur im Folgenden als konstant angenommen werden kann.“
- „… Reaktionsgemisch, welches weiterhin ideal durchmischt wird.“
- „Die spezifische isobare Wärmekapazität des Gemisches sei …“ (Konjunktiv)

**Annahmen, die die Studierenden selbst treffen müssen (laut ML stillschweigend)**

- Anfangstemperatur gleich T_R (ML: „T(t = 0) = T_R“).
- Keine Reaktionswärme mehr, also keine Quelle.
- Keine Verluste über die Behälterwand an die Umgebung, obwohl A2a eine Umgebung mit T_U < T_R vorsieht. Die ML zählt nur die Rohre (eigene Einordnung).
- k_a A gilt je Rohr und wird mit n multipliziert (ML: „Q̇_ab = kA (T(t) - T_W) · n“). Der Text sagt das nicht ausdrücklich (unsicher, wie eine Lösung ohne n bewertet würde).
- Wärmekapazität von Rohren und Behälter vernachlässigt, geschlossenes System.

**Teilaufgabe im Wortlaut:** „Wie lange dauert es das Gemisch auf die Temperatur T = 30 °C abzukühlen?“ (4,75 P). Kein Operator, keine Methode, kein Formelzeichen für die gesuchte Zeit.

**Lösungsweg laut ML (Überschrift „Instationäre, globale Bilanz“)**

| Schritt (Bezeichnung der ML) | Inhalt | P |
|---|---|---|
| Bilanz | $\frac{dU}{dt} = -\dot Q_{ab}$ | 1,0 |
| innere Energie | $\frac{dU}{dt} = m_G\,c_{p,G}\,\frac{dT}{dt}$ | 0,5 |
| Wärmestrom (an alle Rohre) | $\dot Q_{ab} = kA\,(T(t) - T_W)\cdot n$ | 0,5 |
| Einsetzen | $m_G\,c_{p,G}\,\frac{dT}{dt} = -kA\,(T(t) - T_W)\cdot n$ | 0,5 |
| Methode | „Lösung der DGL mittels Formelzettel (oder Trennung der Variablen): Allg Form dy/dx + ay = b, T(t) = b/a + C · exp(-at)“ | 0 |
| Umstellen | $\frac{dT}{dt} + \frac{kA\,n}{m_G c_{p,G}}\,T = \frac{kA\,n}{m_G c_{p,G}}\,T_W$, dazu a, b und $\frac{b}{a} = T_W$ | 0,5 |
| Lösen | $T(t) = T_W + C\,e^{-at}$ | 0,5 |
| Anfangsbedingung | $T(t = 0) = T_R \Rightarrow C = T_R - T_W$ | 0,25 |
| Ergebnis | $T(t) = T_W + (T_R - T_W)\,\exp\left(-\frac{kA\,n}{m_G c_{p,G}}\,t\right)$ | 0,5 |
| Umstellen und Berechnen | $t = -\frac{m_G c_{p,G}}{kA\,n}\,\ln\frac{T(t) - T_W}{T_R - T_W} = 3202{,}33\,\mathrm{s} = 0{,}89\,\mathrm{h}$ | 0,5 |

**Prüfliste**

| Element | Befund |
|---|---|
| Bilanzraum | weder verlangt noch in der ML genannt oder gezeichnet |
| allgemeine Bilanz, Vereinfachung | ML beginnt direkt bei $\frac{dU}{dt} = -\dot Q_{ab}$; keine Begründung weggelassener Terme |
| Form der DGL | ausdrücklich in Form 5.1 gebracht (0,5 P) |
| Anfangsbedingung | ja, als „Anfangsbedingung“ bezeichnet (0,25 P); in A2d heißt die Bedingung bei x = 0 „Randbedingung“ |
| stationärer Endwert | nur als „b/a = T_W“ notiert, nicht gedeutet |
| gesuchte Größe, Einheiten | Zeit, angegeben in s und h |
| Plausibilität | keine |
| Formelsammlung | 5.1 („Formelzettel“), keine Nusselt-Korrelation |

**Nachrechnung:** t = 3202,33 s bestätigt. a = 4,0 · 10⁻⁴ 1/s, Zeitkonstante 2500 s ≈ 41,7 min, t/τ = 1,28 (eigene Nachrechnung). Die Zeitkonstante kommt in der ML nicht vor.

**Unstimmigkeiten der ML:** Sie schreibt $\dot m_G$ (mit Punkt) für die Masse, und in der letzten Zeile fehlt das k („A · n“). Das Deckblatt verbietet Formelsammlungen, die ML verweist trotzdem auf einen „Formelzettel“ (unsicher, ob einer beilag).

**Bezug zu A2d:** Die stationäre differentielle Bilanz in A2d (5,5 P) läuft nach demselben Schema (Bilanz, dazu Taylor-Entwicklung, Einsetzen, „Allg Form dy/dx + ay = b“, Umstellen, Lösen, Randbedingung, Ergebnis, Berechnen). Die Klausur stellt Zeit und Ort direkt nebeneinander.

### 2.2 K 2024-08, A2: Beer Battle 2024 (33 P; IG in c, IG-P in d, a und b vorbereitend)

**Kontext.** Eine Geschichte aus dem Lehrstuhlalltag: Beim „alljährlichen Bierbattle der Lehrstühle PVT, FVT und TDY“ soll Jungbier in zylindrischen Metallfässern von T_B,0 = 15 °C auf T_B,1 = 4 °C abgekühlt werden („Damit dabei ein süffiges Kaltgetränk entsteht, …“). Dafür steht ein variabel temperierbarer Kühlraum mit T_K bereit.

**Annahmen als Liste „Annahmen:“, im Konjunktiv**

- „Der Wärmetransport erfolge ausschließlich über Mantelfläche des zylindrischen Fasses“
- „Das Bier im Fass befinde sich in Ruhe“
- „Der Wärmetransport im Bier sei, abgesehen von Aufgabenteil a) (2), ideal (λ_B → ∞)“
- „Konstante Stoffdaten (siehe letzte Seite)“
- „Luft verhalte sich wie ein ideales Gas“

**Gegeben:** Tabelle „Stoffdaten“ (Bier: ρ_B, c_p,B, T_B,S, Δh_S; Luft: ρ_L, c_p,L, λ_L, η_L, Definition von ν_L) und Tabelle „Daten Bierfass“ (d_i = 0,4 m, s = 2 mm, h = 0,5 m, λ_F = 15 W/(m K)) auf der letzten Seite. Außer der Vorlage in a keine Abbildung.

**Teilaufgaben**

| Teil | Wortlaut | P | Rolle |
|---|---|---|---|
| a | „Zeichnen Sie für einen beliebigen Zeitpunkt während des Abkühlvorgangs qualitativ das Temperaturprofil vom Inneren des Fasses durch die Behälterwand bis zur Umgebung hin für die Fälle (1) und (2). Nutzen Sie dafür die folgende Vorlage:“ (1) λ_B → ∞, (2) λ_B ≠ ∞ | 3 (je 0,5 P pro richtigem Abschnitt) | prüft die Annahme „homogene Temperatur“ qualitativ |
| b | „Berechnen Sie den Wärmedurchgangskoeffizient k_a an der Außenseite des Metallfasses.“ Dazu: Wandtemperatur als Mittelwert, erste Abschätzung T_K = 0 °C, „Erinnerung: R_λ,Hohlzyl. = ln(r_a/r_i)/(λ_F 2π h)“ | 10 | liefert k_a für c und d |
| c | „Das Jungbier soll innerhalb von Δt_1 = 36 h von der Temperatur T_B,0 = 15 °C auf T_B,1 = 4 °C abgekühlt werden. Bestimmen Sie die dafür notwendige Kühlraumtemperatur T_K.“ „**Hinweis:** Sollten Sie Aufgabenteil b) nicht gelöst haben, rechnen Sie mit k_a = 3 W/(m² K) weiter. Machen Sie eindeutig kenntlich, welchen Wert Sie verwenden!“ | 10,5 | **IG**, umgekehrte Frage |
| Überleitung | „Ein unachtsamer Mitarbeiter hat nun die Kühlraumtemperatur auf T_K = -18 °C eingeregelt … Wie alle erfahrenen Braumeister wissen, wird ein Behälter dieser Art bei einem volumetrischen Anteil an festem Bier von φ = 50 % bersten. Wird das Beer Battle der Unachtsamkeit des Mitarbeiters zum Opfer fallen?“ | 0 | Szenenwechsel mit Leitfrage |
| d | „Berechnen Sie den volumetrischen Anteil an festem Bier φ zum Zeitpunkt Δt_2 = 100 h.“ | 9,5 | **IG-P** |

**a) laut ML:** Die Lösungsskizze zeigt für (1) eine waagerechte Linie im Bier, einen Abfall in der Wand und einen steilen Abfall in der Grenzschicht außen bis T_K, für (2) einen schon im Bier gekrümmten Verlauf. Das ist die einzige Stelle der vier Klausuren, die die Annahme „Temperatur im Behälter überall gleich“ ausdrücklich prüft, und zwar über eine Skizze.

**c) Annahmen.** Vorgegeben: λ_B → ∞, Wärmetransport nur über die Mantelfläche, konstante Stoffdaten, T_K konstant. Selbst zu treffen: Masse aus $m_B = \rho_B \pi r_i^2 h$ (Fass voll), Bezugsfläche $A_a = 2\pi (r_i + s) h$, k_a unabhängig von T_K (in b mit T_K = 0 °C berechnet, das Ergebnis liegt bei etwa -3 °C), Wärmekapazität der Stahlwand vernachlässigt.

**c) Lösungsweg laut ML**

| Schritt | Inhalt | P |
|---|---|---|
| Bilanz | $\frac{dU}{dt} = -\dot Q_{ab}$ | 1,0 |
| Einsetzen | $m_B\,c_{p,B}\,\frac{dT_B}{dt} = -k_a A_a\,(T_B - T_K)$ | 1,0 |
| allgemeine Lösung | $T_B = T_K + C\,e^{-at}$ | 0,5 |
| Anfangsbedingung | $T_B(t = 0) = T_{B,0}$ | 1,0 |
| Konstante | $C = T_{B,0} - T_K$ | 1,0 |
| nach T_K umstellen | $T_K = \frac{T_B - T_{B,0}\,e^{-at}}{1 - e^{-at}}$ | 1,0 |
| Masse, Fläche | $m_B = \rho_B \pi r_i^2 h$, $A_a = 2\pi (r_i + s) h$ | 1,0 |
| Koeffizient | $a = \frac{k_a A_a}{m_B c_{p,B}} = \frac{2 k_a (r_i + s)}{\rho_B r_i^2 c_{p,B}}$ | 2,0 |
| Nebenbedingung | $T_B(t = 36\,\mathrm{h}) = T_{B,1}$ | 1,0 |
| Ergebnis | $T_K \approx -3{,}110\,°\mathrm{C}$ („mit eigener Lösung b)“ und „mit Kontrolllösung b)“) | 1,0 |

**Prüfliste**

| Element | Befund |
|---|---|
| Bilanzraum | nicht verlangt, nicht genannt |
| Form der DGL | nicht ausdrücklich in Form 5.1; die Lösung steht direkt da, a wird erst später bestimmt |
| Anfangsbedingung | als „Anfangsbedingung“ benannt, die Endbedingung als „Nebenbedingung“ |
| stationärer Endwert | T_K ist der Endwert, wird aber nicht so genannt |
| gesuchte Größe, Einheiten | Umgebungstemperatur; Zeit in h gegeben, Rechnung in s; Ergebnis in °C |
| Plausibilität | keine |
| Formelsammlung | 5.1 stillschweigend; in b Korrelation freie Konvektion am senkrechten Zylinder, f(Pr), Gr mit β = 1/T |

**Nachrechnung:** Mit k_a = 3 W/(m² K) ergibt sich T_K = -3,11 °C (bestätigt). Mit dem Ergebnis aus b (k_a = 2,9804 W/(m² K)) ergibt sich -3,18 °C; die ML nennt auch dafür -3,110 °C (vermutlich Übertragungsfehler, unsicher). Zeitkonstante etwa 38,5 h, t/τ ≈ 0,93 (eigene Nachrechnung). Der rote Kontrollwert im PDF (-3,11 °C) passt zum Ersatzwert.

**d) Annahmen.** Im Text: Das Bier „habe nun die Temperatur T_B,2 = T_B,S und beginne zu erstarren“, Kühlraum -18 °C. Selbst zu treffen: Temperatur bleibt beim Erstarren konstant, kA unverändert (Widerstand der Eisschicht vernachlässigt), gleiche Dichte fest und flüssig.

**d) Lösungsweg laut ML**

| Schritt | Inhalt | P |
|---|---|---|
| Bilanz | $\frac{dU}{dt} = -\dot Q_{ab}$ | 0,5 |
| latente Wärme | $\frac{dU}{dt} = \frac{dm_{fl}}{dt}\,\Delta h_S = -kA\,(T_{B,S} - T_K)$ | 2,0 |
| Masse über Volumen | $m_{fl} = \rho_B V_{B,fl}$ | 0,5 |
| | $\rho_B\,\frac{dV_{B,fl}}{dt}\,\Delta h_S = -kA\,(T_{B,S} - T_K)$ | 0,5 |
| Trennen und integrieren | $\int dV = -\frac{kA\,(T_{B,S} - T_K)}{\rho_B \Delta h_S}\int dt$ | 2,0 |
| | $V_1 - V_0 = -\frac{kA\,(T_{B,S} - T_K)}{\rho_B \Delta h_S}\,\Delta t$ | 1,0 |
| Definition | $\varphi = \frac{V_0 - V_1}{V_F}\cdot 100\,\%$ | 1,0 |
| Formel | $\varphi = \frac{kA\,(T_{B,S} - T_K)\,\Delta t_2}{\rho_B \Delta h_S \pi r_a^2 h}\cdot 100\,\%$ | 1,0 |
| Zahl | 45,59 % (Kontrolllösung) bzw. 45,29 % (eigene Lösung) | 1,0 |

Die Leitfrage („Wird das Beer Battle … zum Opfer fallen?“) beantwortet die ML nicht ausdrücklich und vergibt dafür keinen Punkt. Aus φ < 50 % folgt: Das Fass birst nicht (eigene Folgerung).

**Unstimmigkeiten der ML (eigene Nachrechnung):** 45,59 % ergibt sich mit k_a = 3 und $V = \pi r_i^2 h$, nicht mit dem $r_a$ der Formel (dann 44,69 %). Die Zeile „mit eigener Lösung b)“ nennt k_a = 3,4913; der Wert 45,29 % passt aber zu k_a = 2,9804.

**Aufbau der ganzen Aufgabe:** a (Modellannahme, qualitativ, 3 P), b (k_a, 10 P), c (IG, umgekehrt, 10,5 P), Überleitung, d (IG-P, 9,5 P). 30 der 33 P drehen sich um denselben Abkühlvorgang, die Aufgabe macht 55 % der Klausur aus.

### 2.3 K 2025-08, A1c: Eisspeicher (4 von 16 P; IG-P)

**Kontext.** Ein Eisspeicher besteht aus einem Rohr in einem „rechteckigen, adiabaten Behälter“ mit Eis. Wasser tritt mit 50 °C ein und soll mit mindestens 38 °C austreten. a fragt nach k, b nach der nötigen Rohrlänge. c wechselt die Szene: anderer Wasserstrom (5 kg/s), feste Dauer (2 h).

**Vorgegeben:** „Während des Schmelzvorgangs kann davon ausgegangen werden, dass das gesamte Eisbad isotherm ist.“ (Einleitung); adiabater Behälter; Austritt „auf konstante 38 °C“; „Beachten Sie die angegebene Schmelzenthalpie des Eis.“; „HINWEIS: Dieser Aufgabenteil ist unabhängig von Aufgabenteil a) und b) lösbar!“

**Selbst zu treffen:** Das Eis ist schon auf Schmelztemperatur (c_p,Eis steht in der Tabelle, wird aber nicht gebraucht), die gesamte vom Wasser abgegebene Wärme schmilzt Eis.

**Teilaufgabe im Wortlaut:** „Wie viel Eis ist notwendig um für zwei Stunden die Austrittstemperatur eines Wasserstroms von 5 kg/s auf konstante 38 °C zu halten?“ (4 P)

**Lösungsweg laut ML**

| Schritt | Inhalt | P |
|---|---|---|
| Wärmestrom | $\dot Q = \dot m c_p \Delta T = 252\,000\,\mathrm{W}$ | 0,5 |
| „Bilanzierung“ | $\frac{dU}{dt} = \dot Q$ | 0,5 |
| | $\frac{d(\Delta h_{schm}\,m_{Eis})}{dt} = \dot Q$ | 0,5 |
| | $\Delta h_{schm}\,\frac{dm_{Eis}}{dt} = \dot Q$ | 0,5 |
| | $dm_{Eis} = \frac{\dot Q}{\Delta h_{schm}}\,dt$ | 0,5 |
| „Integrieren und Randbedingung“ | $m_{Eis} = \frac{\dot Q}{\Delta h_{schm}}\,(t_1 - t_0)$ | 1,0 |
| Zahl | $m_{Eis} = 5440{,}48\,\mathrm{kg}$ | 0,5 |

Instationär und global, aber ohne $T(t)$ und ohne Formel 5.1. Die Integrationsgrenze in der Zeit heißt hier „Randbedingung“. Zeit in h, Rechnung in s. Ergebnis bestätigt (eigene Nachrechnung).

### 2.4 Verwandte Stellen (gleiche Bausteine, aber nicht instationär global)

| Fundstelle | Was | Bezug zur IG-Stelle |
|---|---|---|
| K 2024-02, A2d (6,25 P) | stationäre differentielle Bilanz des Kühlwassers; „Zeichnen Sie den differentiellen Bilanzraum mit allen ein- und austretenden Strömen auf“ (0,75 P); ML-Schema wie A2e | gleiche Mathematik im Ort |
| K 2025-08, A2e (9 P) | stationäre differentielle Bilanz des Stahlblechs; gesucht die nötige Ofentemperatur $T_O = \frac{T_{s,aus} - T_{s,ein}\,e^{-aL_O}}{1 - e^{-aL_O}}$ | gleiche Formelstruktur wie $T_K$ in K 2024-08, A2c |
| K 2025-08, A2d (5 P) | „Bilanz für gesamten Ofen“: $\frac{dU_O}{dt} = 0 = \dot H_{S,ein} - \dot H_{S,aus} - \dot Q_V + P_{el}$ (3 P für diese Zeile) | globale Bilanz mit Heizleistung als Quelle, stationär |
| K 2025-02, A2d (2 P) | „globale Energiebilanz für die Rohrwand“, symbolisch, „Bitte setzen Sie keine Werte ein!“ | globale Bilanz, stationär |
| K 2025-02, A1c (5 P) | $\frac{dU}{dt} = \dot Q_r - \dot Q_{r+dr} + q\,dV$, dann stationär | Bilanz beginnt bei dU/dt; Quelle q |
| K 2025-08, F5 (3 P) | Profil, wenn in Bereich 1 der Transportwiderstand vernachlässigbar ist | gleiche Idee wie λ_B → ∞ (flaches Profil) |
| K 2024-02, F1 (4 P) | ML: Wärme ist „Energie, die für eine Temperatur- oder Phasenänderung eines Systems zugeführt werden muss bzw. dabei frei wird“, Einheit J | Wärme als Prozessgröße |

### 2.5 Querschnitt der vier Stellen

| Merkmal | K 2024-02, A2e | K 2024-08, A2c | K 2024-08, A2d | K 2025-08, A1c |
|---|---|---|---|---|
| Punkte (Anteil an der Aufgabe) | 4,75 von 18 | 10,5 von 33 | 9,5 von 33 | 4 von 16 |
| Position | letzter Teil | vorletzter Teil | letzter Teil | letzter Teil |
| Szenenwechsel | ja („Nachdem die Reaktion abgeschlossen ist“) | nein (Abkühlen ist das Thema) | ja („Ein unachtsamer Mitarbeiter hat nun …“) | ja (neuer Wasserstrom, 2 h) |
| Operator | Fragesatz „Wie lange dauert es …?“ | „Bestimmen Sie …“ | „Berechnen Sie …“ | Fragesatz „Wie viel Eis ist notwendig …?“ |
| Methode genannt | nein | nein | nein | nein (nur „Beachten Sie die … Schmelzenthalpie“) |
| Herkunft von kA | vorgegeben (500 W/K je Rohr, mal n) | aus b (Ersatzwert 3 W/(m² K)), m und A aus der Geometrie | wie c | nicht nötig (Wärmestrom aus Enthalpiestrom) |
| Temperaturverlauf | exponentiell (5.1 ausdrücklich) | exponentiell (5.1 stillschweigend) | konstant (Erstarren) | konstant (Schmelzen) |
| Anfangsbedingung | aus dem Kontext (T_R) | gegeben (T_B,0) | gegeben (T_B,2 = T_B,S) | entfällt |
| gesucht | Zeit | Umgebungstemperatur | Anteil fest nach gegebener Zeit | Masse für gegebene Zeit |
| Endwert, τ, Plausibilität | nur „b/a = T_W“ | nein | nein | nein |
| Wärmequelle | nein | nein | nein | nein |
| geschätzte Bearbeitungszeit (P je Minute der Klausur) | etwa 9,5 min (0,5 P/min) | etwa 10,5 min | etwa 9,5 min | etwa 4 min |

---

## 3 Muster über alle Klausuren

### 3.1 Bogen einer großen Aufgabe

| Aufgabe | Abfolge der Teile (eigene Einordnung) |
|---|---|
| K 2024-02, A1 Solarkollektor | Wärmestrom, Strahlungswärmestrom, Anteil |
| K 2024-02, A2 Rührkessel | Skizze, α_i, k_a, differentielle Bilanz $T(x)$, **IG** (Zeit) |
| K 2024-08, A1 Rohrbündel-WÜ | Wärmestrom und Austrittstemperatur, Fläche, Rohrzahl, Länge, konstruktiver Vorschlag |
| K 2024-08, A2 Beer Battle | Skizze (Modellannahme), k_a, **IG** (T_K), **IG-P** (φ) |
| K 2025-02, A1 Bilanzierung | Skizze, Bilanzraum, Bilanz herleiten, Randbedingungen, lösen |
| K 2025-02, A2 Klimaanlage | Wärmestrom, Skizze, α_i, α_a aus Bilanz, α_a aus Korrelation, Wandtemperatur (iterativ), k_a, Fläche und Rohrzahl |
| K 2025-08, A1 Wärmespeicher | k, reicht die Länge?, **IG-P** (Eismasse) |
| K 2025-08, A2 Ofen | Leitungsverlust, Massenstrom, Gesamtverlust, P_el (globale Bilanz), T_O (differentielle Bilanz), Diagramm |

Was sich wiederholt:

- **Transportgröße vor Bilanz.** α oder k kommt vor der Bilanz (K 2024-02, A2b, c vor d, e; K 2024-08, A2b vor c; K 2025-08, A1a vor b; K 2025-02, A2c bis g vor h).
- **Skizze am Anfang** (K 2024-02, A2a; K 2024-08, A2a; K 2025-02, A1a und A2b) oder am Ende (K 2025-08, A2f).
- **Bilanzteil oft am punktstärksten.** In 4 von 8 Aufgaben trägt der Bilanzteil die meisten Punkte (K 2024-02, A2d, 6,25 P; K 2024-08, A2c, 10,5 P; K 2025-02, A1c, 5 P; K 2025-08, A2e, 9 P).
- **IG am Schluss.** Alle vier IG- und IG-P-Stellen sind letzter oder vorletzter Teil.

### 3.2 Operatoren

Hauptoperator je Teilaufgabe der Rechenaufgaben (37 Teilaufgaben):

| Operator | Anzahl | Fundstellen | davon IG oder IG-P |
|---|---|---|---|
| „Berechnen Sie …“ | 15 | K 2024-02 A2c, A2d; K 2024-08 A1a, A1b, A2b, A2d; K 2025-02 A2c, A2g, A2h; K 2025-08 A1a, A2a bis A2e | K 2024-08 A2d |
| Fragesatz („Welcher …?“, „Wie lange …?“, „Wie viel …?“, „Ist … ausreichend?“) | 8 | K 2024-02 A1a bis c, A2e; K 2024-08 A1c; K 2025-02 A2a; K 2025-08 A1b, A1c | K 2024-02 A2e; K 2025-08 A1c |
| „Zeichnen Sie …“ / „Skizzieren Sie …“ | 6 | K 2024-02 A2a; K 2024-08 A2a; K 2025-02 A1a, A1b, A2b; K 2025-08 A2f | |
| „Bestimmen Sie …“ | 3 | K 2024-02 A2b; K 2024-08 A2c; K 2025-02 A1e | K 2024-08 A2c |
| „Leiten Sie … her“ | 3 | K 2025-02 A1c, A2d, A2e | |
| „Stellen Sie … auf (und lösen Sie …)“ | 1 | K 2025-02 A2f (dazu K 2024-02 A2d, Unterpunkt 2) | |
| „Geben Sie … an“ | 1 | K 2025-02 A1d | |

- **Rahmenanweisungen** ergänzen den Hauptoperator, fordern aber nichts Neues: „Nutzen Sie dafür die folgende Vorlage“, „Beschriften Sie Ihre Skizze“, „kennzeichnen Sie die ein- und austretenden Wärmeströme“, „Machen Sie eindeutig kenntlich, …“, „Verwenden Sie …“, „Nehmen Sie … an“.
- **Nie verwendet** (Textsuche in allen vier Klausuren, 0 Treffer): „Begründen“, „Zeigen Sie“, „Vergleichen“, „Diskutieren“, „Vereinfachen“, „Beurteilen“, „Prüfen“, „Schätzen“. Auch „instationär“, „Anfangsbedingung“, „Zeitkonstante“ und „Endwert“ stehen in keiner Aufgabenstellung.
- **Fragenteil:** „Erläutern Sie“ (8), „Nennen Sie“ (4), „Geben Sie … an“ (3), „Warum …?“ (3), „Zeichnen Sie“ (3), „Erklären Sie“ (1).
- **Methode genannt?** Bei differentiellen und stationären Teilen oft: „Stellen Sie anschließend die axiale, differentielle Wärmebilanz auf“ (K 2024-02, A2d), „mithilfe einer globalen Energiebilanz“ (K 2025-02, A2d), „mit Hilfe einer differentiellen Energiebilanz“ (K 2025-08, A2e), „für den stationären Zustand“ (K 2025-02, A1a, A1c, A1e, A2b). Bei allen vier IG- und IG-P-Stellen nie.

### 3.3 Anteile von Skizze, Herleitung, Rechnung und verbaler Antwort

Rechenaufgaben, Punkte je Typ (eigene Einordnung je Teilaufgabe):

| Klausur | Skizze | symbolische Herleitung ohne Zahl | Rechnung mit Zahlenergebnis | verbale Antwort |
|---|---|---|---|---|
| K 2024-02 (22 P) | 2,25 (A2a; A2d Unterpunkt 1) | 0 | 19,75 | 0 |
| K 2024-08 (44 P) | 3 (A2a) | 0 | 40,5 | 0,5 (A1c) |
| K 2025-02 (45,5 P) | 6,5 (A1a, A1b, A2b) | 17 (A1c, A1d, A1e, A2d, A2e) | 22 | 0 |
| K 2025-08 (40 P) | 1 (A2f) | 0 | 38,5 | 0,5 (A1b, Schlusssatz „Rohr ist zu lang …“) |
| **Summe (151,5 P)** | **12,75 (8 %)** | **17 (11 %)** | **120,75 (80 %)** | **1 (unter 1 %)** |

Die „Rechnungen“ enthalten selbst Bilanzen und Umformungen, die in der ML die meisten Punkte bringen (Abschnitt 3.10). Der Fragenteil (60,5 von 212 P, 29 %) trägt das verbale Wissen. Keine der 22 Fragen behandelt instationäre Vorgänge, Biot-Zahl oder Zeitkonstanten. Am nächsten kommen K 2025-08, F5 (vernachlässigbarer Widerstand, flaches Profil) und K 2024-02, F1 (Wärme als Energie für eine Temperaturänderung).

Einzelpunkte je Teilaufgabe: 0,5 bis 10,5 P, Mittelwert 4,1 P, Median 3,5 P (37 Teilaufgaben, eigene Auswertung). IG-Stellen liegen mit 4,75 und 10,5 P über dem Median.

### 3.4 Weitergabe von Zwischenergebnissen

| Fundstelle | Mittel | Wortlaut | Ersatzwert gegenüber richtigem Ergebnis |
|---|---|---|---|
| K 2024-02, A2c | vorgegebene Werte | „Nehmen Sie für den inneren Wärmeübergangskoeffizienten … α_i = 6000 W/(m² K) und für den äußeren … α_a = 3000 W/(m² K) an.“ | α_i aus b: 6986,959 |
| K 2024-02, A2d und A2e | vorgegebener Wert | „Verwenden Sie k_a A = 500 W/K.“ | kA aus c: 555,059 W/K |
| K 2024-08, A1a | Ersatzwert | „Hinweis: Sollten sie diesen Aufgabenteil nicht lösen können, rechnen Sie mit Q̇ = 235 kW und T_FW,aus = 28 °C weiter.“ | 221,2 kW; 32,55 °C |
| K 2024-08, A2c | Ersatzwert | „Hinweis: Sollten Sie Aufgabenteil b) nicht gelöst haben, rechnen Sie mit k_a = 3 W/(m² K) weiter. Machen Sie eindeutig kenntlich, welchen Wert Sie verwenden!“ | 2,9804 |
| K 2025-02, A1e | Zielgleichung als Hinweis | „Hinweis: Die stationäre Wärmeleitungsgleichung in Zylinderkoordinaten lautet: …“ | entkoppelt c und e |
| K 2025-02, A2g | Ersatzwert | „Hinweis: Falls Sie T_R.w nicht berechnet haben, nehmen Sie T_R.w = 8 °C an. Machen Sie eindeutig kenntlich, …!“ | 5,0004 °C |
| K 2025-02, A2h | Ersatzwerte | „Hinweis: Sollten Sie Aufgabenteile a) bis g) nicht gelöst haben, rechnen Sie mit Q̇_K = 10 kW und k_a = 5 W/(m² K) weiter. …“ | 11,5 kW; 3,988 |
| K 2025-08, A1b | Ersatzwert | „HINWEIS: Falls Sie Aufgabenteil a) nicht gelöst haben, rechnen Sie mit … k = 2000 W/(m² K) weiter. …“ | 3285,5 |
| K 2025-08, A1c | Unabhängigkeit | „HINWEIS: Dieser Aufgabenteil ist unabhängig von Aufgabenteil a) und b) lösbar!“ | |
| K 2025-08, A2c | Ersatzwert | „HINWEIS: Falls Sie den Aufgabenteil a nicht gelöst haben, nehmen Sie Q̇_λ = 5700 W an. …“ | 6720 W |
| K 2025-08, A2d | Ersatzwerte | „HINWEIS: Falls Sie die Aufgabenteile b) und c) nicht berechnet haben, nehmen Sie ṁ_S = 2 kg/s und Q̇_V = 60000 W an. …“ | 1,264 kg/s; 118 625,61 W |

- Seit K 2024-08 ist der Ersatzwert-Hinweis Standard (7 Hinweise in 3 Klausuren, 6 davon mit „Machen Sie eindeutig kenntlich, welchen Wert Sie verwenden!“). K 2024-02 entkoppelt nur über „Nehmen Sie … an“ und „Verwenden Sie …“.
- Ersatzwerte sind runde Zahlen und weichen fast immer deutlich vom richtigen Ergebnis ab (knapp 1 % bis rund 60 %). Deutung: So erkennt die Korrektur, welcher Wert benutzt wurde (unsicher).
- Die ML wertet Folgefehler: „Mit eigener Lösung b) … Mit Kontrolllösung b) …“ (K 2024-08, A2c und A2d).
- Neue Anfangszustände nach einem Szenenwechsel werden **vorgegeben**, nicht aus einem früheren Teil berechnet (K 2024-08 vor d: „Das flüssige Bier habe nun die Temperatur T_B,2 = T_B,S“; K 2024-02, A2e: T_R aus dem stationären Betrieb).

### 3.5 Wie Annahmen formuliert werden

| Form | Beispiele im Wortlaut |
|---|---|
| Liste „Annahmen:“ im Konjunktiv | K 2024-08, A2: „erfolge“, „befinde sich“, „sei … ideal (λ_B → ∞)“, „verhalte sich wie ein ideales Gas“ |
| „kann … angenommen werden“, „kann davon ausgegangen werden“ | K 2024-02, A2e (Kühlwassertemperatur konstant); K 2024-02, A2 („Die Stoffdaten … können als konstant angenommen werden“); K 2024-08, A2b (Wandtemperatur); K 2025-08, A1 (Eisbad isotherm); K 2025-08, A2 („Es kann angenommen werden, dass die Temperatur im Inneren des Ofens konstant ist.“) |
| Aufforderung | K 2024-02, A2a („Nehmen Sie an, dass …“); K 2025-08, A1b („Gehen Sie davon aus, dass **nur ein Rohr** …!“) |
| „vernachlässigbar“ | K 2024-08, A1 („Rohrwanddicke ist vernachlässigbar“); K 2025-08, A1 („die Wandstärke ist vernachlässigbar“); K 2025-08, A2e („Der Temperaturgradient … kann vernachlässigt werden“) |
| Konjunktiv bei Werten | K 2024-02, A2e („c_p,G … sei …“); K 2024-08 vor d („habe nun die Temperatur …“) |
| Ordnung der Temperaturen | K 2024-02, A2a („Es soll gelten T_w < T_U < T_R“) |

In keiner Rechenaufgabe sollen die Studierenden Annahmen nennen oder begründen. Fragen nach Annahmen gibt es nur im Fragenteil, und dort als Wissensfrage (Nusselt'sche Wasserhauttheorie: K 2024-08, F6; K 2025-02, F6; je 5 P). Weitere Annahmen bleiben unausgesprochen und stecken nur in der ML (Beispiele in 2.1 und 2.2).

### 3.6 Skizzen und Diagramme

| Fundstelle | Gegenstand | Vorlage | Beschriftungspflicht |
|---|---|---|---|
| K 2024-02, A2a (1,5 P) | radialer Temperaturverlauf | nein | „Beschriften Sie Ihre Skizze.“ |
| K 2024-02, A2d Unterpunkt 1 (0,75 P) | differentieller Bilanzraum | nein | „mit allen ein- und austretenden Strömen“ |
| K 2024-08, A2a (3 P) | Profil Bier, Wand, Luft für zwei Fälle | ja | implizit über Abschnitte (je 0,5 P) |
| K 2025-02, A1a (1 P) | Profil Zylinder mit Quelle | ja | |
| K 2025-02, A1b (2,5 P) | differentielles Volumenelement | nein | „kennzeichnen Sie die ein- und austretenden Wärmeströme“ |
| K 2025-02, A2b (3 P) | Profil Rohr bis Umgebung | ja | ML: 0,5 P für Achsenbeschriftung |
| K 2025-08, A2f (1 P) | Profile über die Ofenlänge | nein | „Machen Sie eindeutig kenntlich, welches Profil zu welcher Temperatur gehört!“ |

Dazu Skizzen im Fragenteil (K 2024-02, F2; K 2024-08, F4; K 2025-02, F4; K 2025-08, F2, F3, F5), meist mit „Skizzenvorlage“. **Alle Skizzen zeigen Verläufe im Ort** ($T(r)$, $T(x)$). Ein Diagramm $T(t)$ wird nie verlangt. Einen Bilanzraum zeichnen lassen die vier Klausuren nur bei differentiellen Bilanzen.

### 3.7 Qualitative Fragen

- **In den Rechenaufgaben** nur: ein konstruktiver Vorschlag (K 2024-08, A1c, 0,5 P), eine Entscheidung aus einer Rechnung (K 2025-08, A1b, 0,5 P für den Schlusssatz), eine Leitfrage ohne eigene Punkte (K 2024-08 vor d). Dazu die Skizzen.
- **Im Fragenteil** die verbalen Fragen (Erläutern, Nennen, Warum). Sie wiederholen sich stark: Definition der drei Mechanismen (3 Klausuren), Kirchhoff (2), Nusselt'sche Wasserhauttheorie (2), Reflexion, Absorption, Transmission (2), freie und erzwungene Konvektion (2), LMTD (2).
- „Begründen“, „Vergleichen“, „Diskutieren“ kommen nirgends vor (3.2).

### 3.8 Endwerte, Zeitkonstanten, Zeitpunkte, Wärmequellen

| Element | Befund | Belege |
|---|---|---|
| Zeitdauer oder Zeitpunkt | ja, in allen vier Stellen | Abkühlzeit (K 2024-02, A2e); Dauer gegeben, Temperatur gesucht (K 2024-08, A2c); Zustand nach 100 h (A2d); Eismasse für 2 h (K 2025-08, A1c) |
| stationärer Endwert | nie gefragt | nur „b/a = T_W“ (ML K 2024-02, A2e) und „b/a = T_R“ (ML A2d), ohne Deutung |
| Zeitkonstante | nie, weder in Aufgabe noch ML | Textsuche „Zeitkonst“: 0 Treffer |
| Wärmequelle | nur in stationären Bilanzen | volumetrische Quelle q (K 2025-02, A1); P_el (K 2025-08, A2d). Die exotherme Reaktion in K 2024-02, A2 ist nur Kontext |
| Aufheizen oder Abkühlen | alle Stellen mit $T(t)$ sind Abkühlvorgänge | K 2024-02, A2e; K 2024-08, A2c |

### 3.9 Sprache und Formalia

- **Titel:** „Aufgabe N: Stichwort (X Punkte)“ mit griffigem Stichwort (Rührkessel, Beer Battle 2024, Klimaanlage, Wärmespeicher). Punktangabe uneinheitlich: „(18 P)“, „(33 Punkte)“, „(4P)“.
- **Punkte** stehen in der Tabelle auf Seite 2 (je Teil a, b, …) und im Aufgabentitel, nicht hinter den Teilaufgaben. Ausnahme: Fragen in K 2025-08 („(jeweils 1 Punkt)“, „(je 1P)“).
- **Einleitung** als kurze Geschichte, teils mit Humor (K 2024-08, A2: „süffiges Kaltgetränk“, „Wie alle erfahrenen Braumeister wissen, …“; K 2025-02, A2: „Ein wohlhabender Kunde … Schloss … Diamantrohren“).
- **Gegebenes:** Tabelle „Stoffdaten“ mit einer Spalte je Stoff, teils „Gegeben:“-Liste (K 2024-08, A1; K 2025-02, A2), Abbildungen „Abbildung 1: …“ (K 2024-02, A2). Tabellen enthalten auch nicht benötigte Werte (K 2024-02, A2: Luftdaten in keiner ML-Zeile; K 2025-08, A1: c_p,Eis, λ_Eis, ρ_Eis in keiner ML-Zeile).
- **Hinweise:** „**Hinweis:**“, „**HINWEIS:**“ (K 2025-08), „**Hinweis 1/2:**“ (K 2025-02), „**Erinnerung:**“ mit Formel (K 2024-08, A2b), „Beachten Sie …“ (K 2024-08, A1b; K 2025-02, A2d; K 2025-08, A1c), oft mit Ausrufezeichen.
- **Formeln außerhalb der FS werden im Text erinnert** (R_λ des Hohlzylinders, LMTD, Wärmeleitungsgleichung in Zylinderkoordinaten). Energiebilanz, $dU = m c_p dT$ und $\dot Q = kA\,\Delta T$ werden nie vorgegeben.
- **Formelzeichen:** gesuchte Größe meist mit Zeichen genannt („… Kühlraumtemperatur T_K“, „… P_el“, „… φ“). $T$ steht für °C- und K-Werte, ein $\vartheta$ gibt es in den vier Klausuren nicht. Indizes groß mit Komma (T_B,0, c_p,G, T_W,ein) oder Punkt (T_R.w, c_p.s).
- **Zahlen:** Dezimalkomma; in K 2025-02 stehen auch im Aufgabentext Dezimalpunkte (u_w = 0.3 m/s, ρ_L = 1.204), in K 2025-08 nur in den roten Ergebnissen und der ML. Viele Nachkommastellen in Ergebnissen (3202,33 s; 2,9804 W/(m² K); 45,59 %). Zeiten in h gegeben, Ergebnisse in s und h.
- **Gliederung:** a), b), c) …; Unterpunkte 1), 2) (K 2024-02, A2d); Fälle (1), (2) (K 2024-08, A2a); „Aufgabenstellung:“ als Zwischenüberschrift (K 2024-02, A2).

### 3.10 Bewertung in der Musterlösung

| Stelle | P | P für die Bilanzzeile | P vor dem ersten Zahlenwert | P für Zahlen |
|---|---|---|---|---|
| K 2024-02, A2e | 4,75 | 1,0 | 4,25 | 0,5 (mit dem Umstellen nach t) |
| K 2024-08, A2c | 10,5 | 1,0 | 9,5 | 1,0 |
| K 2024-08, A2d | 9,5 | 0,5 (dazu 2,0 für die latente Wärme) | 8,5 | 1,0 |
| K 2025-08, A1c | 4 | 0,5 | 3,0 | 1,0 |

- Typische Schrittgröße 0,25 bis 1 P, einzelne Schritte bis 2 P (Koeffizient a in K 2024-08, A2c) oder 3 P (Bilanzzeile in K 2025-08, A2d).
- Zahlenwerte bekommen teils eigene Punkte („0,5 P + 0,5 Zahlenwert“, K 2024-08, A2b).
- Seit 2025 ausdrücklich: „Bitte setzen Sie keine Werte ein!“ (K 2025-02, A2d, A2e, bis zum Lösen auch A2f) und „Setzen Sie Zahlenwerte bitte erst zum Schluss der Rechnung ein!“ (K 2025-08, Deckblatt).

### 3.11 Gegenprobe mit älteren Klausuraufgaben (vor 2024) in den Tutorien 6 und 7

Diese Aufgaben stammen aus der Zeit vor Prof. Riese und stehen im Wortlaut in den aktuellen Tutorien. Punkte sind dort nicht angegeben. Sie zählen hier nur als Gegenprobe.

| Herkunft | Aufgabe | IG-Teil | Wortlaut | Besonderheit |
|---|---|---|---|---|
| Klausur 2017-08-09 (TUT 6, Aufgabe 1) | Nikolaus im Schneesturm | e | „Werden die Elfen ihn retten können, bevor er erfriert?“ | Wärmeproduktion 115,15 W als Quelle; ML: $\frac{dT}{dt} + aT = b$, $\frac{b}{a} = 267{,}465\,\mathrm{K} \neq T_u$; Teil d vorher stationär („Welche Wärme muss der Körper … produzieren …?“); Annahme „Wärmeleitfähigkeit … unendlich groß …, wodurch der Körper als isotherm angesehen werden kann“ |
| Klausur 2019-07-24 (TUT 6, Aufgabe 3) | Thermoskanne | b, c | b: „Zeichnen Sie den Bilanzraum in Abbildung 1 ein und stellen Sie die instationäre Energiebilanz für das System auf. … Lösen Sie die Differentialgleichung für die Startbedingung T(t = 0s) = 95 °C.“ c: „Erfüllt unsere Thermoskanne diese Anforderung?“ | a vorher: k_i; Annahme „ideal durchmischt“; c rechnet T(6 h) vorwärts gegen eine Norm |
| Klausur 2020 (TUT 7, Aufgabe 1; dort 2020-04-08, in der Übersicht 2020-08-04, vermutlich dieselbe Klausur, unsicher) | Spannungsarmglühen | d, e | d: „Geben Sie die Funktion T_m(t) … an, unter der Annahme, dass T_m(t) ortsunabhängig … gilt.“ e: „Welche Temperatur muss die Umgebungsluft T_u haben, damit das Werkstück über 24h schonend auf T_1 = 300K abgekühlt wird …?“ | konstanter Wärmestrom q̇ als Zusatzterm ($\frac{b}{a} = T_u - \frac{\dot q}{\alpha}$); e ist dieselbe umgekehrte Frage wie K 2024-08, A2c |

**Was die Gegenprobe bestätigt:** erst k, dann Bilanz (Thermoskanne, Nikolaus); Entscheidungsfrage aus dem Ergebnis (Nikolaus, Thermoskanne); umgekehrte Frage nach der Umgebungstemperatur (Spannungsarmglühen); Form $\frac{dT}{dt} + aT = b$ in der ML.
**Was sie ergänzt:** Wärmequellen und Endwerte ungleich der Umgebungstemperatur kamen früher in IG-Teilen vor (Nikolaus, Spannungsarmglühen). Einmal wird der Bilanzraum für eine globale Bilanz verlangt und der Bilanztyp genannt (Thermoskanne). Die aktuellen Tutorien 6 und 7 bestehen überwiegend aus solchen Klausuraufgaben im Originalwortlaut mit angehängten Ergebnissen.

### 3.12 Prinzipien (Zusammenfassung mit Belegen)

1. **Zwei Ebenen: Fragen und Rechnen.** Ein Fragenteil mit kurzen Theoriefragen (1 bis 5 P je Frage, 27 bis 33 % der Klausur) und zwei Rechenaufgaben (4 bis 33 P). Belege: Punktetabellen aller vier Klausuren.
2. **Eine Rechenaufgabe, ein Gegenstand, eine Geschichte.** Ein Apparat oder eine Alltagssituation trägt alle Teilaufgaben. Belege: Rührkessel (K 2024-02, A2), Beer Battle (K 2024-08, A2), Klimaanlage (K 2025-02, A2), Ofen (K 2025-08, A2).
3. **Vom Qualitativen über die Transportgröße zur Bilanz.** Skizze, dann α oder k, dann Bilanz, dann Betriebs- oder Auslegungsgröße. Belege: K 2024-02, A2a bis e; K 2024-08, A2a bis d; K 2025-08, A1a bis c.
4. **Die IG-Stelle kommt spät und oft mit Szenenwechsel.** Belege: K 2024-02, A2e („Nachdem die Reaktion abgeschlossen ist, …“); K 2024-08 vor d („Ein unachtsamer Mitarbeiter hat nun …“); K 2025-08, A1c (neuer Wasserstrom, 2 h).
5. **Bei IG-Stellen wird die Methode nicht genannt.** Die Teilaufgabe fragt nach der Zielgröße. Belege: K 2024-02, A2e; K 2024-08, A2c, A2d; K 2025-08, A1c. Bei differentiellen und stationären Teilen wird die Methode dagegen oft genannt (K 2024-02, A2d; K 2025-02, A2d; K 2025-08, A2e).
6. **Ein inhaltlicher Auftrag je Teilaufgabe.** Mehrschrittige Herleitungen werden in eigene Teilaufgaben zerlegt. Belege: K 2025-02, A1b bis e (Bilanzraum, Bilanz, Randbedingungen, Lösung); K 2024-02, A2d Unterpunkte 1) und 2). Häufigster Operator: „Berechnen Sie“ (15 von 37).
7. **Gesucht ist eine Betriebs- oder Auslegungsgröße, nicht T(t).** Der Verlauf ist Zwischenschritt. Belege: Abkühlzeit (K 2024-02, A2e), notwendige Kühlraumtemperatur (K 2024-08, A2c), Erstarrungsanteil (A2d), Eismasse (K 2025-08, A1c).
8. **Lösung über FS 5.1, Trennung der Variablen als Alternative.** Belege: ML K 2024-02, A2e („mittels Formelzettel (oder Trennung der Variablen)“, Umstellen 0,5 P); ML K 2024-02, A2d; ML K 2025-08, A2e; stillschweigend ML K 2024-08, A2c.
9. **Gleiche Mathematik für Zeit und Ort.** Belege: K 2024-02, A2d und A2e direkt nacheinander; umgekehrte Frage zeitlich (K 2024-08, A2c) und örtlich (K 2025-08, A2e) mit derselben Formelstruktur.
10. **Annahmen werden vorgegeben, nicht erfragt.** Liste „Annahmen:“ im Konjunktiv oder eingebettet („kann … angenommen werden“). Belege: K 2024-08, A2; K 2024-02, A2e; K 2025-08, A1, A2.
11. **Teilaufgaben sind entkoppelt.** Ersatzwerte mit „Machen Sie eindeutig kenntlich, welchen Wert Sie verwenden!“, vorgegebene Werte, Unabhängigkeitshinweise, Zielgleichung als Hinweis. Belege: Tabelle 3.4.
12. **Formeln außerhalb der FS werden erinnert, Bilanzgrundlagen nicht.** Belege: „Erinnerung: R_λ,Hohlzyl.“ (K 2024-08, A2b); LMTD (K 2024-08, A1b); Wärmeleitungsgleichung (K 2025-02, A1e). Keine Klausur gibt $\frac{dU}{dt} = m c_p \frac{dT}{dt}$ vor.
13. **Qualitatives über Skizzen, nicht über Text.** Skizzen 8 % der Aufgabenpunkte, verbale Antworten unter 1 %. Skizzen mit Vorlage und Beschriftungspflicht, nur Verläufe im Ort. Belege: Tabellen 3.3 und 3.6.
14. **Der Weg zählt.** 75 bis 90 % der Punkte für Bilanz und symbolische Lösung, Folgefehler werden gewertet, Zahlen zum Schluss. Belege: Tabelle 3.10; „Mit eigener Lösung b)“ (K 2024-08); Deckblatt K 2025-08.
15. **Kein Endwert, keine Zeitkonstante, keine Plausibilität, keine Quelle in IG-Stellen.** Belege: Tabelle 3.8; Quellen nur stationär (K 2025-02, A1; K 2025-08, A2d).
16. **Alltags- und Lehrstuhlkontexte sind üblich.** Belege: Beer Battle (K 2024-08), ältere Aufgaben Nikolaus, Thermoskanne, Fondue, Chili-Topf, Waffelteig (Übersicht; TUT 6).

---

## 4 Was eine Tutoriumsaufgabe zu „instationär global“ üben sollte

### 4.1 Typisch gefragt, also üben

| Nr. | Element | Belege | Folgerung für das Tutorium |
|---|---|---|---|
| T1 | Bilanz ohne Methodenhinweis aufstellen, $\frac{dU}{dt} = -\dot Q_{ab}$ mit richtigem Vorzeichen | K 2024-02, A2e (1,0 P); K 2024-08, A2c (1,0 P), A2d (0,5 P); K 2025-08, A1c (0,5 P) | mindestens eine Teilaufgabe im Klausurwortlaut, ohne „instationär“ und ohne „Bilanz“ |
| T2 | $dU = m\,c_p\,dT$, Masse und Fläche aus Geometrie und Dichte | K 2024-08, A2c (1,0 P für m und A, 2,0 P für a) | Masse und Fläche selbst bestimmen lassen |
| T3 | $\dot Q = kA\,(T - T_\infty)$, auch für n gleiche Elemente | K 2024-02, A2e (mal n) | |
| T4 | Umstellen auf $\frac{dT}{dt} + aT = b$, a und b benennen | K 2024-02, A2e (0,5 P); analog A2d und K 2025-08, A2e | FS 5.1 als Hauptweg |
| T5 | allgemeine Lösung, Anfangsbedingung, Konstante C | K 2024-02, A2e (0,5 und 0,25 P); K 2024-08, A2c (1,0 und 1,0 P) | Begriff „Anfangsbedingung“ verwenden |
| T6 | nach der Zeit umstellen (Logarithmus) | K 2024-02, A2e | Frage „Wie lange dauert es …?“ |
| T7 | nach einer Temperatur umstellen, mit Endbedingung | K 2024-08, A2c (10,5 P); gleiche Struktur K 2025-08, A2e; älter Spannungsarmglühen e | eine umgekehrte Frage |
| T8 | Einheiten: Zeit in h gegeben, in s rechnen | K 2024-02, A2e; K 2024-08, A2c (36 h), A2d (100 h); K 2025-08, A1c (2 h) | |
| T9 | k oder kA vorher aus Korrelation und Widerständen, mit Ersatzwert | K 2024-08, A2b vor c; K 2024-02, A2b und c (Kette gezeigt, Werte entkoppelt) | kurz oder in einem späteren Tutorium |
| T10 | Annahme „homogen“ qualitativ über eine Profilskizze | K 2024-08, A2a (3 P); K 2025-08, F5 (3 P) | Skizze mit Vorlage |
| T11 | Phasenwechsel bei konstanter Temperatur: $\Delta h\,\frac{dm}{dt} = \pm \dot Q$ | K 2024-08, A2d (9,5 P); K 2025-08, A1c (4 P) | als Variante |
| T12 | Entscheidung aus dem Ergebnis | K 2025-08, A1b; Leitfrage K 2024-08 vor d; älter Nikolaus e, Thermoskanne c | |
| T13 | symbolisch rechnen, Zahlen zum Schluss | K 2025-08, Deckblatt; K 2025-02, A2d bis f | |

### 4.2 Praktisch nie gefragt (in den vier Klausuren)

| Element | Befund | Anmerkung |
|---|---|---|
| Zeitkonstante τ | in keiner Aufgabe und keiner ML | |
| stationärer Endwert als eigene Frage | nie; nur „b/a = T_W“ in ML K 2024-02, A2e | im alten TUT 5, Aufgabe 1 c3, ausdrücklich gefragt; Nikolaus 2017: b/a ungleich T_u |
| Biot-Zahl, Kriterium für „homogen“ | nie; nur λ_B → ∞ als Annahme und als Skizze | |
| Wärmequelle in einer instationären Bilanz | nie; nur stationär (K 2025-02, A1; K 2025-08, A2d) | ältere Klausuren: Nikolaus e, Spannungsarmglühen d; altes TUT 5, Aufgabe 1 c |
| offenes System mit Enthalpieströmen, instationär | nie | altes TUT 5, Aufgabe 1 a bis c |
| Aufheizvorgang mit $T(t)$ | nie | |
| $T$ zu gegebener Zeit als reine Vorwärtsrechnung | nie als Endfrage | älter: Thermoskanne c |
| kA aus Messwerten | nie | |
| Mischungstemperatur | nie | |
| Wärmekapazität der Behälterwand | nie, stillschweigend vernachlässigt | |
| mehrstufiger Ablauf mit berechneter neuer Anfangsbedingung | nie; neue Anfangszustände werden vorgegeben | |
| Diagramm $T(t)$ | nie; Skizzen zeigen Verläufe im Ort | |
| Bilanzraum für eine globale Bilanz zeichnen | nie | älter: Thermoskanne b |
| „Begründen“, „Zeigen“, „Vergleichen“, „Diskutieren“, „Vereinfachen“ | 0 Treffer | |
| Modellkritik, Messunsicherheit, Plausibilität | nie | |
| Strahlung oder Verdunstung als Teil von kA | nie | |

„Nie in den vier Klausuren“ heißt nicht „nie beim Lehrstuhl“: Mehreres davon steht im alten Tutorium 5 oder in älteren Klausuren.

---

## 5 Vergleich mit dem Entwurf der Kaffee-Aufgabe

### 5.1 Teil für Teil

| Teil | Aufträge im Wortlaut | Klausur-Entsprechung | Einordnung |
|---|---|---|---|
| Frage 1 (Vorab) | „Notieren Sie Ihre Vermutung mit einem Satz Begründung, bevor Sie rechnen.“ | keine; nächste Verwandte: Leitfrage „Wird das Beer Battle … zum Opfer fallen?“ (K 2024-08, ohne Punkte, ohne Vermutung) | keine |
| a | „Bestimmen Sie mit einer Energiebilanz die Mischtemperatur ϑ_1,0 …“ | Operator typisch (K 2024-08, A2c); Mischen nie; verwandt mit stationären globalen Bilanzen „abgegeben gleich aufgenommen“ (K 2024-08, A1a, 4 P) | teilweise |
| b | „Zeichnen Sie den Bilanzraum … ein. Vereinfachen Sie die allgemeine Energiebilanz (Foliensatz 05, Folie 8) zur globalen instationären Bilanz … und begründen Sie, welche Terme entfallen. Lösen Sie sie durch Trennung der Variablen für T(t = 0 s) = T_0.“ | Kern von K 2024-02, A2e und K 2024-08, A2c; aber: Bilanzraum zeichnen nur bei differentiellen Bilanzen (K 2024-02, A2d; K 2025-02, A1b), „Vereinfachen“ und „begründen“ nie, Lösungsweg der ML ist FS 5.1 | Kern typisch, Form abweichend |
| c | „Bestimmen Sie kA aus der Messung in Tasse 2. Welche Annahme brauchen Sie, um diesen Wert auch für Tasse 1 zu verwenden, und ist sie plausibel?“ | Lösung nach einer Größe umstellen ist typisch (K 2024-08, A2c: T_K; K 2024-02, A2e: t); kA aus Messung nie; Annahmen erfragen nie | Rechnung typisch, Rest keine |
| d | „Berechnen Sie ϑ_1 und ϑ_2 nach 60 Minuten … Welches m c_p setzen Sie jeweils ein? Welche Tasse ist wärmer?“ | Vorwärtsrechnung nicht in den vier Klausuren (älter: Thermoskanne c); Entscheidungsfrage typisch (K 2025-08, A1b); zweistufiger Ablauf (mischen und abkühlen in verschiedener Reihenfolge) nie | teilweise |
| e | „Berechnen Sie die Wärme, die jede Tasse in 60 Minuten … abgibt. Zeigen Sie, dass Q_2 - Q_1 den Temperaturunterschied aus d) erklärt. Wo liegt der Denkfehler …?“ | Wärmemenge über eine Zeitspanne verwandt mit IG-P (K 2024-08, A2d; K 2025-08, A1c) und K 2024-02, F1; „Zeigen Sie“ und „Denkfehler“ nie | teilweise |
| f | „… Welche Tasse ist nach 60 Minuten wärmer? Sagen Sie es mit kurzer Begründung voraus, prüfen Sie dann mit den Gleichungen aus d) und erklären Sie das Ergebnis.“ | Szenenwechsel mit neuem Wert ist typisch (K 2024-08 vor d); Vorhersage und Erklärung nie | Rechnung wie d, Rest keine |
| g | „Passen Sie Bilanzraum und Bilanz aus b) an, bestimmen Sie kA neu und berechnen Sie ϑ_1 und ϑ_2 wie in d). Gilt die Aussage aus d) weiter?“ | Wärmekapazität der Behälterwand nie; Modellwechsel nur qualitativ in K 2024-08, A2a | keine |
| Hausaufgabe | „Entwerfen Sie mit Küchenmaterial einen Versuch …“ | keine | keine |
| Versuch | kA aus eigenen Messwerten, Abweichungen begründen | keine | keine |
| Grundlagenkasten | Bilanz, $dU = m c_p dT$, $\dot Q_{ab} = kA (T - T_u)$, Trennung der Variablen, Bi ≪ 1 | Klausuren geben nichts davon vor (Prinzip 12); FS enthält nur 5.1 | Gerüst, gut für den Einstieg |

### 5.2 Typische Klausurelemente, die im Entwurf fehlen

| Priorität | fehlendes Element | Belege | Kommentar |
|---|---|---|---|
| hoch | Frage nach einer **Zeitdauer** („Wie lange dauert es, bis …?“) | K 2024-02, A2e (4,75 P); älter Nikolaus e | der Entwurf fragt nie nach einer Zeit |
| hoch | Lösung über **FS 5.1** mit a, b und dem Begriff **Anfangsbedingung** | ML K 2024-02, A2e (Umstellen 0,5 P, Anfangsbedingung 0,25 P); altes TUT 5, c2 | der Entwurf schreibt Trennung der Variablen vor und nennt 5.1 nicht |
| mittel | **umgekehrte Frage nach einer Temperatur** | K 2024-08, A2c (10,5 P); K 2025-08, A2e (9 P); älter Spannungsarmglühen e | im Entwurf nur als mündliche Zusatzfrage (Milchtemperatur 47,0 °C) |
| mittel | **Profilskizze mit Vorlage** zur Annahme „homogen“ | K 2024-08, A2a (3 P); K 2025-08, F5 (3 P) | Bi ≪ 1 steht nur im Grundlagenkasten und in den Hinweisen für die TL (Hausaufgabe: Frage 3 der Sammlung) |
| mittel | eine Teilaufgabe **im Klausurwortlaut ohne Methodenhinweis** | Prinzip 5 | b nennt Bilanztyp, Folie und Lösungsverfahren |
| niedrig | **Phasenwechsel**-Variante | K 2024-08, A2d (9,5 P); K 2025-08, A1c (4 P) | ließe sich über die Verdunstung anbinden |
| niedrig | **Ersatzwert-Hinweis** mit „Machen Sie eindeutig kenntlich …“ | 7 Hinweise in 3 Klausuren | im Tutorium stehen die Ergebnisse ohnehin hinter den Teilen |
| niedrig | **k aus einer Korrelation** vor der Bilanz | K 2024-08, A2b (10 P) | das alte TUT 5 verzichtet bewusst darauf („sollen Werte, wie der Wärmeübergangskoeffizient, nicht berechnet werden“); TUT 6 übt es später (Nikolaus: α aus Korrelation, dann R_th, dann Bilanz; Thermoskanne: k_i aus Widerständen, dann Bilanz) |

### 5.3 Teile ohne Entsprechung in den Klausuren

Das ist nicht automatisch schlecht. Diese Teile dienen den Lernzielen des Entwurfs (Modell und Messung vergleichen, Energieerhaltung verstehen). Sie sollten aber bewusst als Tutoriumszusatz gelten.

| Teil | was fehlt in Klausuren | Kommentar |
|---|---|---|
| Frage 1 | Vorhersagefragen | trägt die Geschichte; als Leitfrage ähnlich K 2024-08 vor d |
| a | Mischungstemperatur | kurzer Einstieg, nutzt eine einfache globale Bilanz |
| c, zweiter Satz | Annahmen nennen und auf Plausibilität prüfen | Klausuren geben Annahmen vor |
| d | zweistufiger Ablauf mit berechneter neuer Anfangsbedingung | Klausuren geben neue Anfangszustände vor |
| e | „Zeigen Sie“, „Denkfehler“ | die Wärmemenge selbst ist klausurnah |
| f | vorhersagen, prüfen, erklären | die Rechnung wiederholt d mit neuem Wert |
| g | zweite Wärmekapazität (Becher) im Bilanzraum | Behälterwände kommen in Klausuren nie vor |
| Hausaufgabe, Versuch, Simulation | Versuchsplanung, Messunsicherheit, Modellkritik | rein didaktisch |

Mengenverhältnis: Klausurnah sind im Kern b, die Rechnung in c und die Rechnung mit Entscheidung in d. Frage 1, a, e, f, g, Hausaufgabe und Versuch haben keine oder nur teilweise eine Entsprechung.

### 5.4 Abweichungen bei Operatoren, Aufbau und Stil

| Merkmal | Klausuren | Entwurf | Belege |
|---|---|---|---|
| Aufträge je Teilaufgabe | ein inhaltlicher Auftrag, dazu Rahmenanweisungen | meist zwei bis vier inhaltliche Aufträge (21 Aufträge in 7 Teilen: b und f je vier, g vier) | 3.2; Entwurf a bis g |
| Operatoren | Berechnen, Bestimmen, Zeichnen, Leiten her, Stellen auf, Geben an, Fragesätze | dazu Vereinfachen, begründen, Zeigen, vorhersagen, prüfen, erklären, anpassen, entwerfen | 0 Treffer in den Klausuren |
| verbale Anteile | unter 1 % der Aufgabenpunkte | in Frage 1, b, c, e, f, g und Hausaufgabe | 3.3 |
| Methodenvorgabe bei IG | nie | b nennt Bilanztyp, Folie und Verfahren | Prinzip 5 |
| Lösungsverfahren | FS 5.1, Trennung als Alternative | nur Trennung der Variablen | ML K 2024-02, A2e |
| Bilanzraum bei globaler Bilanz | nicht verlangt (älter: Thermoskanne b) | verlangt in b und g | 3.6 |
| Skizzenauftrag | mit Beschriftungspflicht („kennzeichnen Sie die ein- und austretenden Wärmeströme“) | „Zeichnen Sie den Bilanzraum … ein“, ohne Wärmeströme | K 2025-02, A1b; K 2024-02, A2d |
| Annahmen | vorgegeben, Konjunktiv („sei“, „erfolge“) | vorgegeben, Indikativ („ist ideal durchmischt“); in c zusätzlich erfragt | 3.5 |
| Formelzeichen für °C | $T$ | $\vartheta$ für °C, $T$ für K | 3.9 |
| Hinweise | „Hinweis:“, „Erinnerung:“, Ersatzwerte | Grundlagenkasten, Folienverweise | 3.4, 3.9 |
| Ergebnisse hinter den Teilen | nur in der roten Übungsfassung; im Tutorium üblich (TUT 5, 6, 7) | ja, teils mit „Zuordnung selbst bestimmen“ | Lesehilfe; TUT 6, 7 |
| Punkte | in Tabelle und Titel | keine | für ein Tutorium nicht nötig |

Der Stil der aktuellen Lehrstuhl-Tutorien 6 und 7 ist Klausurstil mit angehängten Ergebnissen. Das alte Tutorium 5 ist stärker angeleitet (Leitfragen wie „Welche Ströme treten ein, welche Ströme treten aus?“). Der Entwurf liegt näher am alten Tutorium 5 und geht bei den Begründungsfragen deutlich darüber hinaus.

### 5.5 Konkrete Vorschläge

Kontrollwerte rechne ich mit dem Modell des Entwurfs (kA = 0,3402 W/K, eigene Nachrechnung). Die Wortlaute sind Vorschläge zum Weiterbearbeiten.

**V1 (hoch): Zeitfrage im Klausurwortlaut ergänzen.**
Beleg: K 2024-02, A2e („Wie lange dauert es …?“, 4,75 P); älter Nikolaus e.
Beispiel: „Sie trinken Ihren Kaffee, sobald er auf 60 °C abgekühlt ist. Wie lange dauert es, bis Tasse 1 diese Temperatur erreicht? Wie lange dauert es, wenn Sie die Milch erst unmittelbar vor dem Trinken zugeben?“
Kontrollwerte: Tasse 1 nach 10,9 min; mit später Milch 9,1 min (schwarzer Kaffee bis 68,0 °C, dann Milch). Einfachere Fassung: schwarzer Kaffee bis 60 °C nach 16,6 min.
Nutzen: Die Pointe steht schon in der Entwurfslösung („Wer den Kaffee möglichst bald bei Trinktemperatur haben will, gießt die kalte Milch spät dazu“), bisher nur als Impuls.

**V2 (hoch): FS 5.1 als Hauptweg, Trennung der Variablen als Alternative.**
Belege: ML K 2024-02, A2e („Lösung der DGL mittels Formelzettel (oder Trennung der Variablen): Allg Form dy/dx + ay = b“, Umstellen 0,5 P); altes TUT 5, c2 („Bringen Sie die Gleichung in die Form dT/dt + aT = b“).
Beispiel: „Bringen Sie die Bilanz in die Form dT/dt + aT = b, geben Sie a und b an und lösen Sie die DGL mit der Formelsammlung (5.1) für die Anfangsbedingung T(t = 0 s) = T_0.“
Im Grundlagenkasten 5.1 ergänzen. In der Lösung $\frac{b}{a} = T_u$ als stationären Endwert benennen (wie altes TUT 5, c3).

**V3 (hoch): Teil b aufteilen.**
Belege: K 2025-02, A1b bis e (je eine Teilaufgabe für Bilanzraum, Bilanz, Randbedingungen, Lösung); K 2024-02, A2d Unterpunkte 1) und 2).
Beispiel: b) „Zeichnen Sie den Bilanzraum um den Inhalt von Tasse 1 in Abb. 1 ein und kennzeichnen Sie die ein- und austretenden Wärmeströme. Stellen Sie die Energiebilanz für den Tasseninhalt auf.“ c) Form 5.1 und Lösung mit Anfangsbedingung wie in V2.
„Begründen Sie, welche Terme entfallen“ kann als Tutoriumszusatz bleiben; eine Klausur verlangt es nicht.

**V4 (mittel): eine umgekehrte Frage nach einer Temperatur.**
Belege: K 2024-08, A2c („Bestimmen Sie die dafür notwendige Kühlraumtemperatur“, 10,5 P); K 2025-08, A2e (9 P); älter Spannungsarmglühen e.
Naheliegend: die Zusatzfrage (1) der Entwurfslösung zur regulären Teilaufgabe machen, etwa in f: „Welche Temperatur muss die Milch mindestens haben, damit Tasse 2 nach 60 Minuten wärmer ist als Tasse 1?“ Kontrollwert 47,0 °C (steht schon in der Lösung).
Näher am Original, aber weniger alltagsnah: „Welche Raumtemperatur wäre nötig, damit der schwarze Kaffee nach 60 min noch 40 °C hat?“ Kontrollwert 28,0 °C.

**V5 (mittel): Profilskizze mit Vorlage zur Annahme „homogen“.**
Belege: K 2024-08, A2a (3 P, Vorlage, Fälle (1) λ_B → ∞ und (2) λ_B ≠ ∞); K 2025-08, F5.
Beispiel: „Zeichnen Sie für einen beliebigen Zeitpunkt während des Abkühlens qualitativ das Temperaturprofil vom Inneren der Tasse durch die Tassenwand bis zur Umgebung für (1) ständig umgerührten Kaffee und (2) ruhenden Kaffee. Nutzen Sie dafür die folgende Vorlage.“
Nutzen: macht den Grundlagenkasten (homogen, Bi ≪ 1) prüfbar und bereitet g vor.

**V6 (optional): Tassenwärmer als Quelle, damit der Endwert nicht trivial ist.**
Belege: stationäre globale Bilanz mit Heizleistung (K 2025-08, A2d, 5 P); Quelle und stationärer Endwert im alten TUT 5, c und c3; älter Nikolaus d und e (Wärmeproduktion, b/a = 267,465 K).
Beispiel: „Welche Leistung braucht ein Tassenwärmer, um den Kaffee bei 60 °C zu halten?“ (13,6 W, steht als Impuls in der Lösung) oder „Ein Tassenwärmer gibt 10 W an den Kaffee ab. Welche Temperatur stellt sich nach langer Zeit ein?“ ($\frac{b}{a} = \vartheta_u + \frac{P}{kA} = 49{,}4\,°\mathrm{C}$).
Nutzen: Hier bringt die Form 5.1 wirklich etwas, weil b/a ungleich ϑ_u ist. Deckt zugleich Quellterm und stationären Endwert aus dem alten TUT 5 ab.

**V7 (optional): Verdunstung als Phasenwechsel.**
Belege: K 2025-08, A1c ($m_{Eis} = \dot Q\,\Delta t / \Delta h_S$, 4 P); K 2024-08, A2d (9,5 P).
Beispiel im geplanten Versuchsteil: „Nehmen Sie an, die Hälfte der in 60 min abgegebenen Wärme Q_2 geht in die Verdunstung (Δh_v = 2380 kJ/kg). Wie viel Kaffee verdunstet?“ Kontrollwert etwa 8 g (passt zu „höchstens rund 8 g“ in der Lösung).

**V8 (niedrig): einmal einen Ersatzwert-Hinweis im Klausurstil.**
Beleg: 7 Hinweise in K 2024-08, K 2025-02, K 2025-08.
Beispiel nach c: „Hinweis: Falls Sie c) nicht lösen konnten, rechnen Sie mit kA = 0,35 W/K weiter. Machen Sie eindeutig kenntlich, welchen Wert Sie verwenden!“

**V9 (niedrig): Stil angleichen.**
- Annahmen im Lehrstuhl-Konjunktiv („Der Tasseninhalt sei ideal durchmischt“) (K 2024-08, A2).
- Formelzeichen: Die Klausuren schreiben $T$ auch für °C-Werte und rechnen Differenzen direkt in °C (ML K 2024-02, A2e). Ob ϑ bleibt, hängt von der Formatvorlage ab.
- Skizzenaufträge mit Beschriftungspflicht (K 2025-02, A1b).
- Wo möglich ein Auftrag je Teilaufgabe (Prinzip 6).

**Reihenfolge, falls die Zeit im Tutorium knapp wird (aus Klausursicht):** b mit 5.1 und Anfangsbedingung, Zeitfrage (V1), c, d mit Entscheidung, umgekehrte Frage (V4), dann e, f, g.

### 5.6 Abgleich mit dem bisherigen Tutorium 5 (Aufgabe 1, instationär global)

Nur soweit es die Klausurnähe betrifft.

| Element | altes TUT 5, Aufgabe 1 | Klausuren 2024 und 2025 | Entwurf |
|---|---|---|---|
| Bilanz aufstellen | a1, b1, c1 | ja, ohne Auftrag (1,0 P) | b |
| Anfangsbedingung benennen | a3, b2: „Wie lautet die Randbedingung?“ | in der ML als „Anfangsbedingung“ | „für T(t = 0 s) = T_0“, ohne Begriff |
| Form dT/dt + aT = b | c2 ausdrücklich | ML K 2024-02, A2e ausdrücklich | fehlt |
| Vorzeichen des Wärmestroms | b1 ausdrücklich gefragt | in der ML | in der Lösung (typischer Fehler) |
| T nach fester Zeit | b3 | nein | d |
| Zeitdauer bis Zieltemperatur | nein | K 2024-02, A2e | fehlt |
| Umgebungstemperatur gesucht | nein | K 2024-08, A2c | fehlt (Zusatzfrage zur Milch ähnlich) |
| offenes System, Enthalpieströme | a, b, c | nein | nein |
| Quellterm | c (Reaktionswärme) | nur stationär | nur als Impuls (Tassenwärmer) |
| stationärer Endwert | c3 | nur „b/a“ in der ML | fehlt |
| α oder k berechnen | ausdrücklich nicht | K 2024-08, A2b | nein (kA aus Messung) |
| Verweis auf die FS | „Gl. Nr. 1.2 aus der Formelsammlung“ (ältere Nummerierung, unsicher) | ohne Nummer | keiner |

Wenn Vorzeichen, Form 5.1, Anfangsbedingung, Quellterm und Endwert aus dem alten Tutorium 5 nicht wegfallen sollen, decken V2, V3 und V6 sie ab. Offene Systeme mit Enthalpieströmen deckt der Entwurf weiterhin nicht ab; in den vier Klausuren kommen sie nur stationär vor (K 2025-08, A2d).
