<!-- Kaffee-Aufgabe, Tutorium 5, überarbeitet am 08.11.2026 (Deckel, Teil a1 Annahmen). Eingabe für baue_docx.py.
     Zahlen stehen als Platzhalter in eckigen Doppelklammern und werden von einsetzen.py aus werte.py gefüllt.
     Zweige: Marke A steht nur in Zweig A (ohne die Buch-Erkenntnisse), Marke B nur in Zweig B (mit ihnen,
     gelb hinterlegt). Fassung 3 (Auswahl der TL vom 08.11.2026) wählt je Kennung über auswahl.py;
     Z1 bis Z3 sind Vorschläge der TL. Gestaltungsregel G1: minimalistisch und überblickbar.
     Fassung vom 15.12.2026 (Rückmeldung der TL): Marken T1 bis T18.
     Fassung vom 16.12.2026 (Astra-Gegenprüfung): Marken D1 bis D17, in der markierten Fassung gelb.
     Badewanne (bisher i) gestrichen, bisheriger Teil j heißt jetzt i.
     Nicht diese Datei bauen, sondern die erzeugten kaffee_eingabe_*.md. -->

# Tutorium 5: Wärmebilanzen (instationär, global)
⟪B#MARK:

::: hinweis
Markierte Fassung zur Durchsicht: Gelb hinterlegt ist, was sich nach der Astra-Gegenprüfung (Entscheidungen vom 16.12.2026) geändert hat ([D4] bis [D15]). Nicht markiert sind die Zeilen der Selbstkontrolle (b3, g, h) und die Lösung. Alle Änderungen mit Wortlaut stehen in AENDERUNGEN_2026-12-16.md.
:::
⟫
## Grundlagen: instationäre globale Energiebilanz

::: {.theorie abstand="4 4" zeile=1.35}
![](grafik/Bilanzformen_kompakt_3_instationaer_global.png){.rechts width=8cm}

::: links
Mit einer Energiebilanz lassen sich zeitliche Temperaturverläufe bestimmen. Global heißt: Der Bilanzraum umfasst den ganzen Inhalt, etwa einer Tasse. Achten Sie darauf, wo Wärme- und Enthalpieströme ein- und austreten.

Hier nehmen wir an, dass der Inhalt ideal durchmischt ist. Dann genügt eine Temperatur $T(t)$ für den ganzen Inhalt. Die Energiebilanz lautet:
:::

::: unter-bild
:::

$$\frac{dU}{dt} = \dot{H}_{zu} - \dot{H}_{ab} + \dot{Q}_{zu} - \dot{Q}_{ab} + \dot{Q}_{KV} \tag{*} \label{gl:bilanz}$$

::: {.satz abstand="2 2" zeile=1.35}
- $\dot{H}_{zu}$, $\dot{H}_{ab}$: Enthalpieströme, also Energie, die mit Stoff über die Grenze strömt. Ohne Stoffstrom entfallen sie (Vorlesung 05, Folie 8).
- $\dot{Q}_{zu}$, $\dot{Q}_{ab}$: Wärmeströme über die Grenze.
- $\dot{Q}_{KV}$: Wärmestrom, der im Inneren durch Umwandlung entsteht, etwa durch eine Reaktion (innere Wärmequelle).
:::

Für einen inkompressiblen Inhalt mit konstanten Stoffdaten gilt $dU = m c_p dT$. Ohne Stoffströme, Arbeit und innere Quellen gilt über eine Zeitspanne $m c_p \Delta T = \Delta U = Q_{zu} - Q_{ab}$.

Die Wärmeabgabe an die Umgebung beschreibt der Wärmedurchgang:

$$\dot{Q}_{ab} = kA (T - T_u) \tag{*} \label{gl:kA}$$

$kA$ (in $\frac{W}{K}$) ist das Produkt aus Wärmedurchgangskoeffizient $k$ und Fläche $A$. Es fasst alle Wege nach außen zusammen.

**Lösungsweg:** Eingesetzt entsteht eine DGL erster Ordnung in der Zeit. Sie hat die Form aus der Formelsammlung (Nr. 5.1, mit $y = T$ und $x = t$):

$$\frac{dT}{dt} + a T = b \quad \Rightarrow \quad T(t) = \frac{b}{a} + C e^{-a t} \tag{*} \label{gl:form}$$

Die Konstante $C$ folgt aus der Anfangsbedingung $T(t = 0) = T_0$. Für $a > 0$ nähert sich $T$ dem stationären Endwert $b/a$. Hier ist $a$ ein Koeffizient, nicht die Temperaturleitfähigkeit aus der Skizze.
:::

::: {.kasten titel="Lernziele"}
Nach diesem Tutorium können Sie …

::: {.satz abstand="5 5" zeile=1.2}

- eine instationäre globale Energiebilanz aufstellen, mit Anfangsbedingungen lösen und daraus Temperaturen, Zeiten und stationäre Endwerte berechnen⟪B#T1: und an der Lösung ablesen, wovon sie abhängen⟫.
- Temperaturverläufe über den Ort und über die Zeit qualitativ skizzieren.
- für ein Modell selbst sinnvolle Annahmen treffen, sie begründen und einschätzen, wo sie an ihre Grenzen kommen.
⟪B#B03:- mit der Energiebilanz beurteilen, ob es bei kalter und bei erwärmter Milch auf den Zeitpunkt der Zugabe ankommt.
⟫⟪A#B05:- $kA$ aus einer Messung bestimmen und Abweichungen zwischen der Vorhersage des Modells und Ihren Messwerten (Versuch und Simulationstool) mit den Annahmen des Modells begründen.
⟫⟪B#B05:- $kA$ aus einer Messung bestimmen, Ihre Rechnung mit Messung und Simulation vergleichen und Abweichungen mit den Annahmen des Modells begründen.
⟫- ein Experiment entwerfen, das eine im Modell vernachlässigte Größe bestimmt.
:::
:::

### Aufgabe 1: Kaffee mit Milch

**[Ausgangssituation:]{.underline}**

Sonntagmorgen in der WG-Küche: Sie haben Filterkaffee gekocht und zwei gleiche Tassen mit je ⟦VK⟧ ml gefüllt, für sich und Ihren Mitbewohner. Das Telefon klingelt. Ihr Mitbewohner gibt sofort Milch in Tasse 1. Sie geben Ihre Milch erst nach dem Telefonat in Tasse 2, nach ⟦dauer⟧ Minuten. Beide Portionen kommen direkt aus dem Kühlschrank. Beide Tassen stehen mit Deckel nebeneinander. Nach 10 Minuten misst Ihr Mitbewohner die Temperatur des schwarzen Kaffees in Tasse 2. Den Messwert finden Sie unter „Gegeben“.

![Die beiden Tassen mit Deckel](grafik/Abb1_Kaffee_Deckel.png){#abb:tassen width=13cm}

::: seitenumbruch
:::

**Vorab-Frage:** Ihr Mitbewohner meint: „Ob man die Milch sofort oder später hineingießt, ist egal. Die Energie bleibt ja erhalten.“ Welcher Milchkaffee ist nach ⟦dauer⟧ Minuten wärmer, sobald auch Tasse 2 ihre Milch hat? Kreuzen Sie Ihre Vermutung an und begründen Sie sie in einem Satz, bevor Sie rechnen.⟪B#B01: In e3) kommen Sie darauf zurück.⟫
⟪B#B01:

::: zentriert
[**☐ Tasse 1    ☐ Tasse 2    ☐ beide gleich warm**]{.gross}
:::

Begründung: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
⟫

::: {.satz abstand="6 0"}
**[Gegeben:]{.underline}**
:::

::: {.tabelle breiten="4.4 3.6 4.4 3.6" linie_nach_spalte=2 gruppen=ja kompakt=ja}
|                          |                                   |                        |                                  |
|:-------------------------|:----------------------------------|:-----------------------|:---------------------------------|
| **Kaffee**               |                                   | **Milch**              |                                  |
| Volumen                  | $V_K = ⟦VK⟧ml$                    | Volumen                | $V_M = ⟦VM⟧ml$                   |
| Dichte                   | $\rho_K = 1000\frac{kg}{m^3}$     | Dichte                 | $\rho_M = 1030\frac{kg}{m^3}$    |
| Spez. Wärmekapazität     | $c_{p,K} = 4,18\frac{kJ}{kgK}$    | Spez. Wärmekapazität   | $c_{p,M} = 3,94\frac{kJ}{kgK}$   |
| Anfangstemperatur        | $\vartheta_{K,0} = ⟦thK0⟧°C$      | Temperatur             | $\vartheta_M = ⟦thM⟧°C$          |
| **Umgebung**             |                                   | **Messung in Tasse 2** |                                  |
| Temperatur               | $\vartheta_u = ⟦thU⟧°C$           | nach 10 min            | $\vartheta_K(10min) = ⟦mess⟧°C$  |
| **Teil g**               |                                   | **Teil h**             |                                  |
| erwärmte Milch           | $\vartheta_{M,w} = ⟦Mh⟧°C$        | Trinktemperatur        | $\vartheta_{Tr} = ⟦trink⟧°C$     |
:::

::: {.satz abstand="20 6"}
**[Gesucht:]{.underline}**
:::

Welcher Milchkaffee ist nach ⟦dauer⟧ Minuten wärmer, und warum?

⟪A#B02:Die Teile a bis f bauen aufeinander auf; in g übertragen Sie die Frage auf erwärmte Milch, h und i gehen über die Ausgangsfrage hinaus.⟫⟪B#T2:**Der Weg:** Annahmen und Mischtemperatur (**a**), Gleichung für das Abkühlen (**b**, **c**), $kA$ aus der Messung (**d**), Temperaturen nach ⟦dauer⟧ Minuten (**e**), Erklärung mit den abgegebenen Wärmen (**f**). Danach übertragen Sie das Gelernte in drei Abschnitten: erwärmte Milch (**g**), Tassenwärmer (**h**), ohne Deckel (**i**).⟫

::: hinweis
Rechnen Sie allgemein und setzen Sie Zahlenwerte erst zum Schluss ein. Zeiten gehen in Sekunden in die Rechnung ein. Temperaturdifferenzen sind in K und °C gleich. Werte in °C heißen auf dem Blatt $\vartheta$.<!-- kontrolle -->⟪B#Z2: Annahmen, Ergebnisse und häufige Fehler stehen ⟫⟪B#D4:in der Selbstkontrolle am Ende⟫⟪B#Z2:: erst rechnen, dann vergleichen.⟫<!-- /kontrolle -->
:::

a1) Nennen Sie mindestens vier Annahmen für die Energiebilanzen beider Tassen. Begründen Sie jede kurz mit der Situation.

::: {.ergebnis .links}
Für alle weiteren Teile gelte:

1. Der Tasseninhalt sei ideal durchmischt; die Milch mische sich sofort und ohne Wärmeverlust.
2. Unter dem Deckel entweiche kein Wasserdampf; die Masse des Inhalts bleibe konstant.
3. Die Wärme gehe über Wand, Boden und Deckel an die Umgebung; die gesamte Wärmeabgabe sei $\dot{Q}_{ab} = kA (T - T_u)$ mit konstantem $kA$.
4. Die Umgebungstemperatur sei konstant.
5. Die Wärmekapazität von Tasse und Deckel sei vernachlässigbar.
6. Kaffee (Stoffdaten von Wasser) und Milch seien inkompressibel ($c_p = c_v$), ihre Stoffdaten konstant.
:::

