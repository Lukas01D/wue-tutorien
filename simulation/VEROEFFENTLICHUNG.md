# Veröffentlichung der Kaffee-Simulation (GitHub Pages)

> **Entscheidung V4 der TL (28.12.2026):** Die Seite wird über GitHub veröffentlicht, nicht mehr über ChatGPT Sites: „Dann braucht man auch keine KI-Zugänge.“ Neu gefasst von Claude am 28.12.2026. **Alle früheren Startsätze für Codex sind gesperrt**, auch „Veröffentliche die Kaffee-Simulation nach simulation/VEROEFFENTLICHUNG.md.“ (Abschnitt 6). Kommt einer davon noch einmal: nichts veröffentlichen und bei der TL nachfragen.

## 1 Was veröffentlicht wird

| Punkt | Wert |
|:--|:--|
| Adresse | **<https://lukas01d.github.io/kaffee-simulation/>** (der QR-Code in `simulation/qr/` enthält genau diese Adresse) |
| Ablage der Seite | eigenes öffentliches Repository `Lukas01D/kaffee-simulation`, Zweige `main` und `gh-pages` (immer gleicher Stand); darin nur `index.html`, `README.md` und `.nojekyll` |
| Datei | `simulation/minimal/Kaffee_Simulation_schlank.html` aus diesem Repository, unverändert als `index.html` |
| Fuß der Seite | „Stand 2026-12-28 · Version 97dfa904e0“ |
| Größe und SHA-256 | 189091 Bytes, `b83f33370981e028d98330d3f88033e154dbce7c7be47204b3bf546fefa835b1` |

**Warum ein eigenes Repository?** `wue-tutorien` enthält Lösungen, Hinweise für die TL und Material des Lehrstuhls. Eine Adresse `lukas01d.github.io/wue-tutorien/` würde Studierende mit einem Klick dorthin führen. Außerdem gibt es GitHub Pages im kostenlosen Tarif nur für öffentliche Repositorys ([GitHub Docs](https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site)): Mit dem eigenen Repository kann `wue-tutorien` privat werden, ohne dass die Seite verschwindet. In `README.md` und in den Commits der Seite steht deshalb kein Hinweis auf `wue-tutorien`.

## 2 Regeln

1. Immer öffentlich, ohne private Zwischenstufe (Regel R1 der TL, 09.11.2026).
2. Der Name des Repositorys `kaffee-simulation` bleibt für immer gleich, sonst zeigt der gedruckte QR-Code ins Leere. Nicht umbenennen, nicht löschen, nicht privat stellen.
3. `index.html` wird nie im Seiten-Repository von Hand geändert. Geändert wird hier (`simulation/minimal/src/`), gebaut, getestet, dann kopiert.
4. Veröffentlicht wird nur, was die TL freigegeben hat.

## 3 Eine neue Fassung veröffentlichen

Mit Claude Code: „Veröffentliche die Kaffee-Simulation auf GitHub nach simulation/VEROEFFENTLICHUNG.md.“ (Die Sitzung braucht Schreibzugriff auf `Lukas01D/kaffee-simulation`.) Ablauf:

1. `python3 simulation/minimal/bauen_minimal.py --pruefen` gibt „gleich“ aus; Fuß, Größe und SHA-256 stimmen mit Abschnitt 1. Sonst abbrechen und der TL melden.
2. Datei als `index.html` in das Seiten-Repository kopieren, Fassung in der README nachziehen, committen, auf beide Zweige pushen: `git push origin main main:gh-pages`. GitHub veröffentlicht aus einem davon.
3. Bis zu 10 Minuten warten, dann Live-Abnahme (Abschnitt 5).

Ohne KI, im Browser: Repository `kaffee-simulation` auf github.com öffnen, unter „Settings“, „Pages“ nachsehen, welcher Zweig dort eingestellt ist, diesen links oben unter „Code“ auswählen, dann „Add file“, „Upload files“, die neue Datei mit dem Namen `index.html` hineinziehen, „Commit changes“. Nach höchstens 10 Minuten ist sie online.

## 4 Einmalige Einrichtung

| Schritt | Wer | Stand |
|:--|:--|:--|
| Repository `kaffee-simulation` anlegen | TL | erledigt am 29.12.2026, zunächst privat |
| Seite hochladen, Zweig `main` (gleicher Stand auf `gh-pages`) | Claude | erledigt am 29.12.2026 (Commit `e101482`), bytegleich mit dem Bau |
| Repository öffentlich stellen | TL | erledigt am 29.12.2026 |
| Seite freischalten | Claude | erledigt am 29.12.2026: Nach dem Commit `bd2755d` auf `gh-pages` hat GitHub die Seite veröffentlicht |
| Live-Abnahme (Abschnitt 5) | Claude | bestanden am 29.12.2026 (`LIVE_ABNAHME.md`) |

