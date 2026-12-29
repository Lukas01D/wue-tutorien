# Kaffee-Simulation: Kurzbeschreibung

- **Adresse:** <https://waermeuebertragung-kaffee.qarri196.chatgpt.site/> (öffentlich, Fassung 5 vom 12.11.2026). Auf dem Blatt als QR-Code nach Teil e.
- **Datei:** `Kaffee_Simulation_schlank.html` in diesem Ordner ist genau diese Seite als eine Datei. Sie läuft offline im Browser (Doppelklick), ohne Netz und ohne Speicher.
- **Was sie zeigt:** die Temperaturkurven beider Tassen über der Zeit (Tasse 1 mit Milch von Anfang an, Tasse 2 mit Milch zum gewählten Zeitpunkt), oben die Temperaturen beider Tassen und ihre Differenz $\vartheta_1 - \vartheta_2$ (zwei Nachkommastellen), daneben Säulen mit der Wärme, die jede Tasse bis zur Zeit $t$ an den Raum abgegeben hat. „Abspielen“ lässt die Zeit laufen.
- **Regler (zehn):** Zeit $t$ (1 bis 180 min), Zugabe in Tasse 2 nach $t_Z$ (höchstens $t$), Milchtemperatur (2 bis 95 °C in Schritten von 0,5 °C), Milchmenge (10 bis 200 ml), Kaffeetemperatur (60 bis 95 °C), Kaffeemenge (50 bis 400 ml), Raumtemperatur (10 bis 30 °C), Tassenwärmer (0 bis 35 W), $kA$ (0,01 bis 1 W/K, mit Alltagsvergleich) und Wärmekapazität der Tasse (0 bis 600 J/K, mit Alltagsvergleich). Jeder Regler hat ein Zahlenfeld. Deutsch und Englisch.
- **Standardwerte:** die Werte des Blatts (Knopf „Standardwerte“). Dann zeigt die Seite dieselben Ergebnisse wie die Rechnung.
- **Neu im Blatt vom 15.12.2026:** g4 und g5 schicken die Studierenden in die Simulation. g4: mit dem Regler der Milchtemperatur den Kipppunkt suchen (Differenz null bei $t = t_Z = 45$ min), dann eine Größe ändern und den neuen Kipppunkt suchen. g5: Milch auf den Kipppunkt (63,0 °C am Regler), $t = 45$ min, Zugabe nach 20 min: Tasse 2 ist dann 0,40 K kälter (mit dem Code der Seite nachgerechnet).
- **Satz auf dem Blatt dazu:** „Stimmt die Simulation mit Ihrer Rechnung überein, ist nur die Rechnung bestätigt, nicht das Modell. Das prüft nur das Experiment.“
- **Bilder:** `seite_1366.png` (Laptop), `seite_390.png` (Handy).
- **Code:** im Repository unter `simulation/minimal/`. Nicht Gegenstand dieses Pakets.