a2) Bestimmen Sie mit einer Energiebilanz um Kaffee und Milch die Mischtemperatur $\vartheta_{1,0}$ direkt nach dem Zugießen der Milch in Tasse 1.⟪B#B04: Welche Annahmen aus a1) nutzen Sie dabei?⟫

::: ergebnis
$\vartheta_{1,0} = ⟦th10⟧°C$
:::

::: loesung
a1) Begründung und Grenze jeder Annahme; vier mit Begründung genügen.

- *Ideal durchmischt:* Umrühren gleicht Unterschiede im Kaffee aus; der größte Temperaturabfall liegt außen in der Luft (b2). Nur so hat jede Tasse eine Temperatur $T(t)$, und die globale Bilanz gilt.
- *Mischen sofort und ohne Wärmeverlust:* Das Zugießen dauert Sekunden, das Abkühlen viele Minuten (Zeitkonstante etwa ⟦tauG⟧ min, Teil d).
- *Kein Dampf entweicht:* Der Deckel hält den Dampf zurück; was unter dem Deckel kondensiert, tropft zurück. Ohne Deckel käme ein Enthalpiestrom des Dampfes hinzu (Teil i).
- *Wärmeabgabe $kA (T - T_u)$ mit konstantem $kA$:* Konvektion und Strahlung wachsen mit der Temperaturdifferenz. In Wirklichkeit hängt $kA$ leicht von der Temperatur ab (Experiment 4). Ob $kA$ für beide Tassen gleich ist, prüfen Sie in d).
- *Umgebungstemperatur konstant:* Die abgegebenen höchstens rund ⟦Q_rund⟧ kJ würden selbst die Luft einer kleinen Küche (50 m³) nur um etwa ⟦dT_luft⟧ K erwärmen; Wände und Möbel nehmen das meiste auf.
- *Wärmekapazität von Tasse und Deckel vernachlässigbar:* Die Tasse ist vorgewärmt und nimmt zu Beginn keine Wärme auf. Klein ist ihre Wärmekapazität aber nicht (⟦mTasse⟧ g Keramik: etwa ⟦C_Tasse⟧ J/K, rund ⟦C_Tasse_proz⟧ % von $m_K c_{p,K}$); diese Vereinfachung prüft das Experiment.
- *Stoffdaten konstant:* $c_p$ von Wasser ändert sich zwischen 20 und 80 °C um weniger als 1 %.

Nicht sinnvoll sind zum Beispiel „keine Wärmeverluste“ (dann bliebe der Kaffee heiß), „Strahlung vernachlässigen“ oder „Tasse ideal isoliert“: Strahlung und Wärmeleitung durch die Wand stecken in $kA$.

a2) Energiebilanz um Kaffee und Milch zusammen (geschlossenes System, keine Wärmeabgabe während des Mischens): Die innere Energie bleibt gleich, $U_{nachher} = U_{vorher}$.⟪B#B04: Genutzt werden die Annahmen 1 (ideal durchmischt, Mischen ohne Wärmeverlust), 5 (die Tasse nimmt beim Mischen keine Wärme auf) und 6 (Stoffdaten konstant).⟫

$$m_K c_{p,K} (T_{1,0} - T_{K,0}) + m_M c_{p,M} (T_{1,0} - T_M) = 0 \tag{*}$$

Mit $m_K = \rho_K V_K = ⟦mK⟧kg$ und $m_M = \rho_M V_M = ⟦mM⟧kg$ ist $m_K c_{p,K} = ⟦CK⟧\frac{J}{K}$ und $m_M c_{p,M} = ⟦CM⟧\frac{J}{K}$. Umstellen nach $T_{1,0}$:

$$T_{1,0} = \frac{m_K c_{p,K} T_{K,0} + m_M c_{p,M} T_M}{m_K c_{p,K} + m_M c_{p,M}} \tag{*} \label{gl:mischen}$$
$$T_{1,0} = \frac{⟦CK⟧\frac{J}{K} \cdot ⟦TK0⟧K + ⟦CM⟧\frac{J}{K} \cdot ⟦TM⟧K}{⟦CG⟧\frac{J}{K}} = ⟦T10⟧K = ⟦th10⟧°C$$
:::

⟪B#D13:

::: uebergang
Jetzt kühlen beide Tassen ab. In Tasse 1 ist Milchkaffee, in Tasse 2 bis zum Zugießen schwarzer Kaffee.
:::
⟫

b1) Zeichnen Sie in @abb:tassen den Bilanzraum um den Inhalt von Tasse 1 während des Abkühlens ein und kennzeichnen Sie alle Energieströme über seine Grenze.

b2) Skizzieren Sie qualitativ den Temperaturverlauf zu einem festen Zeitpunkt vom Inneren der Tasse durch die Tassenwand bis in die Umgebung. Woran erkennen Sie die Annahme „ideal durchmischt“?
⟪A#T4:

b3) Vereinfachen Sie die allgemeine Energiebilanz @gl:bilanz zur instationären globalen Energiebilanz für den Inhalt einer Tasse und begründen Sie mit den Annahmen aus a1), welche Terme entfallen.
⟫⟪B#T4:

b3) Vereinfachen Sie die allgemeine Energiebilanz @gl:bilanz für das Abkühlen, also für die Zeit, in der keine Milch zugegossen wird: Streichen Sie jeden Term, der dabei null ist, und begründen Sie das mit den Annahmen aus a1). Setzen Sie dann $dU = m c_p dT$ und @gl:kA ein.⟫⟪B#D12: Welcher Term in @gl:bilanz erfasst Milch beim Eintritt in die Tasse? Warum fehlt er hier?⟫

::: ergebnis
$$m c_p \frac{dT}{dt} = -kA (T - T_u)$$

Zugießen: $\dot{H}_{zu}$, nur wenige Sekunden lang; es ist das Mischen aus a2) und e3).
:::

::: loesung
b1) Bilanzraum ist der Inhalt von Tasse 1 (Kaffee und Milch, dazu der Luftraum unter dem Deckel), knapp innerhalb von Wand, Boden und Deckel. Über seine Grenze geht nur der Wärmestrom $\dot{Q}_{ab}$ an die Umgebung, durch Wand, Boden und Deckel; Stoff tritt weder ein noch aus (Verdunstung und Kondensation unter dem Deckel bleiben im Bilanzraum). Die Wärmekapazität der Luft ist vernachlässigbar.

![Bilanzraum um den Inhalt von Tasse 1](grafik/AbbL1_Bilanzraum_Deckel.png){#abb:bilanzraum width=7cm}

b2) Im Inhalt ist die Temperatur überall gleich (waagerechte Linie): Das ist die Annahme „ideal durchmischt“ und die Voraussetzung der globalen Bilanz. An der Innenseite der Wand fällt die Temperatur in einer dünnen Grenzschicht wenig ab, in der Wand linear (Wärmeleitung), in der Luftgrenzschicht außen am stärksten, bis auf $\vartheta_u$; außen liegt der größte Wärmewiderstand. Ohne Umrühren bildet sich auch im Kaffee ein Temperaturgefälle zur Wand (gestrichelt).

![Temperaturverlauf von der Tassenmitte bis in die Umgebung](grafik/AbbL4_Profil.png){#abb:profil width=10cm}

b3) In der allgemeinen Energiebilanz @gl:bilanz entfallen $\dot{H}_{zu} = \dot{H}_{ab} = 0$ (beim Abkühlen geschlossenes System: Deckel, kein Dampf entweicht, keine Milch fließt zu), $\dot{Q}_{zu} = 0$ (der gesamte Austausch mit der Umgebung steckt in $\dot{Q}_{ab}$) und $\dot{Q}_{KV} = 0$ (keine Wärmequelle im Inhalt). Mit $dU = m c_p dT$ und $\dot{Q}_{ab} = kA (T - T_u)$ folgt:

$$m c_p \frac{dT}{dt} = -kA (T - T_u) \tag{*} \label{gl:dgl}$$

Für $T > T_u$ ist die rechte Seite negativ, der Inhalt kühlt ab. Für Tasse 1 ist $m c_p = m_K c_{p,K} + m_M c_{p,M}$, für den schwarzen Kaffee in Tasse 2 bis zum Zugießen $m c_p = m_K c_{p,K}$.⟪B#Z1: Genutzt werden die Annahmen 1 (eine Temperatur $T(t)$), 2 (keine Enthalpieströme), 3 (Wärmeabgabe), 5 (nur der Inhalt speichert) und 6 ($dU = m c_p dT$).⟫
⟪B#T4:

Das Zugießen der Milch ist ein Stoffstrom über die Grenze, also ein Enthalpiestrom $\dot{H}_{zu}$. Er fließt nur wenige Sekunden. Über diese Sekunden summiert, kommt die Enthalpie der Milch zur inneren Energie des Inhalts hinzu, $\int \dot{H}_{zu} dt = m_M h_M$; die Wärmeabgabe ist in dieser kurzen Zeit vernachlässigbar. Für eine Flüssigkeit gilt näherungsweise $h \approx u$ (der Druckanteil $p v$ in $h = u + p v$ ist vernachlässigbar klein), und es folgt die Mischungsbilanz aus a2). Deshalb rechnet das Blatt das Zugießen als Sprung (a2, e3) und die Zeit davor und danach mit der DGL.
⟫
:::

c1) Bringen Sie die Bilanz aus b3) in die Form $\frac{dT}{dt} + a T = b$ und geben Sie $a$ und $b$ an.

::: ergebnis
$a = \frac{kA}{m c_p}, \qquad b = \frac{kA}{m c_p} T_u$
:::

⟪A#T5:

c2) Wie lautet die Anfangsbedingung für jede Tasse? Lösen Sie die DGL mit der Formelsammlung (Nr. 5.1) oder durch Trennung der Variablen.
⟫⟪B#T5:

c2) Ziel ist eine Formel $T(t)$, mit der Sie die Temperatur ⟫⟪B#D12:während des Abkühlens⟫⟪B#T5: berechnen. Lösen Sie dazu die DGL mit der Formelsammlung (Nr. 5.1) oder durch Trennung der Variablen. Die Konstante $C$ folgt aus der Anfangsbedingung, der Temperatur zu Beginn des Abkühlens: $T(t = 0) = T_0$. Welches $T_0$ gilt für Tasse 1, welches für den schwarzen Kaffee in Tasse 2?
⟫

::: ergebnis
$$T(t) = T_u + (T_0 - T_u) \cdot \exp\left(-\frac{kA}{m c_p} t\right)$$

Tasse 1: $T_0 = T_{1,0}$; Tasse 2 (schwarz): $T_0 = T_{K,0}$
:::

c3) Welche Temperatur stellt sich nach sehr langer Zeit ($t \to \infty$) ein⟪A#T6:, und warum?⟫⟪B#T6:? Begründen Sie mit der DGL aus b3): Was gilt für $dT/dt$, wenn sich die Temperatur nicht mehr ändert?⟫

::: ergebnis
$T(t \to \infty) = T_u$, denn dann ist $dT/dt = 0$.
:::

::: loesung
c1) Division durch $m c_p$ und Umstellen:

$$\frac{dT}{dt} + \frac{kA}{m c_p} T = \frac{kA}{m c_p} T_u \tag{*}$$
$$a = \frac{kA}{m c_p}, \qquad b = \frac{kA}{m c_p} T_u$$

c2) Anfangsbedingung: $T(t = 0s) = T_0$, die Temperatur zu Beginn des Abkühlens: für Tasse 1 $T_0 = T_{1,0}$ (nach dem Zugießen, a2), für den schwarzen Kaffee in Tasse 2 $T_0 = T_{K,0}$.⟪B#T5: Wozu? Die allgemeine Lösung beschreibt alle denkbaren Abkühlkurven zugleich, je eine für jeden Wert von $C$. Erst die Temperatur zu Beginn wählt die Kurve der jeweiligen Tasse aus.⟫ Allgemeine Lösung nach Formelsammlung Nr. 5.1:

$$T(t) = \frac{b}{a} + C e^{-a t} = T_u + C \cdot \exp\left(-\frac{kA}{m c_p} t\right) \tag{*}$$

Aus der Anfangsbedingung folgt $T_0 = T_u + C$, also $C = T_0 - T_u$:

$$T(t) = T_u + (T_0 - T_u) \cdot \exp\left(-\frac{kA}{m c_p} t\right) \tag{*} \label{gl:tt}$$

Gleichwertig durch Trennung der Variablen: $\int_{T_0}^{T} \frac{dT}{T - T_u} = -\frac{kA}{m c_p} \int_{0}^{t} dt$, also $\ln\frac{T - T_u}{T_0 - T_u} = -\frac{kA}{m c_p} t$.

⟪A#T6:c3) Für $t \to \infty$ geht die e-Funktion gegen null, $T$ nähert sich dem stationären Endwert $b/a = T_u$. Begründung mit der Bilanz: Stationär ist $dT/dt = 0$, also $kA (T - T_u) = 0$ und $T = T_u$. Solange der Inhalt wärmer als die Umgebung ist, gibt er Wärme ab und kühlt weiter ab.⟫⟪B#T6:c3) Mit der DGL: Ändert sich die Temperatur nicht mehr, ist $dT/dt = 0$. Aus b3) folgt dann $kA (T - T_u) = 0$, also $T = T_u$. Physikalisch: Solange der Inhalt wärmer als die Umgebung ist, gibt er Wärme ab und kühlt weiter ab; erst bei $T = T_u$ treibt nichts mehr den Wärmestrom. Dasselbe zeigt die Lösung aus c2): Für $t \to \infty$ geht die e-Funktion gegen null, $T$ nähert sich dem stationären Endwert $b/a = T_u$. Den schnellen Weg über $dT/dt = 0$ nutzen Sie in h2) wieder.⟫
:::
⟪B#T7:

::: uebergang
Die Gleichung steht, für Zahlen fehlt noch $kA$.
:::
⟫

d) Bestimmen Sie $kA$ aus der Messung in Tasse 2. Welche Annahme brauchen Sie, um diesen Wert auch für Tasse 1 zu verwenden? Ist sie plausibel?

::: ergebnis
$kA = ⟦kA⟧\frac{W}{K}$
:::

::: loesung
d) Lösung @gl:tt für den schwarzen Kaffee ($m c_p = m_K c_{p,K}$, $T_0 = T_{K,0}$) nach $kA$ umstellen und die Messung einsetzen ($t = 600s$):

$$kA = -\frac{m_K c_{p,K}}{t} \ln\frac{T_K(t) - T_u}{T_{K,0} - T_u} \tag{*}$$
$$kA = -\frac{⟦CK⟧\frac{J}{K}}{600s} \ln\frac{⟦d_mess⟧K}{⟦dK0i⟧K} = ⟦kA⟧\frac{W}{K}$$

Annahmen für Tasse 1: Beide Tassen und Deckel sind baugleich, und $kA$ ist mit und ohne Milch gleich. Das stimmt nur grob: Mit Milch steht der Inhalt höher (bei ⟦dTasse⟧ cm Innendurchmesser ⟦h_G⟧ statt ⟦h_K⟧ cm). Die Wärme abgebende Fläche und damit $kA$ sind also bis zu etwa ⟦kA_mehr⟧ % größer, der Unterschied in e3) sinkt dann auf etwa ⟦dT_kAm⟧ K. Für die Frage ist das unkritisch: Erst ein um ⟦kA_kipp⟧ % größeres $kA$ in Tasse 1 würde die Aussage aus e) umdrehen.

Zur Einordnung: $m c_p / kA$ ist die Zeitkonstante der Abkühlung, ⟦tauK⟧ min ohne und ⟦tauG⟧ min mit Milch. Bezogen auf rund ⟦A⟧ cm² Oberfläche ist $kA/A \approx ⟦kAA⟧\frac{W}{m^2 K}$, ein typischer Wert für freie Konvektion und Strahlung.
:::
⟪B#D5:

::: uebergang
Nach ⟦dauer⟧ Minuten endet das Telefonat. Noch ist Tasse 2 schwarz.
:::
⟫

e1) Berechnen Sie die Temperatur $\vartheta_1$ in Tasse 1 nach ⟦dauer⟧ Minuten.

::: ergebnis
$\vartheta_1 = ⟦th1⟧°C$
:::

e2) Berechnen Sie die Temperatur $\vartheta_K(⟦dauer⟧min)$ des schwarzen Kaffees in Tasse 2 nach ⟦dauer⟧ Minuten.

::: ergebnis
$\vartheta_K(⟦dauer⟧min) = ⟦th2K⟧°C$
:::

e3) Berechnen Sie die Mischtemperatur $\vartheta_2$ in Tasse 2 direkt nach dem Zugießen der Milch. Welcher Milchkaffee ist wärmer?⟪B#B06: Passt das zu Ihrem Kreuz und Ihrer Begründung?⟫

::: ergebnis
$\vartheta_2 = ⟦th2⟧°C$
:::

::: loesung
e1) Tasse 1: Anfangsbedingung $T(0s) = T_{1,0}$ und $m c_p = m_K c_{p,K} + m_M c_{p,M} = ⟦CG⟧\frac{J}{K}$ in @gl:tt:

$$T_1 = T_u + (T_{1,0} - T_u) \cdot \exp\left(-\frac{kA t}{m_K c_{p,K} + m_M c_{p,M}}\right) \tag{*}$$
$$T_1 = ⟦TU⟧K + ⟦d_10⟧K \cdot \exp\left(-\frac{⟦kA⟧\frac{W}{K} \cdot ⟦dauer_s⟧s}{⟦CG⟧\frac{J}{K}}\right)$$
$$T_1 = ⟦TU⟧K + ⟦d_10⟧K \cdot ⟦eG⟧ = ⟦T1⟧K = ⟦th1⟧°C$$

e2) Tasse 2 bis zum Zugießen: Anfangsbedingung $T(0s) = T_{K,0}$ und $m c_p = m_K c_{p,K} = ⟦CK⟧\frac{J}{K}$:

$$T_K(⟦dauer⟧min) = T_u + (T_{K,0} - T_u) \cdot \exp\left(-\frac{kA t}{m_K c_{p,K}}\right) \tag{*}$$
$$T_K(⟦dauer⟧min) = ⟦TU⟧K + ⟦dK0⟧K \cdot ⟦eK⟧ = ⟦T2K⟧K = ⟦th2K⟧°C$$

e3) Mischen wie in a2), jetzt mit $T_K(⟦dauer⟧min)$ statt $T_{K,0}$:

$$T_2 = \frac{m_K c_{p,K} T_K(⟦dauer⟧min) + m_M c_{p,M} T_M}{m_K c_{p,K} + m_M c_{p,M}} \tag{*}$$
$$T_2 = \frac{⟦CK⟧\frac{J}{K} \cdot ⟦T2K⟧K + ⟦CM⟧\frac{J}{K} \cdot ⟦TM⟧K}{⟦CG⟧\frac{J}{K}} = ⟦T2⟧K = ⟦th2⟧°C$$

Tasse 1 ist um ⟦dT⟧ K wärmer. Beim Zugießen sinkt die Temperatur in Tasse 2 nur um ⟦sprung_e⟧ K, in Tasse 1 (a2) um ⟦sprung_a⟧ K, weil der Kaffee dann der Milch näher ist. Trotzdem ist Tasse 2 am Ende kälter; warum, zeigt Teil f.⟪B#B06: Zur Vorab-Frage: Häufige Vermutungen sind „gleich warm“ (die Energie bleibt erhalten) und „Tasse 2“ (der schwarze Kaffee bleibt heißer, und der Sprung beim Zugießen ist kleiner); warum beide nicht zutreffen, zeigt Teil f.⟫
:::
⟪B#B09:

::: {.nebeneinander bild="grafik/QR_Kaffee_Simulation.png" breite=2.4cm bildseite=links}
⟫⟪B#D15:**Simulation zu e, g4 und g5:**⟫⟪B#B09: Die Seite rechnet mit den Werten dieses Blatts. Sie zeigt beide Tassen und die abgegebene Wärme.

**Stimmt die Simulation mit Ihrer Rechnung überein, ist nur die Rechnung bestätigt, nicht das Modell. Das prüft nur das Experiment.**
:::
⟫
⟪B#D13:

::: uebergang
Wie passt Ihr Ergebnis aus e3) zur Energieerhaltung?
:::
⟫

f1) Berechnen Sie die Wärmen $Q_1$ und $Q_2$ (positiv), die jeder Tasseninhalt in den ⟦dauer⟧ Minuten an die Umgebung abgibt.

::: ergebnis
$Q_1 = ⟦Q1⟧kJ, \qquad Q_2 = ⟦Q2⟧kJ$
:::
⟪A#T10:

f2) Bilanzieren Sie für jede Tasse Kaffee und Milch zusammen, auch vor der Zugabe. Drücken Sie $\vartheta_1 - \vartheta_2$ durch $Q_2 - Q_1$ aus.
⟫⟪B#D10:

f2) Zeigen Sie durch Subtraktion zweier Energiebilanzen:

$$\vartheta_1 - \vartheta_2 = \frac{Q_2 - Q_1}{m_K c_{p,K} + m_M c_{p,M}}$$

Tipp: Zählen Sie zu jedem Kaffee von Anfang an seine Milch; die zweite Portion bleibt bis zum Zugießen im Kühlschrank. Was fällt beim Subtrahieren weg?
⟫

::: ergebnis
$\vartheta_1 - \vartheta_2 = ⟦dT⟧K$
:::

f3) ⟪A#B08:Wo liegt der Denkfehler Ihres Mitbewohners?⟫⟪B#B08:Was stimmt an der Aussage Ihres Mitbewohners, und wo liegt der Denkfehler?⟫
⟪B#B07:

f4) Hätten Sie die Vorab-Frage auch ohne Exponentialfunktion entscheiden können? Fassen Sie in zwei Sätzen zusammen, wovon die abgegebene Wärme abhängt und was daraus für den Zeitpunkt der Milch folgt.
⟫

::: loesung
f1) Ohne Arbeit und bei konstanter Masse ist die abgegebene Wärme gleich der Abnahme der inneren Energie während des Abkühlens. In Tasse 2 kühlt in der Wartezeit nur der Kaffee ab; die Milch steht noch im Kühlschrank und gehört nicht zum Tasseninhalt.

