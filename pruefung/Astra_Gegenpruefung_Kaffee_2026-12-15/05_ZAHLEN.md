# Zahlen: geprüft, nicht nachrechnen

> Alle Werte stammen aus dem Python-Modell der TL (`werte.py` mit dem unveränderten `kaffee_modell.py`). Die neuen Werte zu g4, g5 und h4 hat Claude am 15.12.2026 zweifach gerechnet (im Bauskript mit Gegenproben und in einem eigenen Skript) und die Simulationswerte mit dem Code der veröffentlichten Seite geprüft. **Du rechnest sie nicht nach.** Brauchst du für eine Idee eine neue Zahl, rechne kurz mit den Formeln in Abschnitt 4 und kennzeichne sie als [ungeprüft].

## 1 Eingaben

| Größe | Wert |
|:--|:--|
| Kaffee | $V_K = 200$ ml, $\rho_K = 1000$ kg/m³, $c_{p,K} = 4{,}18$ kJ/(kg K), $\vartheta_{K,0} = 80$ °C; $C_K = m_K c_{p,K} = 836$ J/K |
| Milch | $V_M = 100$ ml, $\rho_M = 1030$ kg/m³, $c_{p,M} = 3{,}94$ kJ/(kg K), $\vartheta_M = 5$ °C; $C_M = 405{,}82$ J/K |
| Mischung | $C_G = C_K + C_M = 1241{,}82$ J/K |
| Umgebung | $\vartheta_u = 20$ °C |
| Messung | Tasse 2 hat nach 10 min noch 72 °C (vorläufig) |
| Übertragungen | erwärmte Milch $\vartheta_{M,w} = 70$ °C (g); Trinktemperatur $\vartheta_{Tr} = 50$ °C (h) |

## 2 Ergebnisse a bis f, h1 bis h3 (unverändert)

| Teil | Ergebnis |
|:--|:--|
| a2 | $\vartheta_{1,0} = 55{,}49$ °C |
| d | $kA = 0{,}1994$ W/K; Zeitkonstante $\tau = C/kA$: 69,9 min ohne Milch, 103,8 min mit Milch |
| e | $\vartheta_1 = 43{,}01$ °C; schwarzer Kaffee nach 45 min 51,51 °C; $\vartheta_2 = 36{,}31$ °C; Unterschied 6,69 K |
| f | $Q_1 = 15{,}50$ kJ, $Q_2 = 23{,}82$ kJ, $Q_2 - Q_1 = 8{,}31$ kJ $= C_G (\vartheta_1 - \vartheta_2)$ |
| g2 | $\vartheta_1 = 56{,}78$ °C, $\vartheta_2 = 57{,}55$ °C (Tasse 2 um 0,78 K wärmer) |
| g3 | Kipppunkt 63,2 °C |
| h1 | 17,4 min bis 50 °C (ohne Wärmer) |
| h3 | $\dot{Q}_W = 5{,}98$ W; nach 45 min 53,56 °C |
| Experiment | Beispielwerte mit vorgewärmter Tasse: Unterschied etwa 5,9 K statt 6,69 K |

## 3 Neu: Kipppunkt und Zeitpunkt (g4, g5) und Endwert (h4)

**Kipppunkt als Mittelwert.** Der schwarze Kaffee fällt in 45 min von 80 auf 51,51 °C. Sein einfacher Mittelwert über die Wartezeit ist 64,2 °C. Mit dem Gewicht $e^{t/\tau_G}$ (spätere Minuten zählen mehr) ist der Mittelwert genau der Kipppunkt, 63,22 °C.

**Abhängigkeiten des Kipppunkts** (geschlossene Formel aus g3, festes $kA = 0{,}1994$ W/K):

| Änderung gegenüber dem Blatt | Kipppunkt |
|:--|:-:|
| Blatt | 63,2 °C |
| Wartezeit 5 / 15 / 30 min | 77,9 / 73,9 / 68,3 °C |
| Wartezeit 60 / 90 / 180 / 600 min | 58,7 / 50,8 / 35,1 / 20,4 °C |
| halbes $kA$ (wirkt wie halbe Wartezeit) | 71,0 °C |
| doppeltes $kA$ (wie doppelte Wartezeit) | 50,8 °C |
| Kaffee 90 / 70 °C | 70,4 / 56,0 °C |
| Kaffee 150 / 300 ml (gleiches $kA$) | 58,8 / 68,2 °C |
| Milch 50 / 150 / 200 ml | 63,0 / 63,4 / 63,5 °C |
| Raum 25 °C | 64,6 °C |
| Grenzfälle | Wartezeit gegen null: gegen 80 °C; sehr lang: gegen 20 °C |

