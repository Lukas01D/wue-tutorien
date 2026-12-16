# -*- coding: utf-8 -*-
"""Füllt die Platzhalter in den Vorlagen mit den Zahlen aus werte.py und löst die Zweige auf.

Platzhalter: ⟦name⟧ (Zahlen aus werte.py)
Zweige:      ⟪A#ID: …⟫ steht nur in Zweig A, ⟪B#ID: …⟫ nur in Zweig B (die Kennung ID ist optional).
             Zweig A ist die Fassung ohne die Erkenntnisse aus den beiden Buch-Dossiers (L1, L2),
             Zweig B enthält sie. In Zweig B sind diese Stellen gelb hinterlegt und mit [ID] gekennzeichnet.
             Schreibweise:  im Satz          …Text⟪B#B06: weiterer Satz.⟫
                            Aufzählungspunkt ⟪B#B03:- Text des Punkts
                                             ⟫
                            Tabellenzeile    ⟪B#B18:| Zelle | Zelle |
                                             ⟫
                            ganzer Abschnitt ⟪B#B07:
                                             Absätze, Formeln, Lösungsbereiche …
                                             ⟫
Ohne Ergebnisse: Für das Aufgabenblatt entfallen alle ::: ergebnis-Bereiche (Standard);
             die Fassung mit roten Ergebnissen wird zusätzlich gebaut.

Fassung 3:   Auswahl der TL in auswahl.py (Kennung angenommen: Text B, sonst Text A). Jede Marke braucht
             eine Kennung. Kontrollseite und Hinweis darauf stehen zwischen <!-- kontrolle --> und
             <!-- /kontrolle --> und erscheinen nur im Blatt ohne Ergebnisse.

Aufruf: python3 einsetzen.py [--alle]
Ergebnis: kaffee_eingabe_F.md (Lösung, Blatt mit Ergebnissen), kaffee_eingabe_F_ohne.md (Blatt mit
          Kontrollseite), kaffee_eingabe_F_ohne_markiert.md, hinweise_eingabe_F.md,
          hinweise_eingabe_F_markiert.md, messplan_eingabe.md; mit --alle zusätzlich die Zweige A und B
Bricht ab, wenn ein Platzhalter fehlt, eine Zweigmarke fehlerhaft ist oder eine Textaussage nicht mehr
zu den Zahlen passt.
"""
import math, os, re, sys
from werte import (werte, pruefen, de, MESSWERT, MILCH_HEISS, TRINK, C_BECHER, KAFFEE_START,
                   MILCH_KALT, RAUM, V_KAFFEE, V_MILCH, M_TASSE, D_TASSE, TH_OFFEN, VORLAEUFIG,
                   DAUER_MIN, ZEITEN_MIN)

HIER = os.path.dirname(os.path.abspath(__file__))


def ganz(x):
    return str(int(round(x))) if abs(x - round(x)) < 1e-9 else de(x, 1)