$$Q_1 = (m_K c_{p,K} + m_M c_{p,M}) (T_{1,0} - T_1) = ⟦CG⟧\frac{J}{K} \cdot ⟦dQ1⟧K = ⟦Q1⟧kJ \tag{*}$$
$$Q_2 = m_K c_{p,K} (T_{K,0} - T_K(⟦dauer⟧min)) = ⟦CK⟧\frac{J}{K} \cdot ⟦dQ2⟧K = ⟦Q2⟧kJ \tag{*}$$

f2) Bilanzraum je Tasse: Kaffee und die zugehörige Milch zusammen, von Anfang an. Für jede Tasse gilt über die ganze Zeit: Energie am Ende gleich Energie am Anfang minus abgegebene Wärme. Für Tasse 2 gehört also auch die Milch im Kühlschrank dazu; sie bleibt dort bei $T_M$, ihre innere Energie ändert sich nicht, sie gibt nichts an den Raum ab. Beide Systeme starten mit derselben inneren Energie $U_{an} = m_K c_{p,K} T_{K,0} + m_M c_{p,M} T_M$ (bis auf denselben Bezugswert; das Mischen ändert $U$ nicht). Am Ende enthalten beide dieselben Massen mit einer Temperatur. Zwei Bilanzen, eine je Tasse:

$$(m_K c_{p,K} + m_M c_{p,M}) T_1 = U_{an} - Q_1, \qquad (m_K c_{p,K} + m_M c_{p,M}) T_2 = U_{an} - Q_2 \tag{*}$$

Zieht man die zweite von der ersten ab, fällt $U_{an}$ heraus:

$$(m_K c_{p,K} + m_M c_{p,M}) (T_1 - T_2) = Q_2 - Q_1 \tag{*}$$
$$T_1 - T_2 = \frac{Q_2 - Q_1}{m_K c_{p,K} + m_M c_{p,M}} = \frac{⟦dQ⟧kJ}{⟦CG⟧\frac{J}{K}} = ⟦dT⟧K$$

Der Temperaturunterschied entsteht also allein dadurch, dass Tasse 2 mehr Wärme abgegeben hat.

f3) ⟪A#B08:Der Denkfehler liegt im Schluss vom Mischen auf die ganze Wartezeit. Beim Mischen bleibt die Energie zwar erhalten (a2), und über die Wartezeit bleibt die Energie von Tasseninhalt und Umgebung zusammen erhalten. Der Tasseninhalt allein ist aber kein abgeschlossenes System: Er gibt Wärme an die Umgebung ab, und wie viel, hängt vom Temperaturverlauf ab, denn $\dot{Q}_{ab} = kA (T - T_u)$ wächst mit der Temperatur.⟫⟪B#B08:Richtig ist: Beim Mischen bleibt die Energie erhalten (a2), und über die Wartezeit bleibt die Energie von Tasseninhalt und Umgebung zusammen erhalten. Der Denkfehler ist der Schluss, deshalb sei der Zeitpunkt egal: Der Tasseninhalt ist kein abgeschlossenes System, er gibt Wärme an die Umgebung ab, und wie viel, hängt vom Temperaturverlauf ab, denn $\dot{Q}_{ab} = kA (T - T_u)$ wächst mit der Temperatur.⟫ Der schwarze Kaffee in Tasse 2 ist die ganze Wartezeit heißer als Tasse 1 (Wärmestrom zu Beginn ⟦Qd2⟧ W gegenüber ⟦Qd1⟧ W; die Kurven schneiden sich erst nach etwa ⟦t_schnitt⟧ min, @abb:verlauf) und gibt deshalb mehr Wärme ab. Wärme ist eine Prozessgröße: Wie viel abgegeben wird, entscheidet der Ablauf. Merksatz: Wer heißer ist, gibt mehr Wärme ab; kalte Milch deshalb sofort hinein.

![Temperaturverlauf beider Tassen](grafik/AbbL2_Verlauf.png){#abb:verlauf width=13cm}

So liest man @abb:verlauf: Die abgegebene Wärme ist $Q = \int kA (T - T_u) dt$, also $kA$ mal die Fläche zwischen Kurve und Raumtemperatur. Die Kurve des schwarzen Kaffees liegt bis zum Zugießen über Tasse 1, ihre Fläche ist größer. Der Sprung beim Zugießen gibt keine Wärme ab, er verteilt nur die Energie auf mehr Masse.
⟪B#B07:

f4) Ja, ohne Exponentialfunktion, wenn man weiß, dass der schwarze Kaffee in Tasse 2 bis zum Zugießen wärmer bleibt als Tasse 1: Dann ist seine Temperaturdifferenz zur Umgebung größer, er gibt nach $\dot{Q}_{ab} = kA (T - T_u)$ mehr Wärme ab, und nach f2) ist Tasse 2 am Ende kälter. Dass er die ganze Wartezeit wärmer bleibt, ist plausibel (er startet ⟦sprung_a⟧ K wärmer und kühlt nur etwas schneller ab); sicher zeigt es erst die Rechnung (Schnittpunkt nach etwa ⟦t_schnitt⟧ min). Zusammenfassung: Die abgegebene Wärme hängt von der Temperaturdifferenz zur Umgebung während der ganzen Zeit ab. Kalte Milch senkt diese Differenz von Anfang an; deshalb kommt kalte Milch sofort hinein.
⟫
:::

⟪A#B09:

::: hinweis
Prüfen Sie Ihre Ergebnisse aus e und f mit dem Simulationstool (Werte dieses Blatts, Messwert nach 10 min: ⟦mess⟧ °C).
:::
⟫

⟪A#T11:

**Erwärmte Milch:** Am nächsten Tag wird jede Milchportion kurz vor dem Zugießen auf $\vartheta_{M,w}$ erwärmt. Sonst bleibt alles wie in a bis f.
⟫⟪B#T11:

::: {.teil titel="Erwärmte Milch"}
Am nächsten Tag erwärmt Ihr Mitbewohner jede Milchportion kurz vor dem Zugießen auf $\vartheta_{M,w}$. Sonst bleibt alles wie in a bis f: Tasse 1 bekommt die Milch sofort, Tasse 2 nach ⟦dauer⟧ Minuten.
:::
⟫

g1) Welche Tasse ist jetzt nach ⟦dauer⟧ Minuten wärmer? Sagen Sie es ohne Rechnung voraus und begründen Sie kurz.
⟪A#T12:

g2) Berechnen Sie $\vartheta_1$ und $\vartheta_2$ nach ⟦dauer⟧ Minuten.
⟫⟪B#T12:

g2) Berechnen Sie wie in e) beide Milchkaffees nach ⟦dauer⟧ Minuten: $\vartheta_1$ in Tasse 1 (Milch zu Beginn) und $\vartheta_2$ in Tasse 2 direkt nach dem Zugießen.
⟫

::: ergebnis
$\vartheta_1 = ⟦th1h⟧°C, \qquad \vartheta_2 = ⟦th2h⟧°C$
:::
⟪A#T13:

g3) Bei welcher Milchtemperatur sind beide Tassen nach ⟦dauer⟧ Minuten gleich warm?
⟫⟪B#T13:

g3) Bei welcher Milchtemperatur sind beide Milchkaffees nach ⟦dauer⟧ Minuten gleich warm? Dann ist es egal, ob die Milch sofort oder erst nach ⟦dauer⟧ Minuten hineinkommt.
⟫

::: hinweis
Der Unterschied $\vartheta_1 - \vartheta_2$ hängt linear von der Milchtemperatur ab. Sie kennen ihn aus e3) und g2).
:::

::: ergebnis
$\vartheta_{M,Kipp} = ⟦kipp⟧°C$
:::
⟪A#T14:

g4) Wie wirken die größere Wärmekapazität in Tasse 1 und die Milchtemperatur auf e3) und g2)? Formulieren Sie daraus eine Regel für Ihren Mitbewohner.
⟫⟪B#D8:

g4) Wovon hängt dieser Kipppunkt ab? Er ist ein gewichtetes Mittel der Temperatur des schwarzen Kaffees während der Wartezeit; späte Minuten zählen stärker. Sagen Sie mit c2) voraus, was halbes $kA$ bewirkt, und vermuten Sie, was doppelt so viel Milch bewirkt. Prüfen Sie beides getrennt im Simulationstool: jeweils von den Standardwerten aus, Zugabe und Ablesung bei ⟦dauer⟧ min. Bei welcher Milchtemperatur wechselt die Differenz das Vorzeichen?
⟫

::: ergebnis
Halbes $kA$: ⟦kipp_kA_halb⟧ °C, doppelte Milchmenge: ⟦kipp_VM200⟧ °C. Der Kipppunkt steigt mit heißerem Kaffee, mehr Kaffee und kleinerem $kA$, sinkt mit längerer Wartezeit; mehr Milch hebt ihn nur leicht.
:::
⟪B#D9:

g5) Ihr Mitbewohner möchte nach ⟦dauer⟧ min möglichst warm trinken. Wann raten Sie zur sofortigen Zugabe, wann zum Warten bis zum Schluss? Ist am Kipppunkt jeder Zeitpunkt gleich gut? Stellen Sie die Standardwerte ein und tippen Sie die Milchtemperatur aus g3) ins Zahlenfeld. Verschieben Sie nur die Zugabe auf 20 min und vergleichen Sie bei ⟦dauer⟧ min.
⟫

::: ergebnis
Milch unter dem Kipppunkt sofort, darüber ganz zum Schluss, nie dazwischen. Am Kipppunkt sind nur „sofort“ und „nach ⟦dauer⟧ Minuten“ gleich gut: Bei Zugabe nach 20 Minuten ist Tasse 2 nach ⟦dauer⟧ Minuten etwa ⟦d_kipp20⟧ K kälter.
:::

::: loesung
g1) Eine gute Vorhersage nennt beide Wirkungen: Die erwärmte Milch bringt ihre Wärme in Tasse 2 erst am Ende mit, in Tasse 1 geht ein Teil davon während der Wartezeit an die Umgebung (spricht für Tasse 2). Die größere Wärmekapazität von Tasse 1 spricht weiter für Tasse 1. Welche Wirkung überwiegt, entscheidet erst die Rechnung in g2); bei Milch mit 30 °C wäre Tasse 1 noch ⟦d30⟧ K wärmer. Häufig wird wie in e) Tasse 1 vorhergesagt.

g2) Rechnung wie in a2) und e), nur mit $T_{M,w} = ⟦T_Mh⟧K$ statt $T_M$:

$$T_{1,0} = \frac{m_K c_{p,K} T_{K,0} + m_M c_{p,M} T_{M,w}}{m_K c_{p,K} + m_M c_{p,M}} = ⟦T10h⟧K \tag{*}$$
$$T_1 = T_u + (T_{1,0} - T_u) \cdot ⟦eG⟧ = ⟦T1h⟧K = ⟦th1h⟧°C$$
$$T_2 = \frac{m_K c_{p,K} T_K(⟦dauer⟧min) + m_M c_{p,M} T_{M,w}}{m_K c_{p,K} + m_M c_{p,M}} = ⟦T2h⟧K = ⟦th2h⟧°C$$

Jetzt ist Tasse 2 um ⟦dTh⟧ K wärmer.

g3) Weil $\vartheta_1$ und $\vartheta_2$ linear von der Milchtemperatur abhängen, gilt das auch für ihren Unterschied: $⟦dT⟧K$ bei ⟦thM⟧ °C und $-⟦dTh⟧K$ bei ⟦Mh⟧ °C. Null wird er bei

