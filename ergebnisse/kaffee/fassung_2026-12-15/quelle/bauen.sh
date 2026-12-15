#!/bin/bash
# Baut die Kaffee-Aufgabe neu (Fassung 3 nach der Auswahl in auswahl.py): Zahlen (werte.py), Abbildungen,
# Blatt mit Kontrollseite, Blatt mit roten Ergebnissen, Lösung, Hinweise, Messplan,
# dazu Blatt und Hinweise als markierte Fassung (neue Stellen gelb mit Kennung).
# Mit "bash bauen.sh --alle" zusätzlich die historischen Zweige A und B.
set -e
cd "$(dirname "$0")"
python3 werte.py > pruefung/werte_ausgabe.txt
python3 abb_neu.py 2>/dev/null | tail -1
python3 einsetzen.py "$@"
rm -rf pruefung/seiten
mkdir -p ausgabe
O="--pruefen --pdf pruefung/seiten"
python3 baue_docx.py kaffee_eingabe_F_ohne.md --modus aufgabe -o ausgabe/Kaffee_T5_Aufgabe.docx $O
python3 baue_docx.py kaffee_eingabe_F.md --modus aufgabe -o ausgabe/Kaffee_T5_Aufgabe_mit_Ergebnissen.docx $O
python3 baue_docx.py kaffee_eingabe_F.md --modus loesung -o ausgabe/Kaffee_T5_Loesung.docx $O
python3 baue_docx.py hinweise_eingabe_F.md --modus aufgabe -o ausgabe/Kaffee_T5_Hinweise_TL.docx $O
python3 baue_docx.py kaffee_eingabe_F_ohne_markiert.md --modus aufgabe -o ausgabe/Kaffee_T5_Aufgabe_markiert.docx $O
python3 baue_docx.py hinweise_eingabe_F_markiert.md --modus aufgabe -o ausgabe/Kaffee_T5_Hinweise_TL_markiert.docx $O
if [ "$1" = "--alle" ]; then
  for Z in A B; do
    python3 baue_docx.py kaffee_eingabe_${Z}_ohne.md --modus aufgabe -o ausgabe/Kaffee_T5_Zweig${Z}_Aufgabe.docx $O
    python3 baue_docx.py kaffee_eingabe_${Z}.md --modus loesung -o ausgabe/Kaffee_T5_Zweig${Z}_Loesung.docx $O
    python3 baue_docx.py hinweise_eingabe_${Z}.md --modus aufgabe -o ausgabe/Kaffee_T5_Zweig${Z}_Hinweise_TL.docx $O
  done
fi
if [ -f messplan_eingabe.md ]; then
  python3 baue_docx.py messplan_eingabe.md --modus aufgabe -o ausgabe/Kaffee_T5_Messplan_Januar.docx $O
fi
PRUEF=/mnt/skills/public/docx/scripts/office/validate.py
if [ -f "$PRUEF" ]; then
  for f in ausgabe/*.docx; do printf "%s: " "$(basename "$f")"; python3 "$PRUEF" "$f" | tail -1; done
else
  echo "Schema-Prüfung übersprungen (validate.py nicht vorhanden)"
fi
cp pruefung/seiten/*.pdf ausgabe/
for f in ausgabe/*.pdf; do printf "%s: %s Seiten\n" "$(basename "$f")" "$(pdfinfo "$f" | awk '/^Pages/{print $2}')"; done