def zahlen():
    w = werte()
    f = pruefen(w)
    if f:
        sys.exit("Textaussagen passen nicht zu den Zahlen: " + "; ".join(f))
    p = w["p"]
    z = {
        "mess": ganz(MESSWERT), "trink": ganz(TRINK), "Mh": ganz(MILCH_HEISS),
        "thK0": ganz(KAFFEE_START), "thM": ganz(MILCH_KALT), "thU": ganz(RAUM),
        "VK": ganz(V_KAFFEE * 1e6), "VM": ganz(V_MILCH * 1e6),
        "TK0": de(KAFFEE_START + 273.15), "TM": de(MILCH_KALT + 273.15), "TU": de(RAUM + 273.15),
        "dK0": de(KAFFEE_START - RAUM), "dK0i": ganz(KAFFEE_START - RAUM),
        "mTasse": ganz(M_TASSE * 1000), "dTasse": ganz(D_TASSE * 100), "thOffen": ganz(TH_OFFEN),
        "th10": de(w["th10"]), "mK": de(w["mK"], 4), "mM": de(w["mM"], 4),
        "CK": de(w["CK"], 1), "CM": de(w["CM"], 1), "CG": de(w["CG"], 1), "T10": de(w["T10"]),
        "kA": de(w["kA"], 4), "t_tr_s": de(w["t_tr_s"], 0), "t_tr_min": de(w["t_tr_min"], 1),
        "QW": de(w["QW"]), "d_mess": ganz(MESSWERT - p["th_U"]),
        "h_G": de(w["h_G_cm"], 1), "h_K": de(w["h_K_cm"], 1), "kA_kipp": de(w["kA_kipp_proz"], 1),
        "tauK": de(w["tauK_min"], 1), "tauG": de(w["tauG_min"], 1),
        "A": de(round(w["A_cm2"], -1), 0), "kAA": de(w["kA"] / (round(w["A_cm2"], -1) * 1e-4), 0),
        "d_tr": ganz(TRINK - p["th_U"]), "d_10": de(w["th10"] - p["th_U"]),
        "th1": de(w["th1"]), "th2K": de(w["th2K"]), "th2": de(w["th2"]),
        "eG": de(w["eG"], 5), "eK": de(w["eK"], 5),
        "T1": de(w["T1"]), "T2K": de(w["T2K"]), "T2": de(w["T2"]),
        "dT": de(w["dT"]), "sprung_e": de(w["sprung_e"]), "sprung_a": de(w["sprung_a"]),
        "Q1": de(w["Q1"] / 1000), "Q2": de(w["Q2"] / 1000), "dQ": de(w["dQ"] / 1000),
        "dQ1": de(round(w["th10"], 2) - round(w["th1"], 2)), "dQ2": de(p["th_K0"] - round(w["th2K"], 2)),
        "th_w60": de(w["th_w60"]), "T_w60": de(w["th_w60"] + 273.15), "d_10tr": de(w["th10"] - TRINK),
        "T_tr": de(TRINK + 273.15), "dT_sum": de(round(w["eff_kaffee"], 2) + round(w["eff_milch_kalt"], 2)),
        "Qd1": de(w["Qd1"]), "Qd2": de(w["Qd2"]), "t_schnitt": de(w["t_schnitt_min"], 0),
        "th1h": de(w["th1h"]), "th2h": de(w["th2h"]), "kipp": de(w["kipp"], 1), "kipp0": de(w["kipp"], 0),
        "T_Mh": de(MILCH_HEISS + 273.15), "T10h": de(w["T10h"]), "T1h": de(w["T1h"]), "T2h": de(w["T2h"]),
        "dTh": de(-w["dTh"]), "dMh": ganz(MILCH_HEISS - p["th_M"]),
        "eff_kaffee": de(w["eff_kaffee"]), "eff_kalt": de(w["eff_milch_kalt"]), "eff_heiss": de(-w["eff_milch_heiss"]),
        "zuwenig": de(round(w["h_zuwenig_proz"], -1), 0), "dm": de(w["h_dm_g"], 1), "QVw": de(w["h_QV_wahr"] / 1000, 1),
        "QVn": de(w["h_QV_naiv"] / 1000, 1), "th_offen60": de(w["h_th_offen60"], 1),
        "dT_offen": de(w["h_th2K60"] - w["h_th_offen60"], 0),
        "tsw": de(w["t_tr_schwarz_min"], 1),
        "C_Tasse": de(C_BECHER, 0),
        "dauer": ganz(DAUER_MIN), "dauer_s": ganz(DAUER_MIN * 60),
    }
    kA_b, b1, b2, b2m = w["V_blatt"]
    for i in range(len(ZEITEN_MIN)):
        z[f"b1_{i}"] = de(b1[i], 1)
        z[f"b2_{i}"] = de(b2[i], 1)
    z["b1_e"] = de(b1[-1], 1); z["b2_e"] = de(b2[-1], 1)
    kA_v, v1, v2, v2m = w["V_becher"]
    z["vb1_0"] = de(v1[0], 1); z["vdiff"] = de(v1[-1] - v2m, 1); z["vkA"] = de(kA_v, 4)
    z["vb1_6"] = de(v1[-1], 1); z["vb2m"] = de(v2m, 1)
    for i in range(len(ZEITEN_MIN)):
        z[f"v1_{i}"] = de(v1[i], 1)
        z[f"v2_{i}"] = de(v2[i], 1)
    from kaffee_modell import zwei_tassen
    # Beispielwerte im 5-Minuten-Raster der Experimenttabelle (Modell mit vorgewärmter Tasse, wie v1 und v2)
    z["thK0e"] = de(w["r"]["T_K0"] - 273.15, 1)
    for i, t in enumerate(range(0, int(DAUER_MIN) + 1, 5)):
        d = zwei_tassen(p, C_T=C_BECHER, t_end=t * 60.0)
        z[f"w1_{i}"] = de(d["T1"] - 273.15, 1)
        z[f"w2_{i}"] = de(d["T2_K"] - 273.15, 1)
    for i, t in enumerate(ZEITEN_MIN):      # Gegenprobe: gleiche Werte wie die Reihe aus werte.py
        assert z[f"w1_{t // 5}"] == z[f"v1_{i}"] and z[f"w2_{t // 5}"] == z[f"v2_{i}"], "5-Minuten-Raster passt nicht zu werte.py"
    z["v_kA3"] = de(zwei_tassen(p, C_T=C_BECHER, kA1_faktor=1.03)["dT"], 1)
    z["v_kA5"] = de(zwei_tassen(p, C_T=C_BECHER, kA1_faktor=1.05)["dT"], 1)
    _AK = math.pi * D_TASSE * w["h_K_cm"] / 100 + 2 * math.pi * D_TASSE ** 2 / 4
    _AG = math.pi * D_TASSE * w["h_G_cm"] / 100 + 2 * math.pi * D_TASSE ** 2 / 4
    _f = _AG / _AK
    z["kA_mehr"] = str(int(round((_f - 1) * 100 / 5) * 5))   # Flächenzuwachs Tasse 1, auf 5 % gerundet
    z["dT_kAm"] = de(zwei_tassen(p, kA1_faktor=_f)["dT"], 1)
    _Qr = round(max(w["Q1"], w["Q2"]) / 5000) * 5               # kJ, auf 5 kJ gerundet
    z["Q_rund"] = str(int(_Qr)); z["dT_luft"] = de(_Qr * 1000 / (1.2 * 1005 * 50), 1)
    z["v_kAm"] = de(zwei_tassen(p, C_T=C_BECHER, kA1_faktor=_f)["dT"], 1)
    b3 = zwei_tassen(p, C_T=C_BECHER, th_M2=p["th_U"])
    z["v_b3"] = de(b3["T1"] - b3["T2"], 1)
    b2v = zwei_tassen(p, C_T=C_BECHER)
    z["v_b3_ueber2"] = de(b3["T2"] - b2v["T2"], 1)
    z["v_sprung1"] = de(v1[0] - w["th10"], 1); z["v_sprung2"] = de(v2m - w["th2"], 1)
    z["kA_versuch"] = de(w["kA"], 2)
    z["d30"] = de(zwei_tassen(p, th_M1=30.0)["dT"], 1)
    from kaffee_modell import nichtlinear
    _t1, _t2 = nichtlinear(1.25, p)
    z["dT_n125"] = de(_t1 - _t2, 1)          # Wärmeabgabe ~ (T - T_U)^1,25, an die Messung angepasst
    z["d20"] = de(zwei_tassen(p, th_M1=p["th_U"])["dT"], 1)
    z["t_falsch"] = de(-w["CG"] / w["kA"] * math.log((TRINK - p["th_U"]) / (p["th_K0"] - p["th_U"])) / 60, 1)
    z["qv_tasse"] = de((1 - w["CK"] / (w["CK"] + C_BECHER)) * 100, 0)
    z["kA_min"] = de(w["kA"] * 60, 2)
    z["Q2_falsch"] = de(w["CG"] * (p["th_K0"] - w["th2K"]) / 1000)
    z["C_Tasse_proz"] = de(C_BECHER / w["CK"] * 100, 0)
    # Kontrollseite: typische falsche Ergebnisse
    z["th_vol"] = de((V_KAFFEE * KAFFEE_START + V_MILCH * MILCH_KALT) / (V_KAFFEE + V_MILCH))
    z["th1_falsch"] = de(p["th_U"] + (w["th10"] - p["th_U"]) * math.exp(-w["kA"] * DAUER_MIN * 60.0 / w["CK"]))
    # Fassung 15.12.2026: Kipppunkt und Zeitpunkt der Zugabe (g4, g5), Endwert mit Wärmer (h4).
    # Dieselben Formeln wie kaffee_modell.rechne (geschlossene Lösung), mit festem kA aus der Messung.
    kA, CK, CM, CG = w["kA"], w["CK"], w["CM"], w["CG"]
    thK0, thU = p["th_K0"], p["th_U"]

    def kipp_f(t_min, kA=kA, CK=CK, CM=CM, thK0=thK0, thU=thU):
        CGx = CK + CM
        eG = math.exp(-kA * t_min * 60 / CGx)
        eK = math.exp(-kA * t_min * 60 / CK)
        return thU + CK * (thK0 - thU) * (eG - eK) / (CM * (1 - eG))

    def T_end(ta_min, TM):
        """Tasse 2, Milch (TM in °C) zur Zeit ta_min, Temperatur in °C am Ende der Wartezeit."""
        TK = thU + (thK0 - thU) * math.exp(-kA * ta_min * 60 / CK)
        Tm = (CK * TK + CM * TM) / CG
        return thU + (Tm - thU) * math.exp(-kA * (DAUER_MIN - ta_min) * 60 / CG)

    assert abs(kipp_f(DAUER_MIN) - w["kipp"]) < 1e-9, "Kipppunkt-Formel weicht von werte.py ab"
    tauK, tD = CK / kA, DAUER_MIN * 60
    mittel = thU + (thK0 - thU) * tauK / tD * (1 - math.exp(-tD / tauK))
    # Gegenprobe: Kipppunkt = mit exp(t/tau_G) gewichteter Mittelwert der Temperatur des schwarzen Kaffees
    n, s1, s2 = 20000, 0.0, 0.0
    for i in range(n):
        tt = (i + 0.5) * tD / n
        g = math.exp(tt * kA / CG)
        s1 += g * (thU + (thK0 - thU) * math.exp(-tt / tauK)); s2 += g
    assert abs(s1 / s2 - w["kipp"]) < 1e-3, "Kipppunkt ist nicht der gewichtete Mittelwert"
    assert mittel > w["kipp"], "einfacher Mittelwert sollte über dem Kipppunkt liegen"
    z["mittel"] = de(mittel, 1)
    z["kipp30"] = de(kipp_f(30.0), 1)
    z["kipp90"] = de(kipp_f(90.0), 1)
    z["kipp_kA_halb"] = de(kipp_f(DAUER_MIN, kA=kA / 2), 1)
    z["kipp_K90"] = de(kipp_f(DAUER_MIN, thK0=90.0), 1)
    z["kipp_VK300"] = de(kipp_f(DAUER_MIN, CK=CK * 1.5), 1)
    z["kipp_VM50"] = de(kipp_f(DAUER_MIN, CM=CM * 0.5), 1)
    z["kipp_VM200"] = de(kipp_f(DAUER_MIN, CM=CM * 2.0), 1)
    t_kipp = tauK / 60 * math.log((thK0 - thU) / (w["kipp"] - thU))   # min, schwarzer Kaffee so warm wie die Milch
    assert abs(T_end(0.0, w["kipp"]) - T_end(DAUER_MIN, w["kipp"])) < 1e-6
    assert all(T_end(t_kipp, w["kipp"]) <= T_end(x, w["kipp"]) + 1e-12 for x in range(0, int(DAUER_MIN) + 1))
    z["t_kipp_min"] = de(t_kipp, 0)
    z["T_kipp_min"] = de(T_end(t_kipp, w["kipp"]), 2)
    z["T_kipp_rand"] = de(T_end(0.0, w["kipp"]), 2)
    kipp_regler = round(w["kipp"] * 2) / 2                              # Regler der Simulation: Schritte von 0,5 °C
    z["kipp_regler"] = de(kipp_regler, 1)
    # Fassung 16.12.2026: g5 mit der Milchtemperatur aus g3 (ins Zahlenfeld getippt), Hinweise TL D3, D16, D17
    d20 = T_end(0.0, w["kipp"]) - T_end(20.0, w["kipp"])
    z["d_kipp20"] = de(d20, 1)
    z["d_kipp20_2"] = de(d20, 2)
    assert abs(T_end(0.0, w["kipp"]) - T_end(DAUER_MIN, w["kipp"])) < 0.005    # Anzeige 0,00 K
    lo = math.floor(w["kipp"] * 2) / 2                                       # Reglerschritte 0,5 °C
    assert (T_end(0.0, lo) - T_end(DAUER_MIN, lo)) * (T_end(0.0, lo + 0.5) - T_end(DAUER_MIN, lo + 0.5)) < 0
    z["kipp_lo"], z["kipp_hi"] = de(lo, 1), de(lo + 0.5, 1)
    z["T70_0"] = de(T_end(0.0, MILCH_HEISS), 2)
    z["T70_5"] = de(T_end(5.0, MILCH_HEISS), 2)
    z["T70_E"] = de(T_end(DAUER_MIN, MILCH_HEISS), 2)
    assert T_end(5.0, MILCH_HEISS) < T_end(0.0, MILCH_HEISS) < T_end(DAUER_MIN, MILCH_HEISS)   # die Falle
    z["kipp5"] = de(kipp_f(5.0), 1)
    assert kipp_f(5.0) > MILCH_HEISS > w["kipp"]                             # kurz: sofort, lang: am Schluss
    z["kA_halb"] = de(kA / 2, 4)
    z["Tinf_halb"] = de(thU + w["QW"] / (kA / 2), 0)
    z["QW_halb"] = de(w["QW"] / 2)
    # Tabelle der vorläufigen Werte (Hinweise, Messplan)
    zeilen = ["| %s | %s | %s | %s | %s |" % v for v in VORLAEUFIG]
    z["tabelle_vorlaeufig"] = "\n".join(zeilen)
    return z