$$\vartheta_{M,Kipp} = ⟦thM⟧°C + ⟦dMh⟧K \cdot \frac{⟦dT⟧K}{⟦dT⟧K + ⟦dTh⟧K} = ⟦kipp⟧°C$$

Geschlossen aus $T_1 = T_2$, mit $e_1 = \exp(-kA t/(m_K c_{p,K} + m_M c_{p,M})) = ⟦eG⟧$ und $e_K = \exp(-kA t/(m_K c_{p,K})) = ⟦eK⟧$:

$$\vartheta_{M,Kipp} = \vartheta_u + \frac{m_K c_{p,K} (\vartheta_{K,0} - \vartheta_u) (e_1 - e_K)}{m_M c_{p,M} (1 - e_1)} \tag{*}$$

⟪A#T14:

g4) Die Milch wirkt zweimal. Erstens macht sie Tasse 1 während der Wartezeit träger (größere Wärmekapazität bei gleichem $kA$); das spricht immer für „sofort“ (Anteil ⟦eff_kaffee⟧ K). Zweitens zählt die Temperatur der Milch gegenüber dem Raum: Kalte Milch senkt die Temperatur von Tasse 1 gleich zu Beginn; Tasse 1 gibt dadurch die ganze Wartezeit weniger Wärme ab, und nach ⟦dauer⟧ Minuten ist von dieser Absenkung nur noch der Anteil $e_1 = ⟦eG⟧$ übrig. In Tasse 2 wirkt die kalte Milch am Ende voll. Das spricht ebenfalls für „sofort“ (⟦eff_kalt⟧ K; zusammen mit dem ersten Anteil ⟦dT⟧ K wie in e, Abweichung in der letzten Stelle durch Rundung). Erwärmte Milch hebt die Temperatur von Tasse 1 zu Beginn an, Tasse 1 gibt dadurch mehr Wärme ab, und von der Anhebung bleibt nur der Anteil $e_1$; in Tasse 2 bringt die Milch ihre Wärme am Ende voll mit. Das spricht für „später“ ($-⟦eff_heiss⟧K$). Regel für den Mitbewohner: Kalte Milch sofort hinein, heiße Milch erst kurz vor dem Trinken. Die Grenze zwischen „sofort“ und „später“ liegt nicht bei Raumtemperatur, sondern hier bei etwa ⟦kipp0⟧ °C, weil der erste Effekt immer für „sofort“ spricht; auch Milch mit Raumtemperatur kommt deshalb besser sofort hinein (Tasse 1 nach ⟦dauer⟧ Minuten ⟦d20⟧ K wärmer).
⟫⟪B#T14:

g4) Die Temperatur des schwarzen Kaffees folgt aus c2) mit $T_0 = T_{K,0}$ und $m c_p = m_K c_{p,K}$:

$$T_K(t) = T_u + (T_{K,0} - T_u) \cdot \exp\left(-\frac{kA}{m_K c_{p,K}} t\right)$$

Sie fällt in den ⟦dauer⟧ Minuten von ⟦thK0⟧ auf ⟦th2K⟧ °C, im Mittel liegt sie bei ⟦mittel⟧ °C, nahe am Kipppunkt (⟦kipp⟧ °C; warum er ein Mittelwert ist, zeigt g5). Abgelesen: Was den schwarzen Kaffee langsamer abkühlen oder heißer starten lässt, hebt den Kipppunkt; was ihn länger oder schneller abkühlen lässt, senkt ihn. Gerechnet mit der Formel aus g3):

::: {.tabelle art=gitter breiten="9.0 3.4"}
| **Änderung gegenüber dem Blatt** | **Kipppunkt** |
|:---------------------------------|:-------------:|
| Wartezeit 30 statt ⟦dauer⟧ min | ⟦kipp30⟧ °C |
| Wartezeit 90 min | ⟦kipp90⟧ °C |
| Thermobecher mit halbem $kA$ | ⟦kipp_kA_halb⟧ °C |
| Kaffee mit 90 statt ⟦thK0⟧ °C | ⟦kipp_K90⟧ °C |
| 300 statt ⟦VK⟧ ml Kaffee (gleiches $kA$) | ⟦kipp_VK300⟧ °C |
| 50 oder 200 statt ⟦VM⟧ ml Milch | ⟦kipp_VM50⟧ oder ⟦kipp_VM200⟧ °C |
:::

Die beiden Proben: Bei halbem $kA$ bleibt der schwarze Kaffee länger heiß, der Kipppunkt steigt auf ⟦kipp_kA_halb⟧ °C. Bei doppelter Milchmenge steigt er nur auf ⟦kipp_VM200⟧ °C. Mehr Milch lässt die schwarze Kurve $T_K(t)$ unverändert. Nach dem Mischen kühlt die größere Menge aber langsamer ab, frühe Unterschiede halten länger. Deshalb steigt der Kipppunkt leicht. Die Formel aus g3) zeigt: $\vartheta_{M,Kipp} - \vartheta_u$ ist proportional zu $\vartheta_{K,0} - \vartheta_u$, und $kA$ und $t$ stehen nur als Produkt $kA \cdot t$ darin. Ein Becher mit halbem $kA$ wirkt deshalb wie die halbe Wartezeit. Grenzfälle: Nach sehr langer Wartezeit ist der schwarze Kaffee auf Raumtemperatur abgekühlt, der Kipppunkt geht gegen $\vartheta_u$; bei sehr kurzer Wartezeit geht er gegen $\vartheta_{K,0}$. Im Simulationstool: Standardwerte, Zeit und Zugabe auf ⟦dauer⟧ min; dann nur $kA$ halbieren oder nur die Milchmenge verdoppeln und die Milchtemperatur verschieben, bis die Temperaturdifferenz das Vorzeichen wechselt. Ohne Simulationstool lassen sich beide Proben mit der Formel aus g3) rechnen.

g5) Regel für den Mitbewohner, wenn er nach ⟦dauer⟧ Minuten möglichst warm trinken will und die Milch eine feste Temperatur hat: Milch unter dem Kipppunkt (hier etwa ⟦kipp0⟧ °C) sofort hinein, Milch darüber ganz zum Schluss. Genau am Kipppunkt sind diese beiden Zeiten gleich gut, jede Zwischenzeit ergibt einen kälteren Milchkaffee. Auch Milch mit Raumtemperatur kommt sofort hinein (Tasse 1 nach ⟦dauer⟧ Minuten ⟦d20⟧ K wärmer).

Begründung: Ob die Milch besser jetzt oder einen Moment später hineinkommt, entscheidet der Vergleich mit dem Kaffee in diesem Moment. Ist die Milch kälter als der Kaffee, senkt sie die Temperatur der Tasse; die Tasse gibt weniger Wärme ab, also besser jetzt. Ist sie wärmer, besser später. Bei Milch mit ⟦kipp⟧ °C ist der schwarze Kaffee bis etwa ⟦t_kipp_min⟧ min heißer als die Milch, danach kälter. Bis dahin spricht jeder Moment für früher, danach für später. Die Zugabe nach etwa ⟦t_kipp_min⟧ min ist deshalb die schlechteste: ⟦T_kipp_min⟧ °C nach ⟦dauer⟧ Minuten statt ⟦T_kipp_rand⟧ °C bei „sofort“ oder „nach ⟦dauer⟧ Minuten“. Der Zeitpunkt ist also nur zwischen diesen beiden egal, nicht für jeden Zeitpunkt. Im Simulationstool (Standardwerte, Milch ⟦kipp⟧ °C ins Zahlenfeld getippt, Zugabe nach 20 min, Ablesung bei ⟦dauer⟧ min) ist Tasse 2 etwa ⟦d_kipp20_2⟧ K kälter als Tasse 1.

Daraus folgt auch der Mittelwert aus g4): Gleich warm sind die Tassen, wenn sich die Vorteile vor und nach diesem Zeitpunkt aufheben, also wenn die Milch so warm ist wie der schwarze Kaffee im Mittel der Wartezeit. Spätere Minuten zählen dabei etwas mehr, weil ihre Wirkung bis zum Ende weniger abklingt; deshalb liegt der Kipppunkt (⟦kipp⟧ °C) etwas unter dem einfachen Mittelwert (⟦mittel⟧ °C). Die beiden Wirkungen aus g1) stecken zusammen in diesem Vergleich.
⟫
:::
⟪A#T16:

**Tassenwärmer:** Betrachten Sie wieder Tasse 1 mit kalter Milch wie in a bis f. Ein Tassenwärmer liefert ihr ab dem Mischen den konstanten Wärmestrom $\dot{Q}_W$. $kA$ bleibt gleich.
⟫⟪B#D6:

::: {.teil titel="Tassenwärmer"}
Wieder Tasse 1 mit kalter Milch wie in a bis f. Erst ohne Wärmer, dann auf einem Tassenwärmer mit konstantem Wärmestrom $\dot{Q}_W$ ab dem Mischen; $kA$ bleibt gleich.
:::
⟫

h1) Wie lange dauert es ohne Wärmer, bis der Kaffee in Tasse 1 auf $\vartheta_{Tr}$ abgekühlt ist?

::: ergebnis
$t = ⟦t_tr_s⟧s = ⟦t_tr_min⟧min$
:::

h2) Erweitern Sie die Bilanz aus b3) um den Wärmestrom des Tassenwärmers, bringen Sie sie in die Form @gl:form und lösen Sie sie für die Anfangsbedingung $T(t = 0s) = T_{1,0}$. Welche Temperatur stellt sich nach langer Zeit ein?⟪B#Z1: Welche Annahme kommt hier hinzu?⟫

::: ergebnis
$$T(t) = T_u + \frac{\dot{Q}_W}{kA} + \left(T_{1,0} - T_u - \frac{\dot{Q}_W}{kA}\right) \cdot \exp\left(-\frac{kA}{m c_p} t\right)$$
$$T(t \to \infty) = T_u + \frac{\dot{Q}_W}{kA}$$
:::

h3) Welchen Wärmestrom $\dot{Q}_W$ muss der Tassenwärmer liefern, damit sich nach langer Zeit genau die Trinktemperatur $\vartheta_{Tr}$ einstellt? Wie warm ist der Kaffee dann nach ⟦dauer⟧ Minuten?

::: ergebnis
$\dot{Q}_W = ⟦QW⟧W, \qquad \vartheta(⟦dauer⟧min) = ⟦th_w60⟧°C$
:::
⟪B#D11:

h4) Wovon hängt der Endwert aus h2) ab, wovon nicht? Ändern Sie gegenüber h3) jeweils nur eine Größe: Welcher Endwert folgt bei halbem $kA$? Was ändert mehr Milchkaffee (größeres $m c_p$) am Endwert und am Verlauf?
⟫

::: ergebnis
$T(t \to \infty)$ hängt von $T_u$, $\dot{Q}_W$ und $kA$ ab, nicht von $m c_p$. Halbes $kA$: ⟦Tinf_halb⟧ °C; mehr Milchkaffee: gleicher Endwert, langsamer erreicht.
:::

::: loesung
h1) Lösung @gl:tt für Tasse 1 ohne Wärmer ($m c_p = m_K c_{p,K} + m_M c_{p,M}$, $T_0 = T_{1,0}$) mit $T(t) = T_{Tr}$ nach $t$ umstellen:

$$t = -\frac{m_K c_{p,K} + m_M c_{p,M}}{kA} \ln\frac{T_{Tr} - T_u}{T_{1,0} - T_u} \tag{*}$$
$$t = -\frac{⟦CG⟧\frac{J}{K}}{⟦kA⟧\frac{W}{K}} \ln\frac{⟦d_tr⟧K}{⟦d_10⟧K} = ⟦t_tr_s⟧s = ⟦t_tr_min⟧min$$

Zum Vergleich: Der schwarze Kaffee in Tasse 2 bräuchte bis zur Trinktemperatur ⟦tsw⟧ min. Wer früh trinken will, profitiert also ebenfalls von der kalten Milch am Anfang.

h2) Der Tassenwärmer führt den Wärmestrom $\dot{Q}_W$ über die Grenze zu, also $\dot{Q}_{zu} = \dot{Q}_W$ (ein Tauchsieder im Inhalt wäre $\dot{Q}_{KV}$, mit derselben Gleichung).⟪B#Z1: Neue Annahme: Der Wärmer gibt seinen Wärmestrom vollständig an den Inhalt ab, und $kA$ bleibt wie ohne Wärmer.⟫

$$m c_p \frac{dT}{dt} = \dot{Q}_W - kA (T - T_u) \tag{*}$$
$$\frac{dT}{dt} + \frac{kA}{m c_p} T = \frac{kA T_u + \dot{Q}_W}{m c_p} \tag{*}$$

Allgemeine Lösung nach Nr. 5.1, $T(t) = b/a + C e^{-a t}$; aus der Anfangsbedingung $T(0s) = T_{1,0}$ folgt $C = T_{1,0} - b/a$:

$$T(t) = T_u + \frac{\dot{Q}_W}{kA} + \left(T_{1,0} - T_u - \frac{\dot{Q}_W}{kA}\right) \cdot \exp\left(-\frac{kA}{m c_p} t\right) \tag{*}$$

Stationärer Endwert ($t \to \infty$). Schneller Weg ohne Lösung der DGL: Im Endzustand ändert sich $T$ nicht mehr, $dT/dt = 0$, Zufuhr und Abfuhr gleichen sich aus, $\dot{Q}_W = kA (T_\infty - T_u)$:

$$T(t \to \infty) = \frac{b}{a} = T_u + \frac{\dot{Q}_W}{kA} \tag{*}$$

Im stationären Zustand gibt die Tasse genau den zugeführten Wärmestrom an die Umgebung ab. Der Endwert liegt deshalb um $\dot{Q}_W/kA$ über der Umgebungstemperatur und hängt nicht von $m c_p$ ab; $m c_p$ bestimmt nur, wie schnell er erreicht wird.

h3) Endwert gleich der Trinktemperatur setzen:

$$\dot{Q}_W = kA (T_{Tr} - T_u) = ⟦kA⟧\frac{W}{K} \cdot ⟦d_tr⟧K = ⟦QW⟧W$$

Mit diesem Wärmestrom ist $b/a = T_{Tr}$, und die Lösung aus h2) ergibt nach ⟦dauer⟧ Minuten ($e_1 = ⟦eG⟧$ wie in e1):

$$T(⟦dauer⟧min) = T_{Tr} + (T_{1,0} - T_{Tr}) \cdot e_1$$
$$T(⟦dauer⟧min) = ⟦T_tr⟧K + ⟦d_10tr⟧K \cdot ⟦eG⟧ = ⟦T_w60⟧K = ⟦th_w60⟧°C$$

Der Kaffee nähert sich der Trinktemperatur von oben und hat sie nach ⟦dauer⟧ Minuten noch nicht ganz erreicht.
⟪B#T17:

h4) Abgelesen an $T(t \to \infty) = T_u + \frac{\dot{Q}_W}{kA}$: Der Endwert hängt von der Umgebungstemperatur, vom Wärmestrom des Wärmers und von $kA$ ab, nicht von $m c_p$, nicht von der Anfangstemperatur und nicht von der Milch. Becher mit halbem $kA$:

$$T(t \to \infty) = ⟦thU⟧°C + \frac{⟦QW⟧W}{⟦kA_halb⟧\frac{W}{K}} = ⟦Tinf_halb⟧°C$$

Das ist viel zu heiß zum Trinken: Ein Wärmer muss zu seinem Becher passen (hier mit halbem Wärmestrom, ⟦QW_halb⟧ W). Mehr Milchkaffee (größeres $m c_p$) bei gleichem $kA$: gleicher Endwert ⟦trink⟧ °C, aber die Zeitkonstante $m c_p / kA$ wächst, der Kaffee nähert sich langsamer. Steigt $kA$ mit der Füllhöhe, sinkt der Endwert bei gleichem Wärmestrom.
⟫
:::


⟪A#T18:

**Ohne Deckel:** Eine offene Tasse verliert zusätzlich Energie durch Verdunstung. Wie viel Energie $Q_V$ verliert eine offene Tasse Kaffee so in 60 Minuten?
⟫⟪B#T18:

::: {.teil titel="Ohne Deckel"}
Bisher hatten beide Tassen einen Deckel. Eine offene Tasse verliert zusätzlich Energie durch Verdunstung. Wie viel Energie $Q_V$ verliert eine offene Tasse Kaffee so in 60 Minuten?
:::
⟫

i1) Entwerfen Sie dazu ein Experiment. Skizzieren Sie den Aufbau und nennen Sie die Messgrößen und Messgeräte.⟪B#Z1: Welche Annahme aus a1) geben Sie dabei auf?⟫

i2) Geben Sie an, wie Sie $Q_V$ aus Ihren Messwerten berechnen. Welcher Term der allgemeinen Energiebilanz @gl:bilanz beschreibt diesen Energiestrom?

i3) Nennen Sie zwei Fehlerquellen und wie Sie diese klein halten.
⟪B#B11:

i4) Was halten Sie bei Ihrem Experiment konstant, und wie groß erwarten Sie den Effekt? Reicht die Auflösung Ihrer Messgeräte dafür?
⟫

::: loesung
i1) Mehrere Experimente sind richtig. Drei Wege mit Begründung; empfohlen ist Weg 1.⟪B#Z1: Aufgegeben wird Annahme 2 (kein Dampf entweicht).⟫

Weg 1, Wägung (@abb:waegung): offene, vorgewärmte Tasse mit 200 g heißem Wasser (etwa 80 °C) auf einer Waage mit 0,1 g Auflösung und mindestens 1 kg Höchstlast, dazwischen eine Dämmplatte (zum Beispiel Kork); Waage mit Tasse und Platte tarieren. Thermometer in einem Halter neben der Waage, Fühler mittig in halber Tiefe, ohne die Tasse zu berühren; Raumthermometer daneben; Fenster und Türen zu. Messgrößen und Geräte: Masse $m(t)$ (Waage), Temperatur $\vartheta(t)$ und Raumtemperatur $\vartheta_u$ (Thermometer), Zeit (Uhr), wenn vorhanden Luftfeuchte (Hygrometer); 60 Minuten lang alle 10 Minuten ablesen.

![Aufbau zur Wägung der verdunsteten Masse](grafik/AbbL3_Waegung.png){#abb:waegung width=9cm}

Weg 2, Vergleich mit abgedeckter Tasse: zwei gleiche, gleich vorgewärmte und gleich gefüllte Tassen nebeneinander, eine offen, eine mit Frischhaltefolie direkt auf der Wasseroberfläche (ohne Luftblasen, am Rand angedrückt, kleines abgeklebtes Loch für den Fühler); ersatzweise ein leichter Pappdeckel, keine kalte Untertasse und keine Alufolie. Messgrößen: Temperatur beider Tassen alle 10 Minuten, Raumtemperatur, Masse von Wasser und Tasse (Küchenwaage) für die Wärmekapazität.

Weg 3, Heizleistung bei gleicher Temperatur (Labor): In der offenen Tasse und in der Folientasse hält je ein Heizwiderstand an einem Netzgerät mit Kleinspannung (10 bis 50 W) die Temperatur fest, nacheinander bei mehreren Temperaturen zwischen 40 und 80 °C; sanft rühren. Messgrößen: Spannung und Strom, Temperatur.

i2) Weg 1: Die Masse nimmt nur durch Verdunstung ab. Jedes Kilogramm Dampf entzieht dem Inhalt die Verdampfungsenthalpie ($\Delta h_v = 2382\frac{kJ}{kg}$ bei 50 °C, Dampftafel):

$$Q_V = \Delta m \cdot \Delta h_v, \qquad \Delta m = m(0) - m(60min) \tag{*}$$

$\Delta h_v$ sinkt um etwa 0,1 % je Kelvin; mit dem Wert bei 50 °C ist der Fehler kleiner als 1 %. Erwartung für ⟦dTasse⟧ cm Innendurchmesser und ruhige Luft (Abschätzung mit freier Konvektion, Analogie von Wärme- und Stoffübergang und Dampftafel): etwa 10 g in 60 Minuten (7 bis 12 g), also $Q_V \approx 24kJ$ (17 bis 29 kJ), etwa die Hälfte der gesamten Wärmeabgabe der offenen Tasse. Fast die Hälfte davon verdunstet in den ersten 10 Minuten: Der Sättigungsdampfdruck steigt stark mit der Temperatur; die Verdunstung kühlt bei 80 °C mit etwa 28 W, bei 50 °C nur noch mit etwa 6 W.

In der allgemeinen Energiebilanz @gl:bilanz ist das der Enthalpiestrom $\dot{H}_{ab} = \dot{m}_V h''$ des Dampfes, der mit Deckel (Teil b3) entfiel. Mit der Massenbilanz $dm/dt = -\dot{m}_V$, $dU/dt = m c_p dT/dt + u \, dm/dt$, $u \approx h'$ und $h'' - h' = \Delta h_v$ bleibt für den Inhalt

$$m c_p \frac{dT}{dt} = -\dot{m}_V \Delta h_v - kA (T - T_u)$$

($kA$ für Konvektion und Strahlung der offenen Tasse). Die kühlende Wirkung des Dampfes ist $\dot{m}_V \Delta h_v$; über die Stunde integriert ergibt sie $Q_V$.

Weg 2: Der einfache Ansatz $Q_V = m c_p (\vartheta_{Folie}(60min) - \vartheta_{offen}(60min))$ ist deutlich zu klein (Modellrechnungen: um 35 bis 45 %; mit konstantem $kA$ und ⟦thOffen⟧ °C nach 10 min ⟦QVn⟧ statt ⟦QVw⟧ kJ), weil die offene Tasse kälter wird und deshalb durch Konvektion und Strahlung weniger abgibt. Richtig ausgewertet: $kA$ der Folientasse aus allen Messwerten bestimmen (Steigung der Geraden $\ln[(\vartheta - \vartheta_u)/(\vartheta_0 - \vartheta_u)]$ über $t$, nicht nur aus 0 und 10 Minuten); Annahme: Die Folie ändere Konvektion und Strahlung nicht. Dann gilt für die offene Tasse

$$Q_V = m c_p (\vartheta_0 - \vartheta_{offen}(60min)) - kA \int_{0}^{60min} (\vartheta_{offen} - \vartheta_u) dt$$