Ein erster Versuch vom 28.12.2026 liegt in einem Repository mit falschem Namen (`kaffee-simulationhttps-github.com-…`). Es wird nicht gebraucht, die TL kann es löschen.

## 5 Live-Abnahme (Claude, danach in `simulation/LIVE_ABNAHME.md`)

| Nr. | Prüfung | Erwartung |
|:--|:--|:--|
| 1 | Datei gleich dem Bau | bytegleich mit der Datei im Repository (GitHub fügt nichts ein); Größe, SHA-256 und Fuß wie in Abschnitt 1 |
| 2 | Öffnen | Kasten „nach 45 min“: Tasse 1 43,01 °C, Tasse 2 36,31 °C, Temperaturdifferenz 6,69 K; Säulen 15,50 und 23,82 kJ, Q₂ − Q₁ 8,31 kJ |
| 3 | Regler | zehn Regler mit − und + und Zahlenfeld; Bänder „Tasse mit Deckel“ und „Blatt: Tasse speichert keine Wärme“; Tassenwärmer höchstens 14,5 W beim kA des Blatts |
| 4 | Teil g des Blatts | Milch 63,2 °C ins Zahlenfeld: 0,00 K; dazu Zugabe 20 min: 0,39 K |
| 5 | Abspielen | läuft bis 45 min, der Knopf füllt sich mit der Zeit; Anhalten hält Zeit und Füllung an; am Ende wieder „Abspielen“ |
| 6 | Standardwerte | ein einfacher Klick setzt alle zehn Regler zurück |
| 7 | Bewegungen | Marke im Band gleitet beim Wechsel des Bereichs ($kA$ 0,0997 W/K: „einfacher Thermobecher“); Strich im Sprachknopf rutscht zur anderen Sprache; mit „Bewegung reduzieren“ gleitet nichts und „Abspielen“ läuft in zehn Stufen |
| 8 | Englisch | Dezimalpunkt (43.01), englische Texte; nach dem Neuladen wieder Deutsch (die Seite speichert nichts) |
| 9 | Konsole und Netzwerk | keine Skriptfehler, keine Anfragen an fremde Server, keine Meldung der Inhaltssicherheitsrichtlinie |
| 10 | Platz | 1366 × 768 und 1280 × 720 alle Regler ohne Bildlauf; 390 × 844 ohne waagerechtes Scrollen, der Kasten mit den Temperaturen bleibt beim Scrollen oben stehen |

Danach zieht Claude `simulation/LIESMICH.md` und `simulation/minimal/LIESMICH.md` nach (Datum, Fuß), damit dort immer steht, was online ist. Gerätetest durch die TL: `simulation/ABNAHME_IPHONE.md`.

**Datenschutz:** Die Seite selbst speichert nichts und lädt nichts nach. GitHub protokolliert als Anbieter die IP-Adressen der Besucher ([GitHub Docs](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages#data-collection)).

## 6 Früher: ChatGPT Sites (nicht mehr verwenden)

| Adresse | Zeigt | Vorschlag |
|:--|:--|:--|
| `waermeuebertragung-kaffee.qarri196.chatgpt.site` | schlanke Seite vom 12.11.2026 (Sites-Version 5), ohne die Fehlerbehebungen vom 28.12.2026 | abschalten, sobald kein Blatt mit dem alten QR-Code mehr im Umlauf ist |
| `waermeuebertragung-kaffee-pruefung.qarri196.chatgpt.site` | Fassung 3 vom 08.11.2026 mit anderen Zahlen als das Blatt | sofort abschalten |

| Sites-Version | Datum | Fassung | Quelle | SHA-256 |
|:--|:--|:--|:--|:--|
| 1 | 06.11.2026 | Fassung 2 | Merge von PR #6 | `d37edd0c…f46d` |
| 2 | 08.11.2026 | Fassung 3 (30 ml, 60 min) | Merge von PR #8 | `95cff1f2…9702` |
| 3 | 10.11.2026 | Fassung 3 (100 ml, 45 min) | Merge von PR #13 | `e8ae197d…` |
| 4 | 12.11.2026, 00:47 | schlanke Seite | Merge von PR #15 | `df59a22e…7660` |
| 5 | 12.11.2026, 01:00 | schlanke Seite, Anordnung für niedrige Fenster | Merge von PR #16 | `5ffb4424…c034` |