# --- Zweige -----------------------------------------------------------------
MARKE = re.compile(r"⟪([AB])(?:#([A-Za-z0-9]+))?:(.*?)⟫", re.S)


def tag(kid):
    return r"[\[%s\]]{.littag}" % kid


def markiere(inhalt, kid):
    """Zweig B: Stelle hinterlegen und kennzeichnen."""
    if inhalt.startswith("- "):                       # Aufzählungspunkt(e)
        aus, erst = [], True
        for zeile in inhalt.split("\n"):
            if zeile.startswith("- "):
                kopf = (tag(kid) + " ") if erst else ""
                zeile = "- [" + kopf + zeile[2:] + "]{.lit}"
                erst = False
            aus.append(zeile)
        return "\n".join(aus)
    if inhalt.startswith("|"):                        # Tabellenzeile(n)
        aus, erst = [], True
        for zeile in inhalt.split("\n"):
            if zeile.startswith("|"):
                zellen = zeile.strip().strip("|").split("|")
                neu = []
                for z in zellen:
                    t = z.strip()
                    if t:
                        t = "[" + ((tag(kid) + " ") if erst else "") + t + "]{.lit}"
                        erst = False
                    neu.append(" " + t + " ")
                zeile = "|" + "|".join(neu) + "|"
            aus.append(zeile)
        return "\n".join(aus)
    if inhalt.startswith("\n"):                       # ganzer Abschnitt
        zeilen = inhalt.strip("\n").split("\n")
        for i, zeile in enumerate(zeilen):
            if not zeile.strip() or zeile.startswith(":::"):
                continue                              # Leerzeilen und Bereichsgrenzen überspringen
            if zeile.startswith("#"):
                kopf, rest = re.match(r"(#+ )(.*)", zeile).groups()
                zeilen[i] = kopf + tag(kid) + " " + rest
            elif zeile.startswith("- "):
                zeilen[i] = "- " + tag(kid) + " " + zeile[2:]
            elif re.match(r"[a-z]\d?\) ", zeile):     # Teilaufgabe: Kennung hinter die Marke
                marke, rest = zeile.split(" ", 1)
                zeilen[i] = marke + " " + tag(kid) + " " + rest
            elif zeile[0] in "|!$<":
                zeilen.insert(i, tag(kid) + "\n")
            else:
                zeilen[i] = tag(kid) + " " + zeile
            break
        return "\n\n::::: lit\n" + "\n".join(zeilen) + "\n:::::\n\n"
    # im Satz: Leerzeichen außen lassen (in einem Bereich gehen sie verloren),
    # Satzzeichen am Anfang vor die Kennung stellen
    lead = inhalt[:len(inhalt) - len(inhalt.lstrip(" "))]
    trail = inhalt[len(inhalt.rstrip(" ")):]
    kern = inhalt.strip(" ")
    m = re.match(r"([,;.:]+) *(.*)", kern, re.S)
    vor = ""
    if m:
        vor, kern = m.group(1) + " ", m.group(2)
    return lead + vor + "[" + tag(kid) + " " + kern + "]{.lit}" + trail


