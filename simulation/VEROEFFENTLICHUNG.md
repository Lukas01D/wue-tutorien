# Auftrag: Veröffentlichung der Kaffee-Simulation (Codex, Sites)

> Für Codex. **Startsatz der TL (gilt immer): „Veröffentliche die Kaffee-Simulation nach simulation/VEROEFFENTLICHUNG.md.“** Erst nach dem Merge des Pull Requests durch die TL. Neu gefasst von Claude am 28.12.2026: Es gibt nur noch diesen einen Auftrag. **Vier frühere Startsätze sind gesperrt (Abschnitt 6). Kommt einer davon noch einmal, nichts veröffentlichen und bei der TL nachfragen**, sonst geht eine alte Fassung online.

## 1 Quelle

| Punkt | Wert |
|:--|:--|
| Fassung | schlanke Seite mit den Korrekturen A-01 und A-02, den Bewegungen vom 28.12.2026, dem festen Kasten am Handy und den Fehlerbehebungen dazu (`simulation/AENDERUNG_2026-12-28.md`) |
| Commit | der Merge-Commit von **Pull Request #21** auf `main` (Zweig `claude/kaffee-simulation-v3-qw4zb2`); nie ein Arbeitszweig. Ist #21 noch nicht gemergt: abbrechen und der TL melden |
| Datei | **`simulation/minimal/Kaffee_Simulation_schlank.html`**, nicht `simulation/site/index.html` (alte Seite mit Fragen) |
| Fuß der Seite | „Stand 2026-12-28 · Version 2c4e56d837“ |
| Größe und SHA-256 | 188325 Bytes, `dfd224e0d33406c03a1ac295e21cad608b065c363fbbba2fc9afcb49327bfe4d` |

Vorher `git fetch origin main`, `git checkout main`, `git pull --ff-only origin main`, `git rev-parse HEAD` notieren. Dann prüfen: `python3 simulation/minimal/bauen_minimal.py --pruefen` gibt „gleich“ aus (Python 3 genügt), Fuß, Größe und SHA-256 stimmen mit der Tabelle. **Stimmt etwas nicht: abbrechen und der TL melden.** Genau diese eine Datei unverändert als `index.html` hochladen, ohne zusätzliche Skripte, Analyse- oder Zähldienste.

## 2 Adresse und Zugang (Regel R1 der TL, 09.11.2026: immer öffentlich, ohne private Zwischenstufe)

1. **Veröffentlichungen in wue-tutorien sind immer öffentlich** (Sites-Zugang `public`). Es gibt keine private Zwischenstufe und keine private Prüf-Site.
2. Hauptadresse: **`waermeuebertragung-kaffee`**. Eine neue Fassung wird dort als neue Version derselben Site veröffentlicht; die Adresse und der QR-Code (`simulation/qr/`, Blatt von Tutorium 5) bleiben gültig.
3. Die Adresse `waermeuebertragung-kaffee-pruefung` zeigt noch Fassung 3 vom 08.11.2026 (30 ml Milch, 60 min). Sie passt nicht mehr zum Blatt und ist weder zum Prüfen noch für Studierende gedacht. Nichts daran ändern, solange die TL nichts entscheidet.
4. Die Prüfung erfolgt nach der Veröffentlichung: Live-Abnahme durch Claude (Abschnitt 5) und Gerätetest durch die TL (`simulation/ABNAHME_IPHONE.md`). Ergibt sie einen Fehler, wird er behoben und neu veröffentlicht.

## 3 Baunachweis

`simulation/VEROEFFENTLICHUNG_NACHWEIS.md` auf einem eigenen Zweig ergänzen (neuer Abschnitt mit Datum und Sites-Version, Übersicht oben nachziehen, kein Pull Request): Merge-Commit, Bytes und SHA-256 der Datei im Repository und der ausgelieferten Datei, Antwortkopfzeilen, Zugang mit Beleg, Adresse, Sites-Version. **Die ausgelieferte Datei ist gleich der Datei im Repository bis auf die bekannte Einfügung von Cloudflare** vor `</body>` (Skript zur Bot-Erkennung, bisher 1 114 Bytes; Entscheidung L1 der TL: so lassen). Ist der Abruf aus der Codex-Umgebung gesperrt, das vermerken; den Abgleich macht dann Claude.