mit dem Integral nach der Trapezregel aus den 10-Minuten-Werten. Für $m c_p$ die Wärmekapazität von Inhalt und Tasse einsetzen und $kA$ mit derselben Wärmekapazität bestimmen; sonst wird $Q_V$ bei ⟦mTasse⟧ g Keramik rund ⟦qv_tasse⟧ % zu klein. Weil $kA$ mit sinkender Temperatur abnimmt, bleibt $Q_V$ so noch etwa 5 bis 10 % zu klein; genauer wird es mit einem Verlustgesetz $c (T - T_u)^n$, das an die Kurve der Folientasse angepasst ist.

Weg 3: Stationär liefert die Heizung genau die Verluste, $P_{offen} = \dot{Q}_{KS} + \dot{Q}_V$ und $P_{Folie} = \dot{Q}_{KS}$ ($\dot{Q}_{KS}$: Konvektion und Strahlung), also $\dot{Q}_V(\vartheta) = P_{offen} - P_{Folie}$ bei gleicher Temperatur. Das ist die Verdunstung bei einer Temperatur; $Q_V$ der frei abkühlenden Tasse folgt erst aus Messungen bei mehreren Temperaturen und dem Integral über den Temperaturverlauf der offenen Tasse, $Q_V = \int_{0}^{60min} \dot{Q}_V(\vartheta_{offen}(t)) dt$.

::: {.tabelle art=gitter breiten="2.6 5.4 5.4 2.6"}
| Weg | Annahmen | erreichbare Genauigkeit | Aufwand |
|:----|:---------|:------------------------|:--------|
| 1 Wägung | Masse nimmt nur durch Verdunstung ab; $\Delta h_v$ aus der Tafel | etwa 2 % (Waage 0,1 g), etwa 10 % (Küchenwaage 1 g) | gering |
| 2 Vergleich | Folie ändert Konvektion und Strahlung nicht; Wärmekapazität bekannt | etwa 10 % mit Integral; Endtemperaturvergleich 35 bis 45 % zu klein | mittel |
| 3 Heizung | gleiche Verluste außer Verdunstung | etwa 5 % je Temperatur; für $Q_V$ zusätzlich Integral | hoch, Labor |
:::

Empfehlung: Weg 1. Er misst die gesuchte Größe am direktesten, braucht nur einen Stoffwert und hängt weder von $kA$ noch von der Wärmekapazität oder vom Temperaturverlauf ab. Steht keine geeignete Waage zur Verfügung, ist Weg 2 die beste Wahl; er zeigt zusätzlich, wie sich die Wärmeabgabe auf Verdunstung sowie Konvektion und Strahlung aufteilt. Weg 3 eignet sich, um die Temperaturabhängigkeit der Verdunstung zu untersuchen.

i3) Zwei der folgenden. Weg 1: Auflösung der Waage (bei 1 g Auflösung etwa ±10 %, deshalb 0,1 g); warme Luft und Erwärmung der Waage lassen die Anzeige wandern (Dämmplatte, Nullpunkt am Ende prüfen, Kontrolltasse mit Folie); Tropfen am Thermometer beim Herausnehmen (Thermometer im Halter lassen); Fühler berührt die Tasse und stützt Gewicht ab (Halter neben der Waage); Luftzug erhöht die Verdunstung deutlich, schon 0,3 m/s um etwa ein Viertel (Fenster und Türen zu); $\Delta h_v$ bei unpassender Temperatur (Wert bei 50 °C, Fehler unter 1 %). Weg 2: Endtemperaturvergleich statt Integral (35 bis 45 % zu klein); $kA$ nur aus 0 und 10 Minuten (10 bis 17 % zu klein); Wärmekapazität der Tasse vergessen (rund ⟦qv_tasse⟧ % zu klein); kalte Untertasse als Deckel (30 bis 40 % zu klein) oder Alufolie (bis 15 % zu groß), deshalb Folie oder leichter Pappdeckel; undichte Folie (Folientasse mitwiegen); ungleiche Vorwärmung oder Füllung.
⟪B#B11:

i4) Konstant halten: Füllmenge und Starttemperatur, gleiche vorgewärmte Tassen, Raumtemperatur, kein Luftzug (schon 0,3 m/s erhöhen die Verdunstung um etwa ein Viertel); beim Vergleich beide Tassen gleich behandeln. Effekt gegen Auflösung: Bei der Wägung verdunsten etwa 10 g (7 bis 12 g); eine Waage mit 0,1 g löst das auf etwa 2 bis 3 % auf, eine Küchenwaage mit 1 g auf etwa 10 %. Beim Vergleich liegen die Tassen nach 60 Minuten etwa 12 bis 16 K auseinander, gut messbar mit ±0,5 K; weil $Q_V$ dort die Differenz zweier ähnlich großer Energien ist, erreicht der Weg trotzdem nur etwa ±10 %.
⟫
:::

::: nur-aufgabe
::: seitenumbruch
:::
:::

### Experiment: zwei Tassen mit Deckel

Zwei gleiche, vorgewärmte Tassen mit Deckel stehen auf Filzuntersetzern und bekommen je ⟦VK⟧ ml heißen Kaffee. In jedem Deckel steckt ein Thermometer, der Fühler reicht bis in die Mitte. Sobald sich die Anzeige am Thermometer eingestellt hat, starten Sie die Uhr ($t = 0$). Tasse 1 bekommt dann sofort ⟦VM⟧ ml kalte Milch, Tasse 2 erst nach ⟦dauer⟧ Minuten. Schwenken Sie jede Tasse nach der Milch kurz. Notieren Sie die Temperatur beider Tassen bei $t = 0$ und danach alle 5 Minuten.⟪B#G2: Ohne eigenes Experiment nutzen Sie die Beispielwerte auf der letzten Seite.⟫

Raumtemperatur: \_\_\_\_\_\_\_\_ °C        Milchtemperatur: \_\_\_\_\_\_\_\_ °C

::: {.tabelle art=gitter zeilenhoehe=0.65cm breiten="4.4 5.5 5.5"}
| **Zeit $t$ in min**          | **Tasse 1: $\vartheta$ in °C**                | **Tasse 2: $\vartheta$ in °C**                     |
|:----------------------------:|:---------------------------------------------:|:--------------------------------------------------:|
| 0, vor der Milch             |                                               |                                                    |
| 0, nach der Milch            |                                               |                                                    |
| 5                            |                                               |                                                    |
| 10                           |                                               |                                                    |
| 15                           |                                               |                                                    |
| 20                           |                                               |                                                    |
| 25                           |                                               |                                                    |
| 30                           |                                               |                                                    |
| 35                           |                                               |                                                    |
| 40                           |                                               |                                                    |
| 45, vor der Milch            |                                               |                                                    |
| 45, nach der Milch           |                                               |                                                    |
:::

**Vor dem Vergleich bei ⟦dauer⟧ Minuten:**

1) Warum werden die Tassen vorgewärmt, abgedeckt und auf Filz gestellt, und warum sitzt der Fühler in der Mitte? Ordnen Sie jedem Schritt eine Annahme aus a1) zu.

2) Skizzieren Sie mit Ihren Ergebnissen aus e) den erwarteten Verlauf beider Tassen in einem $\vartheta$-$t$-Diagramm. Ab welchem Unterschied können Sie die beiden Milchkaffees sicher unterscheiden? Rechnen Sie mit ±0,5 K je Ablesung.

**Nach dem Vergleich:**

3) Tragen Sie die Messwerte in Ihre Skizze ein. Wo weichen Messung und Rechnung am stärksten ab, und warum?

4) Welche Annahmen machen den Unterschied der Tassen eher größer oder kleiner als in der Realität?

5) Wie fiele das Ergebnis mit einem Thermobecher aus, wie ohne Deckel? Was würden Sie ändern, um den Unterschied deutlicher zu messen?

::: loesung
Erwartung nach dem Blattmodell (Start ⟦thK0⟧ °C, $kA$ aus ⟦mess⟧ °C nach 10 min):

::: {.tabelle breiten="4.2 1.6 1.6 1.6 1.6 1.6 1.6"}
| $t$ in min                 | 0   | 10  | 20  | 30  | 40  | 45  |
|:---------------------------|:---:|:---:|:---:|:---:|:---:|:---:|
| Tasse 1 in °C              | ⟦b1_0⟧ | ⟦b1_1⟧ | ⟦b1_2⟧ | ⟦b1_3⟧ | ⟦b1_4⟧ | ⟦b1_5⟧ |
| Tasse 2 in °C              | ⟦b2_0⟧ | ⟦b2_1⟧ | ⟦b2_2⟧ | ⟦b2_3⟧ | ⟦b2_4⟧ | ⟦b2_5⟧ |
:::

Tasse 2 nach der Milch ⟦th2⟧ °C, Unterschied ⟦dT⟧ K. Mit vorgewärmten Tassen (⟦mTasse⟧ g Keramik) startet Tasse 1 nach der Milch bei etwa ⟦vb1_0⟧ °C, und der Unterschied nach dem Zugießen sinkt auf etwa ⟦vdiff⟧ K; mit zwei vorher verglichenen Thermometern (Ablesung etwa ±0,5 K) ist er gut messbar.

1) Vorwärmen: Die Tasse ist schon warm und nimmt zu Beginn kaum Wärme auf (Annahme 5). Deckel: Es entweicht kaum Dampf (Annahme 2). Filz: Über den Boden geht wenig Wärme ab, bei beiden Tassen gleich viel. Ein kalter Tisch würde anfangs viel Wärme ableiten, $kA$ wäre dann nicht konstant (Annahme 3). Fühler in der Mitte: Er misst eine Temperatur $T(t)$ für den ganzen Inhalt. Das gilt nur, wenn der Inhalt überall gleich warm ist (Annahme 1). Deshalb nach der Milch schwenken, sonst sammelt sich die kalte Milch unten. Dazu gehören gleiche Tassen, gleiche Füllung und ein gemeinsamer Platz (Annahmen 3 und 4).

2) Wie @abb:verlauf: Tasse 2 startet bei ⟦b2_0⟧ °C und fällt gekrümmt auf ⟦b2_e⟧ °C. Beim Zugießen springt sie auf ⟦th2⟧ °C. Tasse 1 startet bei ⟦b1_0⟧ °C und fällt flacher auf ⟦b1_e⟧ °C. Bis zum Zugießen liegt Tasse 2 über Tasse 1, erst der Sprung bringt sie darunter.

Sicher unterscheiden lassen sich die Milchkaffees erst, wenn der gemessene Unterschied deutlich größer ist als die Messunsicherheit. Jede Ablesung ist auf etwa ±0,5 K genau, der Unterschied zweier Werte also auf etwa ±1 K. Ein kleinerer Unterschied beweist keine Gleichheit. Zeigen beide Thermometer vorher im selben Wasser denselben Wert, fällt ein fester Anzeigefehler heraus.

3) Am stärksten weichen die Mischtemperaturen ab, weil die vorgewärmte Tasse beim Zugießen mitmischt: Tasse 1 liegt bei 0 min etwa ⟦v_sprung1⟧ K, Tasse 2 nach der Milch etwa ⟦v_sprung2⟧ K über der Rechnung. Der gemessene Unterschied ist deshalb kleiner (etwa ⟦vdiff⟧ statt ⟦dT⟧ K), aber größer als die Messunsicherheit. Tasse 1 bleibt wärmer. Später liegen die Messpunkte meist leicht über der Rechnung, weil $kA$ mit sinkender Temperatur etwas kleiner wird. Startet das Experiment nicht bei ⟦thK0⟧ °C, stellen Sie die eigene Starttemperatur in der Simulation ein.