def zweig(text, v, markieren=True, angenommen=None, nur=None):
    """v = "A" oder "B": historische Zweige. v = "F": Fassung 3 nach der Auswahl in auswahl.py.
    nur: Kennungen, die in der markierten Fassung gelb erscheinen (None: alle angenommenen)."""
    if text.count("⟪") != text.count("⟫"):
        sys.exit("Zweigmarken nicht paarig: %d mal ⟪, %d mal ⟫" % (text.count("⟪"), text.count("⟫")))

    def ers(m):
        x, kid, inhalt = m.group(1), m.group(2), m.group(3)
        if "⟪" in inhalt:
            sys.exit("verschachtelte Zweigmarke: " + inhalt[:80])
        if v == "F":
            if not kid:
                sys.exit("Zweigmarke ohne Kennung: " + inhalt[:80])
            if x != ("B" if kid in angenommen else "A"):
                return ""
            return markiere(inhalt, kid) if (x == "B" and markieren and (nur is None or kid in nur)) else inhalt
        if x != v:
            return ""
        if v == "B" and markieren and kid:
            return markiere(inhalt, kid)
        return inhalt
    return MARKE.sub(ers, text)


ERGEBNIS = re.compile(r"^::: *(?:ergebnis|\{[^}\n]*\.ergebnis[^}\n]*\})[^\n]*\n.*?^:::[ \t]*\n", re.S | re.M)