## 4 Meldung an die TL

Adresse, Sites-Version, Quelle und SHA-256 gleich dem Repository (ja oder nein), Zugang öffentlich, Zeitpunkt, Abweichungen oder „keine“.

## 5 Live-Abnahme (Claude, danach in `simulation/LIVE_ABNAHME.md`)

| Nr. | Prüfung | Erwartung |
|:--|:--|:--|
| 1 | Datei gleich dem Bau | ohne die Cloudflare-Einfügung bytegleich mit der Datei auf dem Merge-Commit; Fuß wie in Abschnitt 1 |
| 2 | Öffnen | Kasten „nach 45 min“: Tasse 1 43,01 °C, Tasse 2 36,31 °C, Temperaturdifferenz 6,69 K; Säulen 15,50 und 23,82 kJ, Q₂ − Q₁ 8,31 kJ |
| 3 | Regler | zehn Regler mit − und + und Zahlenfeld; Bänder „Tasse mit Deckel“ und „Blatt: Tasse speichert keine Wärme“; Tassenwärmer höchstens 14,5 W beim kA des Blatts |
| 4 | Teil g des Blatts | Milch 63,2 °C ins Zahlenfeld: 0,00 K; dazu Zugabe 20 min: 0,39 K |
| 5 | Abspielen | läuft bis 45 min, der Knopf füllt sich mit der Zeit; Anhalten hält Zeit und Füllung an; am Ende wieder „Abspielen“ |
| 6 | Standardwerte | ein einfacher Klick setzt alle zehn Regler zurück |
| 7 | Bewegungen | Marke im Band gleitet beim Wechsel des Bereichs ($kA$ 0,0997 W/K: „einfacher Thermobecher“); Strich im Sprachknopf rutscht zur anderen Sprache; mit „Bewegung reduzieren“ gleitet nichts und „Abspielen“ läuft in zehn Stufen |
| 8 | Englisch | Dezimalpunkt (43.01), englische Texte; nach dem Neuladen wieder Deutsch (die Seite speichert nichts) |
| 9 | Konsole und Netzwerk | keine Skriptfehler, keine Anfragen an fremde Server; genau eine Meldung der Inhaltssicherheitsrichtlinie (sie blockiert die Cloudflare-Einfügung) ist erwartet |
| 10 | Platz | 1366 × 768 und 1280 × 720 alle Regler ohne Bildlauf; 390 × 844 ohne waagerechtes Scrollen, der Kasten mit den Temperaturen bleibt beim Scrollen oben stehen |

Danach zieht Claude `simulation/LIESMICH.md` und `simulation/minimal/LIESMICH.md` nach (Sites-Version, Datum, Fuß), damit dort immer steht, was online ist.

## 6 Frühere Aufträge (alle erledigt, nicht mehr ausführen)

Gesperrte Startsätze: „Veröffentliche die Kaffee-Simulation **Fassung 3** nach …“, „Veröffentliche die Kaffee-Simulation **(100 ml, 45 min)** nach …“, „Veröffentliche die **schlanke** Kaffee-Simulation nach …“, „Veröffentliche die schlanke Kaffee-Simulation **(Nachbesserung)** nach …“. Nur diese vier. Der Satz von Fassung 2 (06.11.2026) lautete wie der heutige und gilt weiter, jetzt für die Fassung aus Abschnitt 1.

| Sites-Version | Datum | Fassung | Quelle | SHA-256 |
|:--|:--|:--|:--|:--|
| 1 | 06.11.2026 | Fassung 2 | Merge von PR #6 | `d37edd0c…f46d` |
| 2 | 08.11.2026 | Fassung 3 (30 ml, 60 min) | Merge von PR #8 | `95cff1f2…9702` |
| 3 | 10.11.2026 | Fassung 3 (100 ml, 45 min) | Merge von PR #13 | `e8ae197d…` |
| 4 | 12.11.2026, 00:47 | schlanke Seite | Merge von PR #15 | `df59a22e…7660` |
| 5 | 12.11.2026, 01:00 | schlanke Seite, Anordnung für niedrige Fenster | Merge von PR #16 | `5ffb4424…c034` |
