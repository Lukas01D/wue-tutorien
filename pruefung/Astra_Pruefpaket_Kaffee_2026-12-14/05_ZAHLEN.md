# Zahlen: geprüft, nicht nachrechnen

> Die Werte der Endfassung stammen aus dem Python-Modell der TL. Sie wurden in der Aufarbeitung des Simulationscodes (Dezember 2026) unabhängig aus den Formeln des Blatts nachgerechnet; frühere Fassungen haben sechs Prüfrollen und Codex geprüft. **Du rechnest sie nicht nach.** Brauchst du für eine Idee eine neue Zahl, rechne sie kurz mit den Formeln unten und kennzeichne sie als [ungeprüft].

## 1 Eingaben

| Größe | Wert |
|:--|:--|
| Kaffee | $V_K = 200$ ml, $\rho_K = 1000$ kg/m³, $c_{p,K} = 4{,}18$ kJ/(kg K), $\vartheta_{K,0} = 80$ °C; also $m_K = 0{,}200$ kg und $C_K = m_K c_{p,K} = 836$ J/K |
| Milch | $V_M = 100$ ml, $\rho_M = 1030$ kg/m³, $c_{p,M} = 3{,}94$ kJ/(kg K), $\vartheta_M = 5$ °C; also $m_M = 0{,}103$ kg und $C_M = 405{,}82$ J/K |
| Mischung | $C_G = C_K + C_M = 1241{,}82$ J/K |
| Umgebung | $\vartheta_u = 20$ °C |
| Messung | Tasse 2 hat nach 10 min noch 72 °C (vorläufig) |
| Übertragungen | erwärmte Milch $\vartheta_{M,h} = 70$ °C (g); Trinktemperatur $\vartheta_{Tr} = 50$ °C (h) |

## 2 Ergebnisse je Teil

| Teil | Ergebnis | typischer Fehler laut Selbstkontrolle |
|:--|:--|:--|
| a2 | $\vartheta_{1,0} = 55{,}49$ °C (Sprung 24,51 K) | 55,00 °C: nach Volumen statt nach $mc_p$ gewichtet |
| d | $kA = 0{,}1994$ W/K; Zeitkonstante $\tau = C/kA$: 69,9 min ohne Milch, 103,8 min mit Milch | 11,96 W/K: Zeit in Minuten |
| e1 | $\vartheta_1 = 43{,}01$ °C | 38,64 °C: in Tasse 1 nur mit $m_K c_{p,K}$ |
| e2 | $\vartheta_K(45\,\text{min}) = 51{,}51$ °C | |
| e3 | $\vartheta_2 = 36{,}31$ °C; Unterschied $\vartheta_1 - \vartheta_2 = 6{,}69$ K | |
| f1 | $Q_1 = 15{,}50$ kJ, $Q_2 = 23{,}82$ kJ | $Q_2 = 35{,}38$ kJ: Milch schon in der Wartezeit |
| f2 | $Q_2 - Q_1 = 8{,}31$ kJ $= C_G(\vartheta_1 - \vartheta_2)$ | |
| f3 (Lösung) | Wärmestrom zu Beginn: Tasse 1 7,08 W, Tasse 2 11,96 W | |
| g2 | $\vartheta_1 = 56{,}78$ °C, $\vartheta_2 = 57{,}55$ °C (jetzt ist Tasse 2 um 0,78 K wärmer) | 36,31 °C: erwärmte Milch vergessen |
| g3 | Kipppunkt $\vartheta_{M,g} = 63{,}2$ °C | |
| g4 (Lösung) | Der Unterschied setzt sich aus zwei Wirkungen zusammen: größere Wärmekapazität von Tasse 1 in der Wartezeit +4,97 K (spricht immer für „sofort“); Temperatur der Milch gegenüber dem Raum: kalte Milch +1,72 K, Milch mit 70 °C −5,75 K | |
| h1 | 17,4 min bis 50 °C | 72,0 min: mit $\vartheta_{K,0}$ statt $\vartheta_{1,0}$ |
| h3 | $\dot{Q}_W = 5{,}98$ W; nach 45 min 53,56 °C | |
| j (Lösung) | Wägung: etwa 10 g Wasser in 60 min (7 bis 12 g); $Q_V$ etwa 23 kJ (Schätzung) | |
| Experiment | Beispielwerte (Modell mit vorgewärmter Tasse): Tasse 1 von 59,7 auf 44,8 °C; Tasse 2 von 80,0 auf 51,5 °C, nach der Milch 38,9 °C; Unterschied etwa 5,9 K statt 6,69 K | |

## 3 Formeln für eigene Kurzrechnungen

| Zweck | Formel |
|:--|:--|
| Mischen | $\vartheta_{1,0} = \dfrac{C_K\,\vartheta_{K,0} + C_M\,\vartheta_M}{C_K + C_M}$ |
| Abkühlen | $T(t) = T_u + (T_0 - T_u)\,e^{-t/\tau}$ mit $\tau = C/kA$ |
| $kA$ aus der Messung | $kA = \dfrac{C_K}{t_m}\,\ln\dfrac{\vartheta_{K,0} - \vartheta_u}{\vartheta_m - \vartheta_u}$ mit $t_m = 600$ s |
| abgegebene Wärme | $Q = C\,(T_\text{Start} - T_\text{Ende})$ (ohne Wärmer) |
| Zusammenhang | $Q_2 - Q_1 = C_G\,(\vartheta_1 - \vartheta_2)$ |
| Tassenwärmer | $T(t) = T_\infty + (T_0 - T_\infty)\,e^{-t/\tau}$ mit $T_\infty = T_u + \dot{Q}_W/kA$ |
| Kipppunkt | $\vartheta_1 - \vartheta_2$ hängt linear von $\vartheta_M$ ab; zwei Punkte (5 °C und 70 °C) legen die Gerade fest |

Die Simulation rechnet mit demselben Modell; ihre Werte stimmen mit dem Blatt überein.