4) Die wichtigsten Abweichungen:

::: {.tabelle art=gitter breiten="3.6 7.2 5.2" zeile=1.15 abstand="2 2"}
| **Annahme** | **In der Realität** | **Unterschied $\vartheta_1 - \vartheta_2$ im Modell** |
|:------------|:------------------|:-------------------------------------------|
| 5 Tasse ohne Wärmekapazität | Die Tasse speichert Wärme und mischt beim Zugießen mit. | größer (⟦dT⟧ statt etwa ⟦vdiff⟧ K) |
| 3 gleiches $kA$ | Tasse 1 ist voller, ihr $kA$ bis zu etwa ⟦kA_mehr⟧ % größer. | größer (mit Tasse ⟦vdiff⟧ statt etwa ⟦v_kAm⟧ K) |
| 3 konstantes $kA$ | Die Wärmeabgabe wächst etwas stärker als linear mit $\vartheta - \vartheta_u$; der heißere schwarze Kaffee gibt überproportional ab. | eher kleiner (⟦dT⟧ statt ⟦dT_n125⟧ K) |
| 2 kein Dampf | Durch das Loch entweicht etwas Dampf, beim heißeren schwarzen Kaffee mehr. | eher kleiner |
| 3 Wärme über den Boden | Auf Filz wenig und bei beiden gleich; sie steckt im gemessenen $kA$. | kaum |
| 1 ideal durchmischt | Ohne Umrühren ist es oben etwas wärmer als unten; der Fühler in der Mitte misst etwa den Mittelwert. | kaum |
| 4 Umgebung konstant | Ändert sich der Raum, trifft das beide Tassen gleich. | kaum |
:::

Die Wirkungen heben sich teilweise auf, am stärksten wirkt die Tasse. Tasse 1 bleibt wärmer, die Antwort auf die Vorab-Frage gilt weiter.

5) Thermobecher: $kA$ ist sehr klein, beide Tassen kühlen kaum ab. Der Unterschied geht gegen null, der Zeitpunkt der Milch ist fast egal. Ohne Deckel: Die Verdunstung kühlt vor allem den heißen schwarzen Kaffee in Tasse 2, der Unterschied wird vermutlich größer. Das Modell gilt dann aber nicht mehr (Annahme 2, Teil i). Deutlicher messen: mehr oder kältere Milch, ein Digitalthermometer mit 0,1 K für beide Tassen, mehrere Durchgänge oder Gruppen vergleichen, Zugluft vermeiden.
:::

<!-- kontrolle -->⟪B#Z2:

::: seitenumbruch
:::

### Selbstkontrolle: erst rechnen, dann vergleichen

**Annahmen aus a1)**

::: {.satz abstand="2 2" zeile=1.25}
1. Der Tasseninhalt ist ideal durchmischt; die Milch mischt sich sofort und ohne Wärmeverlust.
2. Unter dem Deckel entweicht kein Wasserdampf; die Masse des Inhalts bleibt konstant.
3. Die gesamte Wärmeabgabe über Wand, Boden und Deckel ist $\dot{Q}_{ab} = kA (T - T_u)$ mit konstantem $kA$.
4. Die Umgebungstemperatur ist konstant.
5. Die Wärmekapazität von Tasse und Deckel ist vernachlässigbar.
6. Kaffee (wie Wasser) und Milch sind inkompressibel, ihre Stoffdaten konstant.
:::

::: {.tabelle art=gitter teilbar=ja breiten="1.8 2.4 6.7 5.1" zeile=1.1 abstand="2 2"}
| **Teil** | **Annahmen** | **Ergebnis** | **Wenn es nicht passt** |
|:---------|:-------------|:-------------|:------------------------|
| a2 | 1, 5, 6 | $\vartheta_{1,0} = ⟦th10⟧°C$ | ⟦th_vol⟧ °C: nach dem Volumen statt nach $m c_p$ gewichtet |
| b1, b2 | | Bilanzraum: Inhalt von Tasse 1, über die Grenze nur $\dot{Q}_{ab}$. Profil: im Inhalt waagerecht (ideal durchmischt), in der Wand linear fallend, außen in der Luft der größte Abfall | |
| b3 | 1, 2, 3, 5, 6 | $m c_p \frac{dT}{dt} = -kA (T - T_u)$; Zugießen: kurzer $\dot{H}_{zu}$, steckt im Mischen (a2, e3) | Temperatur steigt: Vorzeichen von $\dot{Q}_{ab}$ prüfen. Beim Abkühlen ist $\dot{H}_{zu} = 0$ |
| c1 bis c3 | wie b3 | $a = \frac{kA}{m c_p}$, $b = a T_u$; $T(t) = T_u + (T_0 - T_u) \cdot \exp(-a t)$, $T_0 = T_{1,0}$ bzw. $T_{K,0}$; $T(t \to \infty) = T_u$, denn dann ist $dT/dt = 0$ | Tasse 2 startet bei $T_{K,0}$, nicht bei $T_{1,0}$ |
| d | 3; gleiches $kA$ für Tasse 1 | $kA = ⟦kA⟧\frac{W}{K}$; gleiches $kA$ nur grob (Tasse 1 ist voller, ihr $kA$ etwas größer), für die Antwort unkritisch | ⟦kA_min⟧ W/K: Zeit in Minuten |
| e1 bis e3 | wie d | $\vartheta_1 = ⟦th1⟧°C$, $\vartheta_K(⟦dauer⟧min) = ⟦th2K⟧°C$, $\vartheta_2 = ⟦th2⟧°C$ | ⟦th1_falsch⟧ °C: in Tasse 1 nur mit $m_K c_{p,K}$ gerechnet |
| f1, f2 | 2, 5, 6 | $Q_1 = ⟦Q1⟧kJ$, $Q_2 = ⟦Q2⟧kJ$; $\vartheta_1 - \vartheta_2 = \frac{Q_2 - Q_1}{m_K c_{p,K} + m_M c_{p,M}} = ⟦dT⟧K$ | $Q_2$ = ⟦Q2_falsch⟧ kJ: Milch in Tasse 2 zu früh mitgerechnet. f2: Die Milch im Kühlschrank zählt am Anfang mit |
| f3 | | Richtig: Die Energie von Inhalt und Umgebung zusammen bleibt erhalten. Denkfehler: Der heißere schwarze Kaffee gibt beim Warten mehr Wärme ab. | |
| g1 bis g5 | wie e | Tasse 1: ⟦th1h⟧ °C, Tasse 2: ⟦th2h⟧ °C; Kipppunkt ⟦kipp⟧ °C. Halbes $kA$ allein ⟦kipp_kA_halb⟧ °C, doppelte Milchmenge allein ⟦kipp_VM200⟧ °C. Darunter sofort, darüber am Schluss, genau am Kipppunkt beide Randzeiten | ⟦th2⟧ °C: in Tasse 2 die erwärmte Milch vergessen. Milch aus g3), Zugabe bei 20 min: bei ⟦dauer⟧ min ist Tasse 2 etwa ⟦d_kipp20⟧ K kälter |
| h1 | wie e | $t = ⟦t_tr_min⟧min$ | ⟦t_falsch⟧ min: mit $\vartheta_{K,0}$ statt $\vartheta_{1,0}$ |
| h2 bis h4 | neu: Der Wärmer heizt nur den Inhalt | $T(t \to \infty) = T_u + \frac{\dot{Q}_W}{kA}$, $\dot{Q}_W = ⟦QW⟧W$, $\vartheta(⟦dauer⟧min) = ⟦th_w60⟧°C$. Halbes $kA$: ⟦Tinf_halb⟧ °C. Mehr Inhalt allein: weiter ⟦trink⟧ °C, nur langsamer | ⟦trink⟧ °C gilt erst nach langer Zeit: dort Zufuhr = Abfuhr |
| i | 2 entfällt | mehrere Wege richtig; am direktesten die Wägung: $Q_V = \Delta m \cdot \Delta h_v$, etwa 10 g in 60 min; Term $\dot{H}_{ab}$ (Dampf) | |
:::

**Experiment**

Beispielwerte, berechnet mit vorgewärmter Tasse (vorläufig bis zum Probelauf; Raum ⟦thU⟧ °C, Milch ⟦thM⟧ °C):

::: {.tabelle art=gitter breiten="2.6 1.34 1.34 1.34 1.34 1.34 1.34 1.34 1.34 1.34 1.34" zeile=1.15 abstand="2 2"}
| $t$ in min | 0 | 5 | 10 | 15 | 20 | 25 | 30 | 35 | 40 | 45 |
|:-----------|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Tasse 1 in °C | ⟦w1_0⟧ | ⟦w1_1⟧ | ⟦w1_2⟧ | ⟦w1_3⟧ | ⟦w1_4⟧ | ⟦w1_5⟧ | ⟦w1_6⟧ | ⟦w1_7⟧ | ⟦w1_8⟧ | ⟦w1_9⟧ |
| Tasse 2 in °C | ⟦w2_0⟧ | ⟦w2_1⟧ | ⟦w2_2⟧ | ⟦w2_3⟧ | ⟦w2_4⟧ | ⟦w2_5⟧ | ⟦w2_6⟧ | ⟦w2_7⟧ | ⟦w2_8⟧ | ⟦w2_9⟧ |
:::

Beide Tassen starten mit ⟦thK0e⟧ °C; Tasse 2 hat bis ⟦dauer⟧ min keine Milch. Fertige Milchkaffees: Tasse 1 ⟦w1_0⟧ °C bei 0 min und ⟦w1_9⟧ °C bei ⟦dauer⟧ min, Tasse 2 ⟦vb2m⟧ °C bei ⟦dauer⟧ min.

**Kurzantworten zum Experiment**

::: {.tabelle art=gitter breiten="1.3 14.7" zeile=1.15 abstand="2 2"}
| **Nr.** | **Kurzantwort** |
|:--------|:----------------|
| 1 | Vorwärmen: Annahme 5. Deckel: Annahme 2. Filz: Annahme 3. Fühler in der Mitte: Annahme 1 (nach der Milch schwenken). |
| 2 | Tasse 2 liegt bis ⟦dauer⟧ min über Tasse 1 und springt beim Zugießen darunter. Erst deutlich über 1 K ist die Reihenfolge sicher (zwei Ablesungen je ±0,5 K). |
| 3 | Am stärksten weichen die Mischtemperaturen ab, weil die Tasse mitmischt. Unterschied etwa ⟦vdiff⟧ statt ⟦dT⟧ K, Tasse 1 bleibt wärmer. |
| 4 | Im Modell größer als in der Realität: Tasse ohne Wärmekapazität, gleiches $kA$. Eher kleiner: konstantes $kA$, kein Dampf. Kaum: Boden auf Filz, Durchmischung, Raum. |
| 5 | Thermobecher: fast kein Unterschied. Ohne Deckel vermutlich größer; das Modell gilt dann nicht mehr. Deutlicher: mehr oder kältere Milch, genaueres Thermometer, Wiederholungen. |
:::
⟫<!-- /kontrolle -->