**Zeitpunkt der Zugabe.** Temperatur nach 45 min, wenn die Milch nach $t_a$ in Tasse 2 kommt:

| $t_a$ in min | 0 | 5 | 10 | 15 | 20 | 23 | 25 | 30 | 35 | 40 | 45 |
|:--|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Milch 5 °C | 43,01 | 42,24 | 41,49 | 40,74 | 39,99 | 39,56 | 39,25 | 38,51 | 37,78 | 37,05 | 36,31 |
| Milch 20 °C | 46,18 | 45,58 | 44,99 | 44,41 | 43,85 | 43,52 | 43,29 | 42,76 | 42,23 | 41,72 | 41,21 |
| Milch 63,22 °C | 55,34 | 55,19 | 55,07 | 54,99 | 54,95 | 54,94 | 54,94 | 54,98 | 55,06 | 55,18 | 55,34 |
| Milch 70 °C | 56,78 | 56,69 | 56,65 | 56,65 | 56,69 | 56,73 | 56,77 | 56,90 | 57,07 | 57,29 | 57,55 |
| Milch 85 °C | 59,95 | 60,03 | 60,15 | 60,32 | 60,54 | 60,69 | 60,81 | 61,14 | 61,52 | 61,96 | 62,46 |

Regel (geprüft für viele Werte): Die Ableitung der Endtemperatur nach $t_a$ hat das Vorzeichen von $\vartheta_M - \vartheta_K(t_a)$. Bei Milch mit dem Kipppunkt ist $t_a \approx 22{,}9$ min der schlechteste Zeitpunkt (der schwarze Kaffee hat dann genau 63,22 °C). Bei 70 °C liegt der schlechteste Zeitpunkt bei etwa 13 min (dann hat der schwarze Kaffee 70 °C).

**Simulation** (mit dem Code der veröffentlichten Seite nachgerechnet): Milch 63,0 °C (Regler in Schritten von 0,5 °C), Zeit und Zugabe 45 min: Differenz 0,03 K. Zugabe nach 20 min: 0,40 K (Tasse 2 kälter). Halbes $kA$ mit Milch 71,0 °C: 0,00 K. 200 ml Milch mit 63,0 °C: 0,07 K.

**h4.** $T(t \to \infty) = T_u + \dot{Q}_W/kA = 50$ °C. Derselbe Wärmer unter einem Becher mit halbem $kA$ (0,0997 W/K): 80 °C; passend wäre der halbe Wärmestrom (2,99 W). Doppeltes $m c_p$ bei gleichem $kA$: Endwert gleich, Zeitkonstante 207,6 statt 103,8 min. Raum 15 °C: 45 °C.

## 4 Formeln für eigene Kurzrechnungen

| Zweck | Formel |
|:--|:--|
| Mischen | $\vartheta_{1,0} = \dfrac{C_K\,\vartheta_{K,0} + C_M\,\vartheta_M}{C_K + C_M}$ |
| Abkühlen | $T(t) = T_u + (T_0 - T_u)\,e^{-t/\tau}$ mit $\tau = C/kA$ |
| Zusammenhang | $Q_2 - Q_1 = C_G\,(\vartheta_1 - \vartheta_2)$ |
| Tassenwärmer | $T(t) = T_\infty + (T_0 - T_\infty)\,e^{-t/\tau}$ mit $T_\infty = T_u + \dot{Q}_W/kA$ |
| Kipppunkt | $\vartheta_{M,Kipp} = \vartheta_u + \dfrac{C_K (\vartheta_{K,0} - \vartheta_u)(e_1 - e_K)}{C_M (1 - e_1)}$ mit $e_1 = e^{-kA t/C_G}$, $e_K = e^{-kA t/C_K}$ |
| Zugabe nach $t_a$ | $\vartheta_K(t_a) = \vartheta_u + (\vartheta_{K,0} - \vartheta_u) e^{-kA t_a/C_K}$; Mischung $\vartheta_m = \dfrac{C_K \vartheta_K(t_a) + C_M \vartheta_M}{C_G}$; Ende $\vartheta_u + (\vartheta_m - \vartheta_u) e^{-kA (45\,\text{min} - t_a)/C_G}$ |

Die Simulation rechnet mit demselben Modell; ihre Werte stimmen mit dem Blatt überein.