def ohne_ergebnisse(text):
    return ERGEBNIS.sub("", text)


KONTROLLE = re.compile(r"<!-- kontrolle -->(.*?)<!-- /kontrolle -->", re.S)


def kontrolle(text, behalten):
    """Kontrollseite und Hinweis darauf: nur im Blatt ohne Ergebnisse."""
    return KONTROLLE.sub((lambda m: m.group(1)) if behalten else "", text)


def fuellen(text, z, name):
    fehlend = sorted(set(m for m in re.findall(r"⟦([^⟧]+)⟧", text) if m not in z))
    if fehlend:
        sys.exit(f"{name}: unbekannte Platzhalter {fehlend}")
    return re.sub(r"⟦([^⟧]+)⟧", lambda m: z[m.group(1)], text)


def schreiben(name, text):
    open(os.path.join(HIER, name), "w", encoding="utf-8").write(text)
    print("geschrieben:", name)


def lesen(name):
    return open(os.path.join(HIER, name), encoding="utf-8").read()


if __name__ == "__main__":
    from auswahl import ANGENOMMEN, NUR_MARKIERT, MARKIEREN
    z = zahlen()
    blatt = lesen("kaffee_vorlage.md")
    hinweise = lesen("hinweise_vorlage.md")
    alle = sys.argv[1:] == ["--alle"]          # zusätzlich die historischen Zweige A und B
    if alle:
        for v in ("A", "B"):
            b = fuellen(zweig(kontrolle(blatt, False), v), z, "kaffee_vorlage.md")
            schreiben(f"kaffee_eingabe_{v}.md", b)
            schreiben(f"kaffee_eingabe_{v}_ohne.md", ohne_ergebnisse(b))
            schreiben(f"hinweise_eingabe_{v}.md", fuellen(zweig(hinweise, v), z, "hinweise_vorlage.md"))
    # Fassung 3: sauber und markiert
    for name, mark, ang in (("", False, ANGENOMMEN), ("_markiert", True, ANGENOMMEN | NUR_MARKIERT)):
        nur = MARKIEREN if mark else None
        mit = fuellen(zweig(kontrolle(blatt, False), "F", mark, ang, nur), z, "kaffee_vorlage.md")
        ohne = ohne_ergebnisse(fuellen(zweig(kontrolle(blatt, True), "F", mark, ang, nur), z, "kaffee_vorlage.md"))
        if not mark:
            schreiben("kaffee_eingabe_F.md", mit)
        schreiben(f"kaffee_eingabe_F_ohne{name}.md", ohne)
        schreiben(f"hinweise_eingabe_F{name}.md", fuellen(zweig(hinweise, "F", mark, ang, nur), z, "hinweise_vorlage.md"))
    if os.path.exists(os.path.join(HIER, "messplan_vorlage.md")):
        schreiben("messplan_eingabe.md", fuellen(lesen("messplan_vorlage.md"), z, "messplan_vorlage.md"))
