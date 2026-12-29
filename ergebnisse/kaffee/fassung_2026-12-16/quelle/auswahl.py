# -*- coding: utf-8 -*-
"""Auswahl der Tutoriumsleitung für Fassung 3 (Entscheidungen vom 08.11.2026, 16:15 und 17:03).

Jede Zweigmarke in den Vorlagen trägt eine Kennung. In Fassung 3 gilt:
Kennung in ANGENOMMEN  -> Text der Marke B (in der markierten Fassung gelb mit Kennung)
sonst                  -> Text der Marke A (oder nichts, wenn es keine Marke A gibt)

B01 bis B24: Stellen aus den Büchern (Entscheidungsvorlage, Fassung 1).
Z1: Annahmen an Schlüsselstellen abfragen (Vorschlag der TL, angenommen mit Anpassungen).
Z2: Kontrollseite am Ende des Blatts statt roter Ergebnisse oder Tafelliste.
Z3: zweite Umfrage vor g (erwärmte Milch), Vorschlag der TL.
Z4: Zusatzfrage Badewanne (Vorschlag der TL).
Z5: Frage „Was hat Sie umgestimmt oder bestärkt?“ in der Strichlisten-Runde (Vorschlag der TL).
G1: Gestaltungsregel der TL: Blatt minimalistisch und überblickbar, nicht überladen.
G2: Regel der TL: Das Tutorium muss sich auch ohne Anwesenheit, rein zu Hause lösen lassen.
"""

ANGENOMMEN = {
    "B01", "B02", "B03", "B04", "B05", "B06", "B08", "B09", "B10", "B11", "B12", "B13",
    "B14", "B15", "B16", "B19", "B20", "B21", "B23", "B24",
    "Z1", "Z2", "Z3", "Z4", "Z5", "G2",
}

ABGELEHNT = {"B17", "B18"}

# nicht als eigene Stelle umgesetzt: B07 steckt in B20 (Erklärung in zwei Sätzen nach f);
# B22 nur als private Notiz der TL (nicht in den Hinweisen)
ANDERS = {"B07", "B22"}

OFFEN = set()

# nur in der markierten Fassung sichtbar (Lesehinweis oben)
NUR_MARKIERT = {"MARK"}

# Fassung vom 15.12.2026 (Rückmeldung der TL zu b3, c2, c3, f2, g2 bis g4, h3, Abschnitte, Badewanne):
# T1 bis T18 angenommen; die markierte Fassung zeigt nur diese Änderungen gelb (nicht mehr B und Z).
# Z4 (Badewanne) ist mit dieser Fassung gestrichen; der bisherige Teil j heißt i.
T_NEU = {"T%d" % i for i in range(1, 19)}
ANGENOMMEN = (ANGENOMMEN - {"Z4"}) | T_NEU
MARKIEREN = T_NEU | NUR_MARKIERT

# Fassung vom 16.12.2026 (Astra-Gegenprüfung, Entscheidungsliste vom 16.12.2026, alle wie empfohlen):
# D1 bis D17 angenommen (D8 Variante B, D10 Variante A, D15 ohne Zusatzsätze); D18 (Kürzen) später.
# Die markierte Fassung zeigt nur diese Änderungen gelb.
D_NEU = {"D%d" % i for i in range(1, 18)}
ANGENOMMEN = ANGENOMMEN | D_NEU
MARKIEREN = D_NEU | NUR_MARKIERT
