# Nachrechnung fuer die Fassung vom 15.12.2026 (Feedback TL): Kipppunkt, Zeitpunkt der Zugabe, Tassenwaermer.
# Nutzt die unveraenderten Werte aus werte.py (die ihrerseits kaffee_modell.py nutzen).
import sys, math
sys.path.insert(0, sys.argv[1])
from werte import werte
w = werte()
r = {k: w[k] for k in ("kA",) if k in w}
kA = w["kA"]
CK, CM = 836.0, 405.82
CG = CK + CM
thK0, thU, thM, dauer = 80.0, 20.0, 5.0, 45.0
print("kA aus werte.py:", kA, " Kipp aus werte.py:", w["kipp"])

def kipp(t_min, kA=kA, CK=CK, CM=CM, thK0=thK0, thU=thU):
    CG = CK + CM
    eG = math.exp(-kA * t_min * 60 / CG); eK = math.exp(-kA * t_min * 60 / CK)
    return thU + CK * (thK0 - thU) * (eG - eK) / (CM * (1 - eG))

print("\nA) Kipppunkt in Abhaengigkeit")
for t in (5, 15, 30, 45, 60, 90, 180, 600):
    print(f"  Wartezeit {t:4d} min: {kipp(t):6.2f} °C")
print(f"  kA halb (45 min):  {kipp(45, kA=kA/2):6.2f} °C   (= 22,5 min: {kipp(22.5):6.2f})")
print(f"  kA doppelt:        {kipp(45, kA=kA*2):6.2f} °C   (= 90 min: {kipp(90):6.2f})")
print(f"  Kaffee 90 °C:      {kipp(45, thK0=90):6.2f} °C   (Skalierung 20+43,22*70/60 = {20+(kipp(45)-20)*70/60:6.2f})")
print(f"  Kaffee 70 °C:      {kipp(45, thK0=70):6.2f} °C")
for VM in (50, 100, 150, 200):
    print(f"  Milch {VM} ml:      {kipp(45, CM=VM/100*CM):6.2f} °C")
for VK in (150, 200, 300):
    print(f"  Kaffee {VK} ml (gleiches kA): {kipp(45, CK=VK/200*CK):6.2f} °C")
print(f"  Raum 25 °C (Kaffee 80):  {kipp(45, thU=25):6.2f} °C")
print(f"  Grenzwert t->0: thK0 = {thK0}; t->unendlich: thU = {thU}")

print("\nB) Temperatur nach 45 min, wenn die Milch zur Zeit ta in Tasse 2 kommt")
def T_end(ta, TM, t_end=dauer, kA=kA):
    TK = thU + (thK0 - thU) * math.exp(-kA * ta * 60 / CK)
    Tmix = (CK * TK + CM * TM) / CG
    return thU + (Tmix - thU) * math.exp(-kA * (t_end - ta) * 60 / CG), TK
for TM in (5.0, 20.0, w["kipp"], 70.0, 85.0):
    werte_ta = [(ta, *T_end(ta, TM)) for ta in (0, 5, 10, 15, 20, 22.92, 25, 30, 35, 40, 45)]
    s = "  ".join(f"{ta:g}:{T:.2f}" for ta, T, TK in werte_ta)
    best = min(werte_ta, key=lambda x: x[1])
    print(f"  Milch {TM:5.2f} °C -> {s}")
    print(f"       kaeltester Fall bei ta = {best[0]} min ({best[1]:.2f} °C), Kaffee dann {best[2]:.2f} °C")
# Minimum genau: T_K(ta) = TM
tau_K = CK / kA / 60
ta_min = tau_K * math.log((thK0 - thU) / (w["kipp"] - thU))
print(f"  Minimum bei Kipp-Milch: ta = {ta_min:.2f} min, T_end = {T_end(ta_min, w['kipp'])[0]:.2f} °C, "
      f"Endpunkte {T_end(0, w['kipp'])[0]:.3f} / {T_end(45, w['kipp'])[0]:.3f} °C")
# numerische Ableitung pruefen: sign(dT_end/dta) == sign(TM - TK(ta))
ok = True
for TM in (5, 40, 63.22, 70, 85):
    for ta in (1, 10, 20, 30, 40, 44):
        d = (T_end(ta + 1e-4, TM)[0] - T_end(ta - 1e-4, TM)[0]) / 2e-4
        TK = T_end(ta, TM)[1]
        if (d > 0) != (TM > TK) and abs(TM - TK) > 1e-6:
            ok = False; print("  Widerspruch", TM, ta, d, TK)
print("  Vorzeichenregel dT_end/dta ~ (Milch - Kaffee jetzt):", "bestaetigt" if ok else "NICHT bestaetigt")

print("\nC) Tassenwaermer")
QW = kA * (50 - thU)
print(f"  QW fuer 50 °C Endwert: {QW:.4f} W; T_inf = thU + QW/kA = {thU + QW/kA:.2f}")
print(f"  gleicher Waermer, kA halb: T_inf = {thU + QW/(kA/2):.2f} °C; tau = {CG/(kA/2)/60:.1f} min (statt {CG/kA/60:.1f})")
print(f"  gleicher Waermer, doppelte Fuellung (gleiches kA): T_inf = {thU + QW/kA:.2f} °C; tau = {2*CG/kA/60:.1f} min")
print(f"  gleicher Waermer, Raum 15 °C: T_inf = {15 + QW/kA:.2f} °C")
# Kaffee mit Waermer nach 45 min aus werte
print("  th_w60 (45 min auf dem Waermer) aus werte:", w.get("th_w60"))
