"""Baut die Kompaktdatei für die ChatGPT-App und das ZIP der Astra-Gegenprüfung (15.12.2026).

Aufruf (aus der Wurzel des Repositorys):
    python3 pruefung/Astra_Gegenpruefung_Kaffee_2026-12-15/werkzeuge/paket_bauen.py [Zielordner für das ZIP]

Prüft außerdem, dass die selbst geschriebenen Texte keine Gedankenstriche enthalten.
"""
import pathlib
import sys
import zipfile

PAKET = pathlib.Path(__file__).resolve().parents[1]
NAME = PAKET.name

# Reihenfolge der Kompaktdatei: erst alles für Etappe 1, dann der Rest.
VOR_ETAPPE_1 = [
    "01_STARTPROMPT.md",
    "02_DENKAUFTRAEGE.md",
    "03_KONTEXT.md",
    "06_ANTWORTVORLAGE.md",
    "material/B_rueckmeldung/Rueckmeldung_TL_2026-12-15.md",
    "material/B_rueckmeldung/Rueckmeldung_Lehrstuhl_2026-12.md",
    "material/A_blatt/text/Kaffee_T5_Aufgabe.md",
]
NACH_ETAPPE_1 = [
    "04_ENTSCHEIDUNGEN.md",
    "05_ZAHLEN.md",
    "08_SPAETER_OEFFNEN.md",
    "material/C_entstehung/AENDERUNGEN_2026-12-15.md",
    "material/C_entstehung/Badewanne_bis_2026-12-14.md",
    "material/G_simulation/Simulation_Kurzbeschreibung.md",
    "material/A_blatt/text/Kaffee_T5_Loesung.md",
    "material/A_blatt/text/Kaffee_T5_Hinweise_TL.md",
    "material/D_astra_vorrunde/E8_SYNTHESE.md",
    "material/C_entstehung/ENTSCHEIDUNGSLISTE_2026-12-14.md",
]
# Selbst geschriebene Texte: dort sind Gedankenstriche verboten.
EIGENE = [
    "00_LIESMICH.md", "01_STARTPROMPT.md", "02_DENKAUFTRAEGE.md", "03_KONTEXT.md",
    "04_ENTSCHEIDUNGEN.md", "05_ZAHLEN.md", "06_ANTWORTVORLAGE.md", "07_FRAGENKATALOG.md",
    "08_SPAETER_OEFFNEN.md", "material/B_rueckmeldung/Rueckmeldung_Lehrstuhl_2026-12.md",
    "material/B_rueckmeldung/ANMERKUNGEN_HIER_ABLEGEN.md",
    "material/C_entstehung/AENDERUNGEN_2026-12-15.md",
    "material/C_entstehung/Badewanne_bis_2026-12-14.md",
    "material/G_simulation/Simulation_Kurzbeschreibung.md",
    "Ergebnisse/HIER_SCHREIBT_ASTRA.md",
]


def abschnitt(pfad):
    text = (PAKET / pfad).read_text(encoding="utf-8").strip()
    return f"\n\n<!-- ===== Datei: {pfad} ===== -->\n\n# Datei: {pfad}\n\n{text}\n"


def kompakt():
    teile = [
        "# Astra-Gegenprüfung Kaffee-Blatt (15.12.2026): alles Wichtige in einer Datei\n\n"
        "> Für die ChatGPT-App. Inhalt wie im Ordner `" + NAME + "`, in Leserichtung. "
        "Bilder fehlen hier; das Blatt liegt als PDF bei. Verweise auf andere Dateien des Ordners "
        "gelten sinngemäß: Was hier nicht steht, ist für diesen Lauf nicht nötig.\n"
    ]
    teile += [abschnitt(p) for p in VOR_ETAPPE_1]
    teile.append(
        "\n\n---\n\n# AB HIER ERST NACH ETAPPE 1 LESEN\n\n"
        "Entscheidungen, Zahlen, Claudes Zweifel, Änderungsliste, gestrichene Badewanne, Simulation, Lösung, Hinweise TL und die Synthese des ersten Laufs.\n"
    )
    teile += [abschnitt(p) for p in NACH_ETAPPE_1]
    ziel = PAKET / "99_KOMPAKT_ChatGPT.md"
    ziel.write_text("".join(teile), encoding="utf-8")
    return ziel


def pruefe_striche():
    fehler = []
    for p in EIGENE + ["99_KOMPAKT_ChatGPT.md"]:
        for nr, zeile in enumerate((PAKET / p).read_text(encoding="utf-8").splitlines(), 1):
            if "–" in zeile or "—" in zeile:
                # Die Regel selbst nennt die Zeichen in Klammern; das ist erlaubt.
                if "(– oder —)" in zeile:
                    continue
                fehler.append(f"{p}:{nr}: {zeile.strip()[:80]}")
    return fehler


def zip_bauen(zielordner):
    zielordner.mkdir(parents=True, exist_ok=True)
    ziel = zielordner / f"{NAME}.zip"
    dateien = sorted(p for p in PAKET.rglob("*") if p.is_file() and "__pycache__" not in p.parts)
    with zipfile.ZipFile(ziel, "w", zipfile.ZIP_DEFLATED) as z:
        for p in dateien:
            info = zipfile.ZipInfo(str(pathlib.Path(NAME) / p.relative_to(PAKET)), date_time=(2026, 12, 15, 12, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, p.read_bytes())
    return ziel, len(dateien)


if __name__ == "__main__":
    k = kompakt()
    print(f"Kompaktdatei: {k.relative_to(PAKET.parents[1])} ({k.stat().st_size // 1024} kB)")
    f = pruefe_striche()
    if f:
        print("Gedankenstriche gefunden:")
        print("\n".join(f))
        sys.exit(1)
    print("Gedankenstriche: keine")
    if len(sys.argv) > 1:
        z, n = zip_bauen(pathlib.Path(sys.argv[1]))
        print(f"ZIP: {z} ({n} Dateien, {z.stat().st_size // 1024} kB)")
