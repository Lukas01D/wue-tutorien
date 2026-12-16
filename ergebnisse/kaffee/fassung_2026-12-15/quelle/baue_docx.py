#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
baue_docx.py: Tutoriumsaufgaben im Format der Vorlage "Tutorium 5" (Lehrstuhl
Fluidverfahrenstechnik, Universitaet Paderborn) als Word-Datei bauen.

Eingabe:  Markdown (pandoc-Markdown) mit LaTeX-Formeln und wenigen Markierungen,
          beschrieben in FORMAT_SPEZ.md, Abschnitt 9 "Benutzung".
Ausgabe:  Aufgabenblatt und/oder Loesung. Die Datei setzt auf der jeweiligen
          Vorlage auf: neu geschrieben werden nur word/document.xml, die
          Bildbeziehungen und die Bilddateien. Kopf- und Fusszeile, Logos,
          Seiteneinstellungen, Formatvorlagen, Nummerierungen und Design bleiben
          byte-gleich. Formeln werden echte Word-Formeln (OMML), umgewandelt mit
          pandoc und danach auf die Formatierung der Vorlage gebracht.

Aufruf (Beispiele):
  python3 baue_docx.py demo_eingabe.md                 # beide Dokumente
  python3 baue_docx.py demo_eingabe.md --modus aufgabe -o demo_aufgabe.docx
  python3 baue_docx.py demo_eingabe.md --pruefen --pdf pdf_demo

Benoetigt: Python 3 mit lxml (und Pillow fuer Bildgroessen), pandoc >= 3.0;
fuer --pdf zusaetzlich LibreOffice (soffice) und pdftoppm.
"""

import argparse
import copy
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile

from lxml import etree

try:
    from PIL import Image as PILImage
except ImportError:  # Bildgroesse dann nur mit width und height
    PILImage = None

HIER = os.path.dirname(os.path.abspath(__file__))
STANDARD_VORLAGE = {
    'aufgabe': os.path.join(HIER, '..', 'eingang', 'Tutorium5_Waermebilanzen_I.docx'),
    'loesung': os.path.join(HIER, '..', 'eingang', 'Tutorium5_Waermebilanzen_I_Loesung.docx'),
}
SCHRIFTEN_KONF = os.path.join(HIER, 'pruefung', 'schriften', 'fonts.conf')

# pandoc-Markdown ohne "smart" (Zeichen bleiben wie getippt), ohne "fancy_lists"
# (damit "a) ..." ein normaler Absatz mit Textmarke bleibt, wie in der Vorlage)
EINGABE_FORMAT = 'markdown-smart-fancy_lists-auto_identifiers-example_lists'

NS = {
    'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main',
    'm': 'http://schemas.openxmlformats.org/officeDocument/2006/math',
    'r': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships',
    'wp': 'http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing',
    'a': 'http://schemas.openxmlformats.org/drawingml/2006/main',
    'pic': 'http://schemas.openxmlformats.org/drawingml/2006/picture',
    'pr': 'http://schemas.openxmlformats.org/package/2006/relationships',
    'ct': 'http://schemas.openxmlformats.org/package/2006/content-types',
    'xml': 'http://www.w3.org/XML/1998/namespace',
}
RT_BILD = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/image'
BILD_TYPEN = {'png': 'image/png', 'jpg': 'image/jpeg', 'jpeg': 'image/jpeg',
              'gif': 'image/gif', 'emf': 'image/x-emf', 'wmf': 'image/x-wmf',
              'tif': 'image/tiff', 'tiff': 'image/tiff', 'bmp': 'image/bmp'}


def qn(tag):
    p, l = tag.split(':')
    return '{%s}%s' % (NS[p], l)


def E(tag, attrs=None, *kinder, text=None, nsmap=None):
    """Element bauen: E('w:p', {'w:val': 1}, kind1, kind2, text='...')."""
    e = etree.Element(qn(tag), nsmap=nsmap)
    if attrs:
        for k, v in attrs.items():
            if v is None:
                continue
            e.set(qn(k) if ':' in k else k, str(v))
    for k in kinder:
        if k is not None:
            e.append(k)
    if text is not None:
        e.text = text
    return e


# ---------------------------------------------------------------------------
# Formatwerte der Vorlage (Belege in FORMAT_SPEZ.md)
# ---------------------------------------------------------------------------
BLAU = ('0025AA', 'text2', None)           # Designfarbe Text 2 (UPB-Blau)
GRAU = ('808080', 'background1', '80')     # Loesungen: Hintergrund 1, dunkler 50 %
ROT = ('FF0000', None, None)               # Kontrollergebnisse im Aufgabenblatt
BESCHR_FARBE = ('44546A', None, None)      # Abbildungsbeschriftung
KASTEN_LINIE = '0025AA'                     # Lernziel-Kasten: Linie in UPB-Blau (Designfarbe Text 2)
KASTEN_FUELLUNG = 'EEF1FA'                  # Lernziel-Kasten: sehr helles Blau
TRENN_FARBE = 'BFBFBF'                     # hellgraue Trennlinien in Wertetabellen
TEILMARKE_FETT = True                      # Marken a), a1) fett (Wunsch TL 09.11.2026; Vorlage: normal)
LIT_FARBE = 'FFF2CC'                       # Zweig B: Stellen aus den Buch-Dossiers (Schattierung)
LIT_TAG_FARBE = ('7F6000', None, None)     # Zweig B: Kennung [B..] der Stelle
FORMEL_SPALTEN = (7792, 1270)              # Formeltabelle: Formel | Nummer (twips)
TABELLE_BREITE = 9062                      # Breite der Stoffdaten-Tabelle (twips)
EMU_JE_TWIP = 635
EMU_JE_CM = 360000

SCHRIFT = {
    'major': [('w:asciiTheme', 'majorHAnsi'), ('w:hAnsiTheme', 'majorHAnsi'),
              ('w:cstheme', 'majorHAnsi')],
    'major_cal': [('w:asciiTheme', 'majorHAnsi'), ('w:eastAsia', 'Calibri'),
                  ('w:hAnsiTheme', 'majorHAnsi'), ('w:cstheme', 'majorHAnsi')],
    'cambria': [('w:ascii', 'Cambria'), ('w:hAnsi', 'Cambria')],
    'cambria_cal': [('w:ascii', 'Cambria'), ('w:eastAsia', 'Calibri'), ('w:hAnsi', 'Cambria')],
    'cmath': [('w:ascii', 'Cambria Math'), ('w:hAnsi', 'Cambria Math'),
              ('w:cstheme', 'majorHAnsi')],
    'cmath_l': [('w:ascii', 'Cambria Math'), ('w:hAnsi', 'Cambria Math')],
}

# Zeichenformate (direkte Formatierung wie in der Vorlage)
LAUF = {
    'text': {'schrift': 'major'},
    'theorie': {'schrift': 'major_cal', 'i': True, 'iCs': True},
    'loesung': {'schrift': 'cambria', 'farbe': GRAU, 'sz': 22},
    'titel': {'schrift': 'major', 'b': True, 'farbe': BLAU, 'sz': 40},
    'abschnitt': {'schrift': 'major_cal', 'i': True, 'farbe': BLAU, 'sz': 30},
    'aufgabe': {'schrift': 'major', 'b': True, 'bCs': True, 'farbe': BLAU, 'sz': 30},
    'beschriftung': {'schrift': 'major_cal', 'i': True, 'iCs': True,
                     'farbe': BESCHR_FARBE, 'sz': 18},
    'nr_theorie': {'schrift': 'major_cal', 'i': True, 'iCs': True, 'sz': 20},
    'nr_text': {'schrift': 'major_cal', 'sz': 20},
    'nr_loesung': {'schrift': 'cambria_cal', 'farbe': GRAU},
}

# Absatzformate: abstand = (vor, nach) in twips, Zeilenabstand 1,5 (360 auto)
ABSATZ = {
    'text': {'abstand': (120, 120), 'jc': 'both'},
    'links': {'abstand': (120, 120)},
    'zentriert': {'abstand': (120, 120), 'jc': 'center'},
    'titel': {'abstand': (120, 120), 'jc': 'center'},
    'abschnitt': {'keepNext': True, 'keepLines': True, 'numPr': (1, 0), 'abstand': (120, 120),
                  'ind': (576, None, 576), 'outlineLvl': 1},
    'aufgabe': {'keepNext': True, 'keepLines': True, 'numPr': (1, 0),
                'abstand': (350, 220), 'ind': (939, None, 576), 'outlineLvl': 1},
    'bild': {'keepNext': True, 'abstand': (120, None), 'jc': 'center'},
    'beschriftung': {'abstand': (None, 120), 'jc': 'center'},
}
# Zellen der Vorlage stehen im Blocksatz; links (:---) wird deshalb wie Standard gesetzt
AUSRICHTUNG = {'AlignLeft': 'both', 'AlignCenter': 'center', 'AlignRight': 'right',
               'AlignDefault': 'both'}


def rpr(p):
    """w:rPr in Schema-Reihenfolge aus einem Eigenschafts-Woerterbuch."""
    e = E('w:rPr')
    if p.get('schrift'):
        f = E('w:rFonts')
        for k, v in SCHRIFT[p['schrift']]:
            f.set(qn(k), v)
        e.append(f)
    for k in ('b', 'bCs', 'i', 'iCs', 'smallCaps', 'strike', 'noProof'):
        if p.get(k):
            e.append(E('w:' + k))
    if p.get('farbe'):
        val, theme, shade = p['farbe']
        c = E('w:color', {'w:val': val, 'w:themeColor': theme, 'w:themeShade': shade})
        e.append(c)
    if p.get('sz'):
        e.append(E('w:sz', {'w:val': p['sz']}))
        e.append(E('w:szCs', {'w:val': p['sz']}))
    if p.get('u'):
        e.append(E('w:u', {'w:val': p['u']}))
    if p.get('shd'):
        e.append(E('w:shd', {'w:val': 'clear', 'w:color': 'auto', 'w:fill': p['shd']}))
    if p.get('vertAlign'):
        e.append(E('w:vertAlign', {'w:val': p['vertAlign']}))
    return e


def ppr(spec, lauf_props=None, **extra):
    """w:pPr in Schema-Reihenfolge."""
    s = dict(spec)
    s.update({k: v for k, v in extra.items() if v is not None})
    e = E('w:pPr')
    if s.get('keepNext'):
        e.append(E('w:keepNext'))
    if s.get('keepLines'):
        e.append(E('w:keepLines'))
    if s.get('numPr'):
        ilvl, numid = s['numPr']
        e.append(E('w:numPr', None, E('w:ilvl', {'w:val': ilvl}),
                   E('w:numId', {'w:val': numid})))
    if s.get('rand_oben'):
        # Trennlinie über dem Absatz (Abschnitte des Blatts, Fassung 15.12.2026)
        e.append(E('w:pBdr', None, E('w:top', {'w:val': 'single', 'w:sz': 8, 'w:space': 4,
                                                 'w:color': BLAU[0]})))
    vor, nach = s.get('abstand', (120, 120))
    zeile, regel = s.get('zeile', (360, 'auto'))
    e.append(E('w:spacing', {'w:before': vor, 'w:after': nach, 'w:line': zeile,
                             'w:lineRule': regel}))
    if s.get('ind'):
        left, first, hanging = s['ind']
        e.append(E('w:ind', {'w:left': left, 'w:firstLine': first, 'w:hanging': hanging}))
    if s.get('jc'):
        e.append(E('w:jc', {'w:val': s['jc']}))
    if s.get('outlineLvl') is not None:
        e.append(E('w:outlineLvl', {'w:val': s['outlineLvl']}))
    if lauf_props is not None:
        e.append(rpr(lauf_props))
    return e


_NACH_SHD = {'tabs', 'suppressAutoHyphens', 'kinsoku', 'wordWrap', 'overflowPunct', 'topLinePunct',
             'autoSpaceDE', 'autoSpaceDN', 'bidi', 'adjustRightInd', 'snapToGrid', 'spacing', 'ind',
             'contextualSpacing', 'mirrorIndents', 'suppressOverlap', 'jc', 'textDirection',
             'textAlignment', 'textboxTightWrap', 'outlineLvl', 'divId', 'cnfStyle', 'rPr', 'sectPr',
             'pPrChange'}


def absatz_schattieren(el, farbe):
    """w:shd in jedes w:pPr von el (Absatz oder Tabelle) setzen, in Schema-Reihenfolge."""
    absaetze = [el] if el.tag == qn('w:p') else list(el.iter(qn('w:p')))
    for p in absaetze:
        pp = p.find(qn('w:pPr'))
        if pp is None:
            pp = E('w:pPr')
            p.insert(0, pp)
        if pp.find(qn('w:shd')) is not None:
            continue
        shd = E('w:shd', {'w:val': 'clear', 'w:color': 'auto', 'w:fill': farbe})
        pos = len(pp)
        for i, k in enumerate(pp):
            if k.tag.split('}')[-1] in _NACH_SHD:
                pos = i
                break
        pp.insert(pos, shd)


def lauf(text, props):
    r = E('w:r')
    if props:
        r.append(rpr(props))
    t = E('w:t', text=text)
    if text != text.strip() or '  ' in text:
        t.set(qn('xml:space'), 'preserve')
    r.append(t)
    return r


def feld(instr, ergebnis, props):
    """Feld (SEQ, REF) mit zwischengespeichertem Ergebnis. Liefert (Laeufe, Ergebnis-w:t)."""
    nop = dict(props, noProof=True)
    laeufe = [
        E('w:r', None, rpr(props), E('w:fldChar', {'w:fldCharType': 'begin'})),
        E('w:r', None, rpr(props), E('w:instrText', {'xml:space': 'preserve'}, text=instr)),
        E('w:r', None, rpr(props), E('w:fldChar', {'w:fldCharType': 'separate'})),
        lauf(ergebnis, nop),
        E('w:r', None, rpr(nop), E('w:fldChar', {'w:fldCharType': 'end'})),
    ]
    return laeufe, laeufe[3].find(qn('w:t'))


def tbl_look():
    return E('w:tblLook', {'w:val': '04A0', 'w:firstRow': 1, 'w:lastRow': 0,
                           'w:firstColumn': 1, 'w:lastColumn': 0, 'w:noHBand': 0,
                           'w:noVBand': 1})


def rahmen(seiten):
    """w:tblBorders, die genannten Seiten ohne Linie (wie in der Vorlage)."""
    e = E('w:tblBorders')
    for s in seiten:
        e.append(E('w:' + s, {'w:val': 'none', 'w:sz': 0, 'w:space': 0, 'w:color': 'auto'}))
    return e


def satz_aus(kv, alt=None):
    """Zeilen- und Absatzabstand aus Bereichsattributen: abstand="vor nach" (pt), zeile=1.3 (Vielfaches)."""
    satz = dict(alt or {})
    if kv.get('abstand'):
        vor, nach = [float(x.replace(',', '.')) for x in kv['abstand'].split()]
        satz['abstand'] = (int(vor * 20), int(nach * 20))
    if kv.get('zeile'):
        satz['zeile'] = (int(round(float(kv['zeile'].replace(',', '.')) * 240)), 'auto')
    return satz or None


def laenge_emu(s, textbreite_emu):
    """'6cm', '60mm', '2.5in', '12pt', '300px', '50%' -> EMU."""
    if s is None:
        return None
    s = str(s).strip().replace(',', '.')
    m = re.fullmatch(r'([0-9.]+)\s*(cm|mm|in|pt|px|%)?', s)
    if not m:
        raise ValueError('Laenge nicht lesbar: %r' % s)
    z, e = float(m.group(1)), (m.group(2) or 'px')
    faktor = {'cm': EMU_JE_CM, 'mm': EMU_JE_CM / 10, 'in': 914400, 'pt': 12700,
              'px': 914400 / 96}
    if e == '%':
        return int(textbreite_emu * z / 100)
    return int(z * faktor[e])


# ---------------------------------------------------------------------------
# pandoc: Eingabe lesen und Formeln nach OMML umwandeln
# ---------------------------------------------------------------------------
def pandoc_ast(pfad):
    res = subprocess.run(['pandoc', '-f', EINGABE_FORMAT, '-t', 'json', pfad],
                         capture_output=True, text=True)
    if res.returncode != 0:
        raise SystemExit('pandoc konnte die Eingabe nicht lesen:\n' + res.stderr)
    if res.stderr.strip():
        print('pandoc meldet:\n' + res.stderr.strip(), file=sys.stderr)
    return json.loads(res.stdout)


def tex_vorbereiten(tex):
    """\\tag{...} und \\label{...} aus der Formel herausloesen."""
    tag = label = None
    m1 = re.search(r'\\tag\*?\{([^{}]*)\}', tex)
    if m1:
        tag = m1.group(1).strip()
        tex = tex[:m1.start()] + tex[m1.end():]
    m2 = re.search(r'\\label\{([^{}]*)\}', tex)
    if m2:
        label = m2.group(1).strip()
        tex = tex[:m2.start()] + tex[m2.end():]
    return tex.strip(), tag, label


def formeln_sammeln(ast):
    liste = []

    def lauf_durch(x):
        if isinstance(x, dict):
            if x.get('t') == 'Math':
                art, tex = x['c'][0]['t'], x['c'][1]
                tex2, tag, label = tex_vorbereiten(tex)
                x['_fid'] = len(liste)
                liste.append({'tex': tex2, 'display': art == 'DisplayMath', 'tag': tag,
                              'label': label, 'orig': tex})
                return
            for v in x.values():
                lauf_durch(v)
        elif isinstance(x, list):
            for v in x:
                lauf_durch(v)

    lauf_durch(ast['blocks'])
    return liste


def formeln_umwandeln(liste, api):
    """Alle Formeln in einem pandoc-Lauf nach OMML; liefert je Formel ein m:oMath."""
    if not liste:
        return []
    bloecke = [{'t': 'Para', 'c': [{'t': 'Math', 'c': [
        {'t': 'DisplayMath' if f['display'] else 'InlineMath'}, f['tex']]}]} for f in liste]
    doc = {'pandoc-api-version': api, 'meta': {}, 'blocks': bloecke}
    with tempfile.TemporaryDirectory() as td:
        ziel = os.path.join(td, 'formeln.docx')
        res = subprocess.run(['pandoc', '-f', 'json', '-t', 'docx', '-o', ziel],
                             input=json.dumps(doc), capture_output=True, text=True)
        if res.returncode != 0:
            raise SystemExit('pandoc konnte die Formeln nicht umwandeln:\n' + res.stderr)
        with zipfile.ZipFile(ziel) as z:
            xml = z.read('word/document.xml')
    absaetze = etree.fromstring(xml).find(qn('w:body')).findall(qn('w:p'))
    if len(absaetze) != len(liste):
        raise SystemExit('Formelumwandlung: %d Formeln, aber %d Absaetze' % (len(liste), len(absaetze)))
    erg, fehler = [], []
    for f, p in zip(liste, absaetze):
        om = p.find('.//' + qn('m:oMath'))
        if om is None:
            fehler.append(f['orig'])
        erg.append(om)
    if fehler:
        raise SystemExit('Diese Formeln kann pandoc nicht in Word-Formeln umwandeln:\n  '
                         + '\n  '.join(fehler))
    return erg


# OMML-Strukturen und ihre Eigenschaftselemente (fuer m:ctrlPr)
STRUKTUR_PR = {'acc': 'accPr', 'bar': 'barPr', 'box': 'boxPr', 'borderBox': 'borderBoxPr',
               'd': 'dPr', 'eqArr': 'eqArrPr', 'f': 'fPr', 'func': 'funcPr',
               'groupChr': 'groupChrPr', 'limLow': 'limLowPr', 'limUpp': 'limUppPr',
               'm': 'mPr', 'nary': 'naryPr', 'phant': 'phantPr', 'rad': 'radPr',
               'sPre': 'sPrePr', 'sSub': 'sSubPr', 'sSubSup': 'sSubSupPr', 'sSup': 'sSupPr'}
FUNKTIONEN = {'exp', 'ln', 'log', 'lg', 'sin', 'cos', 'tan', 'cot', 'sinh', 'cosh',
              'tanh', 'arcsin', 'arccos', 'arctan', 'min', 'max', 'det'}
# Reihenfolge der Kinder laut Schema (shared-math.xsd); pandoc schreibt z. B.
# in m:dPr endChr vor sepChr, das waere nicht schemagerecht
PR_REIHENFOLGE = {
    'dPr': ['begChr', 'sepChr', 'endChr', 'grow', 'shp', 'ctrlPr'],
    'naryPr': ['chr', 'limLoc', 'grow', 'subHide', 'supHide', 'ctrlPr'],
    'fPr': ['type', 'ctrlPr'],
    'accPr': ['chr', 'ctrlPr'],
    'radPr': ['degHide', 'ctrlPr'],
    'groupChrPr': ['chr', 'pos', 'vertJc', 'ctrlPr'],
    'barPr': ['pos', 'ctrlPr'],
    'mPr': ['baseJc', 'plcHide', 'rSpRule', 'cGpRule', 'rSp', 'cSp', 'cGp', 'mcs', 'ctrlPr'],
    'eqArrPr': ['baseJc', 'maxDist', 'objDist', 'rSpRule', 'rSp', 'ctrlPr'],
    'sSubSupPr': ['alnScr', 'ctrlPr'],
    'boxPr': ['opEmu', 'noBreak', 'diff', 'brk', 'aln', 'ctrlPr'],
    'mcPr': ['count', 'mcJc'],
    'phantPr': ['show', 'zeroWid', 'zeroAsc', 'zeroDesc', 'transp', 'ctrlPr'],
    'borderBoxPr': ['hideTop', 'hideBot', 'hideLeft', 'hideRight', 'strikeH', 'strikeV',
                    'strikeBLTR', 'strikeTLBR', 'ctrlPr'],
    'rPr': ['lit', 'nor', 'scr', 'sty', 'brk', 'aln'],
}


def schema_reihenfolge(om):
    for el in om.iter():
        if etree.QName(el).namespace != NS['m']:
            continue
        ordnung = PR_REIHENFOLGE.get(etree.QName(el).localname)
        if not ordnung:
            continue
        if etree.QName(el).localname == 'rPr' and el.find(qn('m:nor')) is not None:
            for st in el.findall(qn('m:sty')) + el.findall(qn('m:scr')):
                el.remove(st)      # m:nor schliesst m:sty und m:scr aus
        kinder = list(el)
        kinder.sort(key=lambda k: ordnung.index(etree.QName(k).localname)
                    if etree.QName(k).localname in ordnung else len(ordnung))
        for k in kinder:
            el.remove(k)
        for k in kinder:
            el.append(k)


def _nur_t(r):
    """True, wenn ein m:r nur (m:rPr) und genau ein m:t enthaelt."""
    kinder = [k for k in r if k.tag != qn('m:rPr')]
    return len(kinder) == 1 and kinder[0].tag == qn('m:t')


def omml_formatieren(om, props, aufrecht=False):
    """OMML von pandoc auf die Schreibweise der Vorlage bringen (Kopie)."""
    om = copy.deepcopy(om)
    # 1. Zeichen: Aufzaehlungspunkt als Malpunkt der Vorlage (U+2219);
    #    m:sty="p" nur dort behalten, wo Buchstaben stehen (Ziffern, Operatoren
    #    und Satzzeichen stehen in Word ohnehin aufrecht).
    for r in om.iter(qn('m:r')):
        t = r.find(qn('m:t'))
        if t is not None and t.text:
            t.text = t.text.replace('\u2022', '\u2219')
        txt = t.text if t is not None and t.text else ''
        rp = r.find(qn('m:rPr'))
        if rp is not None:
            sty = rp.find(qn('m:sty'))
            if (sty is not None and sty.get(qn('m:val')) == 'p'
                    and rp.find(qn('m:nor')) is None
                    and not any(ch.isalpha() for ch in txt)):
                rp.remove(sty)
            if len(rp) == 0:
                r.remove(rp)
    # 2. Funktionsnamen (exp, ln, ...) als m:func wie in der Vorlage
    for r in list(om.iter(qn('m:r'))):
        rp, t = r.find(qn('m:rPr')), r.find(qn('m:t'))
        if rp is None or t is None or (t.text or '') not in FUNKTIONEN:
            continue
        if rp.find(qn('m:sty')) is None:
            continue
        nxt = r.getnext()
        if nxt is None or etree.QName(nxt).namespace != NS['m']:
            continue
        eltern = r.getparent()
        pos = eltern.index(r)
        eltern.remove(r)
        eltern.remove(nxt)
        func = E('m:func', None, E('m:funcPr'), E('m:fName', None, r), E('m:e', None, nxt))
        eltern.insert(pos, func)
    # 3. benachbarte Laeufe mit gleichen Eigenschaften zusammenfassen
    #    (ergibt z. B. "351,15K" und "=78\u00b0C" als ein Lauf wie in der Vorlage)
    def schluessel(r):
        rp = r.find(qn('m:rPr'))
        return etree.tostring(rp) if rp is not None else b''
    for eltern in [om] + list(om.iter()):
        vorher = None
        for k in list(eltern):
            if k.tag == qn('m:r') and _nur_t(k):
                if vorher is not None and schluessel(vorher) == schluessel(k):
                    tv, tk = vorher.find(qn('m:t')), k.find(qn('m:t'))
                    tv.text = (tv.text or '') + (tk.text or '')
                    eltern.remove(k)
                    continue
                vorher = k
            else:
                vorher = None
    # 4. Laufformat (Schrift, Farbe, Groesse) an jeden Lauf
    for r in om.iter(qn('m:r')):
        alt = r.find(qn('w:rPr'))
        if alt is not None:
            r.remove(alt)
        if aufrecht:
            t = r.find(qn('m:t'))
            if t is not None and any(ch.isalpha() for ch in (t.text or '')):
                rp = r.find(qn('m:rPr'))
                if rp is None:
                    rp = E('m:rPr')
                    r.insert(0, rp)
                if rp.find(qn('m:sty')) is None and rp.find(qn('m:nor')) is None:
                    rp.append(E('m:sty', {'m:val': 'p'}))
        pos = 1 if (len(r) and r[0].tag == qn('m:rPr')) else 0
        r.insert(pos, rpr(props))
        for t in r.findall(qn('m:t')):
            if t.text and (t.text != t.text.strip()):
                t.set(qn('xml:space'), 'preserve')
    # 5. m:ctrlPr in jede Struktur (Bruchstrich, Klammern, Wurzel in Farbe/Schrift)
    ctrl = dict(props, i=True)
    for el in list(om.iter()):
        lokal = etree.QName(el).localname
        if etree.QName(el).namespace != NS['m'] or lokal not in STRUKTUR_PR:
            continue
        pr = el.find(qn('m:' + STRUKTUR_PR[lokal]))
        if pr is None:
            pr = E('m:' + STRUKTUR_PR[lokal])
            el.insert(0, pr)
        for alt in pr.findall(qn('m:ctrlPr')):
            pr.remove(alt)
        pr.append(E('m:ctrlPr', None, rpr(ctrl)))
    schema_reihenfolge(om)
    return om


# ---------------------------------------------------------------------------
# Aufbau des Dokumentinhalts
# ---------------------------------------------------------------------------
class Ctx:
    FELDER = ('art', 'rot', 'jc', 'zelle', 'tabelle', 'ebene', 'aufrecht', 'hinweis',
              'fett', 'liste_erst', 'einzug', 'kompakt', 'zusammen', 'lit', 'satz', 'kursiv')

    def __init__(self, **kw):
        self.art = 'text'        # text | theorie | loesung
        self.rot = False         # Kontrollergebnis (rot)
        self.jc = None           # Ausrichtung erzwingen
        self.zelle = False       # in einer Zelle einer Datentabelle
        self.tabelle = False     # in einer Tabelle: 10 pt ausdruecklich setzen, weil die
                                 # Tabellenformatvorlagen der Vorlage 11 pt vorgeben
        self.ebene = None        # Aufzaehlungsebene
        self.aufrecht = False    # Formeln aufrecht (m:sty p)
        self.hinweis = None      # [True] solange "Hinweis:" noch fehlt
        self.fett = False
        self.liste_erst = None   # [True] solange der Aufzaehlungspunkt noch fehlt
        self.einzug = None       # linker Einzug (twips) fuer Folgeabsaetze in Listen
        self.kompakt = False     # Zellen eines Messblatts: ohne Absatzabstand, einzeilig
        self.zusammen = False    # Tabellenzeile mit der naechsten zusammenhalten (Tabelle nicht teilen)
        self.lit = False         # Zweig B: Stelle aus den Buch-Dossiers (Laeufe schattiert)
        self.satz = None         # eigener Zeilen- und Absatzabstand {'abstand': (vor, nach), 'zeile': (w, 'auto')}
        self.kursiv = False      # Erzählsätze zwischen den Teilen und Einleitung der Abschnitte (kursiv)
        for k, v in kw.items():
            setattr(self, k, v)

    def mit(self, **kw):
        n = Ctx(**{k: getattr(self, k) for k in self.FELDER})
        for k, v in kw.items():
            setattr(n, k, v)
        return n


class Bau:
    def __init__(self, modus, basis, omml, finfo, numid_aufz, textbreite):
        self.modus = modus
        self.basis = basis
        self.omml = omml
        self.finfo = finfo
        self.numid_aufz = numid_aufz
        self.textbreite = textbreite                     # twips
        self.textbreite_emu = textbreite * EMU_JE_TWIP
        self.breite = textbreite                         # verfuegbare Breite im Ziel
        self.wurzel = E('w:body')
        self.ziel = self.wurzel
        self.zaehler = {'Formel': 0, 'Abbildung': 0, 'Tabelle': 0}
        self.bm_id = 100
        self.docpr_id = 100
        self.bilder = {}          # Pfad -> (rId, Dateiname)
        self.labels = {}          # Marke -> (Lesezeichen, Anzeigetext)
        self.bm_namen = set()
        self.refs = []            # (Marke, instrText-Element, Ergebnis-w:t, Laeufe)
        self.anker = None         # noch nicht platzierter Lauf mit freigestelltem Bild
        self.offenes_bild = False
        self.formeltab = None
        self.formeltab_art = None
        self.warnungen = []

    # -- Hilfen ---------------------------------------------------------
    def warn(self, text):
        if text not in self.warnungen:
            self.warnungen.append(text)

    def letztes(self):
        return self.ziel[-1] if len(self.ziel) else None

    def anhaengen(self, el):
        if el.tag == qn('w:tbl') and self.letztes() is not None and self.letztes().tag == qn('w:tbl'):
            self.ziel.append(self.mini_absatz())
        if el.tag == qn('w:tbl'):
            self.einleitung_halten()
        self.ziel.append(el)
        return el

    def vorigen_halten(self):
        """Vorigen Absatz (Frage) mit dem folgenden Kontrollergebnis auf einer Seite halten."""
        p = self.letztes()
        if p is None or p.tag != qn('w:p'):
            return
        ppr_el = p.find(qn('w:pPr'))
        if ppr_el is None:
            ppr_el = E('w:pPr')
            p.insert(0, ppr_el)
        if ppr_el.find(qn('w:keepNext')) is None:
            pos = 1 if (len(ppr_el) and ppr_el[0].tag == qn('w:pStyle')) else 0
            ppr_el.insert(pos, E('w:keepNext'))

    def einleitung_halten(self):
        """Ein Absatz, der mit einem Doppelpunkt auf eine Tabelle oder Formel hinfuehrt,
        bleibt mit ihr auf einer Seite (Absatz mit naechstem zusammenhalten)."""
        p = self.letztes()
        if p is None or p.tag != qn('w:p'):
            return
        text = ''.join(t.text or '' for t in p.iter(qn('w:t'), qn('m:t'))).rstrip()
        if not text.endswith(':'):
            return
        ppr_el = p.find(qn('w:pPr'))
        if ppr_el is None:
            ppr_el = E('w:pPr')
            p.insert(0, ppr_el)
        if ppr_el.find(qn('w:keepNext')) is not None:
            return
        pos = 1 if (len(ppr_el) and ppr_el[0].tag == qn('w:pStyle')) else 0
        ppr_el.insert(pos, E('w:keepNext'))

    def neue_bm(self, marke):
        h = int(hashlib.md5(marke.encode('utf-8')).hexdigest(), 16) % 10 ** 9
        name = '_Ref%09d' % h
        while name in self.bm_namen:
            h = (h + 1) % 10 ** 9
            name = '_Ref%09d' % h
        self.bm_namen.add(name)
        self.bm_id += 1
        return name, self.bm_id

    def lauf_props(self, ctx):
        if ctx.art == 'loesung':
            p = dict(LAUF['loesung'])
        elif ctx.art == 'theorie':
            p = dict(LAUF['theorie'])
        else:
            p = dict(LAUF['text'])
        if ctx.tabelle and ctx.art != 'loesung':
            p['sz'] = 20
            p['schrift'] = 'major_cal'
        if ctx.rot:
            p['farbe'] = ROT
        if ctx.fett:
            p.update(b=True, bCs=True)
        if ctx.lit:
            p['shd'] = LIT_FARBE
        if ctx.kursiv:
            p.update(i=True, iCs=True)
        return p

    def mathe_props(self, ctx):
        if ctx.art == 'loesung':
            p = {'schrift': 'cmath_l', 'farbe': GRAU}
        elif ctx.art == 'beschriftung':
            p = {'schrift': 'cmath', 'farbe': BESCHR_FARBE, 'sz': 18}
        elif ctx.art == 'theorie' or ctx.zelle or ctx.tabelle:
            p = {'schrift': 'cmath', 'sz': 20}
        else:
            p = {'schrift': 'cmath'}
        if ctx.rot:
            p['farbe'] = ROT
        if ctx.lit:
            p['shd'] = LIT_FARBE
        return p

    def mathe(self, knoten, ctx):
        fid = knoten['_fid']
        return omml_formatieren(self.omml[fid], self.mathe_props(ctx), ctx.aufrecht)

    # -- freigestelltes Bild (rechts, Text umfliesst) ---------------------
    def anker_platzieren(self, p):
        """Wartenden Bildanker als ersten Lauf in Absatz p setzen."""
        if self.anker is not None:
            pos = 1 if (len(p) and p[0].tag == qn('w:pPr')) else 0
            p.insert(pos, self.anker)
            self.anker = None

    def mini_absatz(self, *laeufe):
        """Absatz mit 1 pt Hoehe (Traeger fuer Anker oder Umbruch unter Bild)."""
        p = E('w:p', None, ppr({'abstand': (0, 0), 'zeile': (240, 'auto')}, {'sz': 2}))
        for l in laeufe:
            p.append(l)
        return p

    def unter_bild(self):
        """Folgenden Inhalt unter freigestellte Bilder setzen (Umbruch mit clear=all)."""
        p = self.mini_absatz(E('w:r', None, rpr({'sz': 2}),
                               E('w:br', {'w:type': 'textWrapping', 'w:clear': 'all'})))
        self.anker_platzieren(p)
        self.anhaengen(p)
        self.offenes_bild = False

    def anker_ohne_text(self):
        if self.anker is not None:
            p = self.mini_absatz()
            self.anker_platzieren(p)
            self.anhaengen(p)

    # -- Bloecke ----------------------------------------------------------
    def bloecke(self, bloecke, ctx):
        for b in bloecke:
            self.block(b, ctx)

    def block(self, b, ctx):
        t = b['t']
        c = b.get('c')
        if t in ('Para', 'Plain'):
            self.para(c, ctx)
        elif t == 'Header':
            self.ueberschrift(c[0], c[1], c[2], ctx)
        elif t == 'BulletList':
            self.aufzaehlung(c, ctx)
        elif t == 'OrderedList':
            self.nummerierung(c[0], c[1], ctx)
        elif t == 'Div':
            self.div(c[0], c[1], ctx)
        elif t == 'Figure':
            self.figur(c, ctx)
        elif t == 'Table':
            self.tabelle(c, ctx, {})
        elif t == 'RawBlock':
            fmt, s = c
            if fmt in ('tex', 'latex') and s.strip() in ('\\newpage', '\\pagebreak', '\\clearpage'):
                self.seitenumbruch()
            elif fmt == 'html' and s.strip().startswith('<!--'):
                pass                                   # Kommentar in der Eingabe
            else:
                self.warn('Roher Block (%s) ignoriert: %s' % (fmt, s.strip()[:40]))
        elif t == 'BlockQuote':
            self.bloecke(c, ctx)
        elif t == 'LineBlock':
            for zeile in c:
                self.para(zeile, ctx)
        elif t == 'CodeBlock':
            self.warn('Codeblock als normaler Text gesetzt')
            for zeile in c[1].split('\n'):
                self.para([{'t': 'Str', 'c': zeile}], ctx)
        elif t == 'DefinitionList':
            for begriff, defs in c:
                self.para(begriff, ctx.mit(fett=True))
                for d in defs:
                    self.bloecke(d, ctx)
        elif t == 'HorizontalRule':
            self.warn('Trennlinie (---) wird nicht gesetzt; Seitenumbruch: ::: seitenumbruch')
        else:
            self.warn('Unbekannter Block %s ignoriert' % t)

    # -- Absaetze ---------------------------------------------------------
    @staticmethod
    def _leer(x):
        return x['t'] in ('Space', 'SoftBreak', 'LineBreak')

    def segmentieren(self, xs):
        """Inlines in Textstuecke und Gruppen abgesetzter Formeln zerlegen."""
        seg = []
        for x in xs:
            istformel = x['t'] == 'Math' and x['c'][0]['t'] == 'DisplayMath'
            if istformel:
                if seg and seg[-1][0] == 'formel':
                    seg[-1][1].append(x)
                else:
                    # Leerraum am Ende des Textstuecks entfernen
                    if seg and seg[-1][0] == 'text':
                        while seg[-1][1] and self._leer(seg[-1][1][-1]):
                            seg[-1][1].pop()
                    seg.append(['formel', [x]])
            else:
                if seg and seg[-1][0] == 'formel' and self._leer(x):
                    continue  # Leerraum zwischen Formeln
                if not seg or seg[-1][0] != 'text':
                    seg.append(['text', []])
                seg[-1][1].append(x)
        erg = []
        for typ, inh in seg:
            if typ == 'text':
                while inh and self._leer(inh[0]):
                    inh.pop(0)
                while inh and self._leer(inh[-1]):
                    inh.pop()
                if not inh:
                    continue
            erg.append((typ, inh))
        return erg

    def para(self, xs, ctx):
        # Absatz nur aus einem Bild: freigestellt (.rechts) oder zentriert
        echte = [x for x in xs if not self._leer(x)]
        if len(echte) == 1 and echte[0]['t'] == 'Image':
            klassen = echte[0]['c'][0][1]
            if 'rechts' in klassen:
                self.bild_rechts(echte[0], ctx)
            else:
                self.abbildung(echte[0], [], '', ctx, klassen)
            return
        for typ, inh in self.segmentieren(xs):
            if typ == 'formel':
                self.formelgruppe(inh, ctx)
            elif ctx.rot and all(x['t'] == 'Math' or self._leer(x) for x in inh):
                # Kontrollergebnis nur aus Formel(n): abgesetzt und zentriert
                self.formelgruppe([x for x in inh if x['t'] == 'Math'], ctx)
            else:
                self.textabsatz(inh, ctx)

    def textabsatz(self, xs, ctx):
        props = self.lauf_props(ctx)
        if ctx.art == 'loesung':
            spec = ABSATZ['links']
        else:
            spec = ABSATZ['text']
        extra = {}
        hinweis = ctx.hinweis is not None and ctx.hinweis[0]
        if hinweis:
            spec = ABSATZ['links']
            ctx.hinweis[0] = False
        if ctx.jc:
            extra['jc'] = ctx.jc
        if ctx.kompakt:
            spec = dict(spec, abstand=(40, 40), zeile=(240, 'auto'))
        if ctx.zusammen:
            extra['keepNext'] = True
        if ctx.satz:
            spec = dict(spec, **ctx.satz)
        if ctx.ebene is not None and ctx.liste_erst is not None and ctx.liste_erst[0]:
            extra['numPr'] = (ctx.ebene, self.numid_aufz)
            ctx.liste_erst[0] = False
        elif ctx.einzug:
            extra['ind'] = (ctx.einzug, None, None)
        echte = [x for x in xs if not self._leer(x)]
        if not ctx.tabelle and (ctx.fett or (echte and all(x['t'] == 'Strong' for x in echte))):
            extra['keepNext'] = True     # Zwischenueberschrift bleibt beim Folgenden
        p = E('w:p', None, ppr(spec, props, **extra))
        if ctx.rot and not ctx.zelle:
            self.vorigen_halten()
        self.anker_platzieren(p)
        kinder = []
        xs = list(xs)
        # Teilaufgabe "a)" als eigener Lauf (wie in der Vorlage)
        if (ctx.art in ('text', 'loesung') and not ctx.zelle and xs and xs[0]['t'] == 'Str'
                and re.fullmatch(r'[a-z][0-9]?\)|Zusatz\)', xs[0]['c'])):
            fett = dict(b=True, bCs=True) if TEILMARKE_FETT else dict(bCs=True)
            kinder.append(lauf(xs[0]['c'], dict(props, **fett)))
            xs = xs[1:]
        if hinweis:
            kinder.append(lauf('Hinweis:', dict(props, b=True, bCs=True, u='single')))
            xs = [{'t': 'Space'}] + xs
        self.inlines(xs, props, ctx, kinder)
        for k in kinder:
            p.append(k)
        return self.anhaengen(p)

    def inlines(self, xs, props, ctx, aus):
        puffer = []

        def leeren():
            if puffer:
                aus.append(lauf(''.join(puffer), props))
                puffer.clear()

        for x in xs:
            t = x['t']
            c = x.get('c')
            if t == 'Str':
                puffer.append(c)
            elif t in ('Space', 'SoftBreak'):
                puffer.append(' ')
            elif t == 'LineBreak':
                leeren()
                aus.append(E('w:r', None, rpr(props), E('w:br')))
            elif t == 'Emph':
                leeren()
                p2 = dict(props)
                if p2.get('i'):
                    p2.pop('i', None)
                    p2.pop('iCs', None)
                else:
                    p2.update(i=True, iCs=True)
                self.inlines(c, p2, ctx, aus)
            elif t == 'Strong':
                leeren()
                self.inlines(c, dict(props, b=True, bCs=True), ctx, aus)
            elif t == 'Underline':
                leeren()
                self.inlines(c, dict(props, u='single'), ctx, aus)
            elif t == 'Strikeout':
                leeren()
                self.inlines(c, dict(props, strike=True), ctx, aus)
            elif t == 'Superscript':
                leeren()
                self.inlines(c, dict(props, vertAlign='superscript'), ctx, aus)
            elif t == 'Subscript':
                leeren()
                self.inlines(c, dict(props, vertAlign='subscript'), ctx, aus)
            elif t == 'SmallCaps':
                leeren()
                self.inlines(c, dict(props, smallCaps=True), ctx, aus)
            elif t == 'Quoted':
                auf, zu = ('\u201e', '\u201c') if c[0]['t'] == 'DoubleQuote' else ('\u201a', '\u2018')
                puffer.append(auf)
                leeren()
                self.inlines(c[1], props, ctx, aus)
                puffer.append(zu)
            elif t == 'Code':
                puffer.append(c[1])
            elif t == 'Math':
                leeren()
                aus.append(self.mathe(x, ctx))
            elif t == 'Span':
                leeren()
                klassen = c[0][1]
                p2, ctx2 = dict(props), ctx
                if 'rot' in klassen:
                    p2['farbe'] = ROT
                    ctx2 = ctx2.mit(rot=True)
                if 'aufrecht' in klassen:
                    ctx2 = ctx2.mit(aufrecht=True)
                if 'underline' in klassen:
                    p2['u'] = 'single'
                if 'fett' in klassen:
                    p2.update(b=True, bCs=True)
                if 'gross' in klassen:
                    p2['sz'] = 24
                if 'lit' in klassen:
                    p2['shd'] = LIT_FARBE
                    ctx2 = ctx2.mit(lit=True)
                if 'littag' in klassen:
                    p2.update(sz=16, b=True, bCs=True, farbe=LIT_TAG_FARBE)
                self.inlines(c[1], p2, ctx2, aus)
            elif t == 'Link':
                leeren()
                self.inlines(c[1], props, ctx, aus)
            elif t == 'Image':
                leeren()
                aus.append(self.bild_lauf(x, 'inline'))
            elif t == 'Cite':
                leeren()
                self.querverweis(x, props, ctx, aus)
            elif t == 'RawInline':
                fmt, s = c
                if s.strip() in ('\\newline', '\\\\'):
                    leeren()
                    aus.append(E('w:r', None, rpr(props), E('w:br')))
                elif fmt == 'html' and s.strip().startswith('<!--'):
                    pass
                else:
                    self.warn('Roher Text (%s) ignoriert: %s' % (fmt, s.strip()[:40]))
            elif t == 'Note':
                self.warn('Fussnoten werden nicht unterstuetzt (ausgelassen)')
            else:
                self.warn('Unbekanntes Element %s ignoriert' % t)
        leeren()

    def querverweis(self, x, props, ctx, aus):
        zitate, ersatz = x['c']
        bekannt = [z for z in zitate if re.match(r'(abb|gl|tab):', z['citationId'])
                   or z['citationId'] in self.finfo_labels()]
        if not bekannt:
            self.inlines(ersatz, props, ctx, aus)
            return
        for i, z in enumerate(zitate):
            if i:
                aus.append(lauf(', ', props))
            if z.get('citationPrefix'):
                self.inlines(z['citationPrefix'] + [{'t': 'Space'}], props, ctx, aus)
            laeufe, t = feld(' REF ? \\h ', '??', props)
            self.refs.append((z['citationId'], laeufe[1].find(qn('w:instrText')), t, laeufe))
            aus.extend(laeufe)
            if z.get('citationSuffix'):
                self.inlines(z['citationSuffix'], props, ctx, aus)

    def finfo_labels(self):
        return {f['label'] for f in self.finfo if f['label']}

    # -- Formeln ----------------------------------------------------------
    def formelgruppe(self, knoten, ctx):
        infos = [self.finfo[k['_fid']] for k in knoten]
        nummeriert = any(i['tag'] is not None for i in infos)
        if ctx.art == 'loesung' or nummeriert:
            tab = self.formeltabelle(ctx)
            zeile = []
            for k, info in zip(knoten, infos):
                zeile.append(k)
                if info['tag'] is not None:
                    self.formelzeile(tab, zeile, info, ctx)
                    zeile = []
            if zeile:
                self.formelzeile(tab, zeile, None, ctx)
            return
        for k in knoten:
            mark = self.lauf_props(ctx)
            mark.pop('i', None)
            mark.pop('iCs', None)
            p = E('w:p', None, ppr(ABSATZ['zentriert'], mark))
            if self.anker is not None:
                self.anker_ohne_text()
            if ctx.rot and not ctx.zelle:
                self.vorigen_halten()
            p.append(E('m:oMathPara', None, self.mathe(k, ctx)))
            self.anhaengen(p)

    def formeltabelle(self, ctx):
        art = 'loesung' if ctx.art == 'loesung' else 'text'
        if (self.formeltab is not None and self.letztes() is self.formeltab
                and self.formeltab_art == art):
            return self.formeltab
        if self.anker is not None:
            self.anker_ohne_text()
        stil = 'Tabellenraster3' if art == 'loesung' else 'Tabellenraster2'
        tab = E('w:tbl', None,
                E('w:tblPr', None, E('w:tblStyle', {'w:val': stil}),
                  E('w:tblW', {'w:w': 0, 'w:type': 'auto'}),
                  rahmen(('top', 'left', 'bottom', 'right', 'insideH', 'insideV')),
                  tbl_look()),
                E('w:tblGrid', None, E('w:gridCol', {'w:w': self.formel_spalte()}),
                  E('w:gridCol', {'w:w': FORMEL_SPALTEN[1]})))
        self.anhaengen(tab)
        self.formeltab, self.formeltab_art = tab, art
        return tab

    def formel_spalte(self):
        """Breite der Formelspalte: 7792 twips wie in der Vorlage, in schmaleren
        Bereichen (Zelle neben einem Bild) entsprechend weniger."""
        return max(1500, FORMEL_SPALTEN[0] - (self.textbreite - self.breite))

    def formelzeile(self, tab, knoten, info, ctx):
        loesung = ctx.art == 'loesung'
        if not loesung:
            ctx = ctx.mit(tabelle=True)
        mark = self.lauf_props(ctx)
        if loesung:
            mark = {'schrift': 'cambria', 'farbe': GRAU}
        tc1 = E('w:tc', None, E('w:tcPr', None,
                                E('w:tcW', {'w:w': self.formel_spalte(), 'w:type': 'dxa'}),
                                E('w:vAlign', {'w:val': 'center'})))
        fspec = ABSATZ['zentriert'] if loesung else ABSATZ['text']
        if ctx.satz and not loesung:
            fspec = dict(fspec, **ctx.satz)
        for k in knoten:
            p = E('w:p', None, ppr(fspec, mark))
            p.append(E('m:oMathPara', None, self.mathe(k, ctx)))
            tc1.append(p)
        tc2 = E('w:tc', None, E('w:tcPr', None,
                                E('w:tcW', {'w:w': FORMEL_SPALTEN[1], 'w:type': 'dxa'}),
                                E('w:vAlign', {'w:val': 'center'})))
        if loesung:
            nprops = LAUF['nr_loesung']
        elif ctx.art == 'theorie':
            nprops = LAUF['nr_theorie']
        else:
            nprops = LAUF['nr_text']
        p2 = E('w:p', None, ppr(ABSATZ['links'] if loesung else fspec, nprops))
        if info is not None:
            tag, label = info['tag'], info['label']
            kinder = []
            if label:
                bm, bid = self.neue_bm(label)
                kinder.append(E('w:bookmarkStart', {'w:id': bid, 'w:name': bm}))
            kinder.append(lauf('(', nprops))
            if tag in ('*', ''):
                self.zaehler['Formel'] += 1
                nr = str(self.zaehler['Formel'])
                laeufe, _ = feld(' SEQ Formel \\* ARABIC \\s 1 ', nr, nprops)
                kinder.extend(laeufe)
            else:
                nr = tag
                kinder.append(lauf(tag, nprops))
            kinder.append(lauf(')', nprops))
            if label:
                kinder.append(E('w:bookmarkEnd', {'w:id': bid}))
                self.labels[label] = (bm, '(%s)' % nr)
            for k in kinder:
                p2.append(k)
        tc2.append(p2)
        # Zeilen einer Formelgruppe zusammenhalten (Formel und Zahlenzeile auf einer Seite)
        vorige = [z for z in tab if z.tag == qn('w:tr')]
        if vorige:
            for p_alt in vorige[-1].iter(qn('w:p')):
                ppr_el = p_alt.find(qn('w:pPr'))
                if ppr_el is None:
                    ppr_el = E('w:pPr')
                    p_alt.insert(0, ppr_el)
                if ppr_el.find(qn('w:keepNext')) is None:
                    pos = 1 if (len(ppr_el) and ppr_el[0].tag == qn('w:pStyle')) else 0
                    ppr_el.insert(pos, E('w:keepNext'))
        tab.append(E('w:tr', None, E('w:trPr', None, E('w:cantSplit')), tc1, tc2))

    # -- Ueberschriften ---------------------------------------------------
    def ueberschrift(self, ebene, attr, xs, ctx):
        klassen = attr[1]
        art = next((k for k in ('titel', 'abschnitt', 'aufgabe', 'fett') if k in klassen),
                   {1: 'titel', 2: 'abschnitt', 3: 'aufgabe'}.get(ebene, 'fett'))
        if self.offenes_bild:
            self.unter_bild()
        if art == 'fett':
            self.textabsatz(xs, ctx.mit(fett=True, hinweis=None))
            return
        props = LAUF[art]
        p = E('w:p', None, ppr(ABSATZ[art], props))
        self.anker_platzieren(p)
        kinder = []
        self.inlines(xs, props, ctx.mit(art=art), kinder)
        for k in kinder:
            p.append(k)
        self.anhaengen(p)

    # -- Listen -----------------------------------------------------------
    def aufzaehlung(self, eintraege, ctx):
        ebene = 0 if ctx.ebene is None else ctx.ebene + 1
        einzug = 624 + 300 * ebene        # Texteinzug der UPB-Aufzaehlung
        for eintrag in eintraege:
            c2 = ctx.mit(ebene=ebene, liste_erst=[True], einzug=einzug)
            for b in eintrag:
                if b['t'] == 'BulletList':
                    self.aufzaehlung(b['c'], ctx.mit(ebene=ebene))
                else:
                    self.block(b, c2)

    def nummerierung(self, attrs, eintraege, ctx):
        start, stil, trenner = attrs[0], attrs[1]['t'], attrs[2]['t']
        for i, eintrag in enumerate(eintraege):
            n = start + i
            if stil == 'LowerAlpha':
                z = chr(ord('a') + n - 1)
            elif stil == 'UpperAlpha':
                z = chr(ord('A') + n - 1)
            else:
                z = str(n)
            marke = {'OneParen': z + ')', 'TwoParens': '(' + z + ')'}.get(trenner, z + '.')
            erst = True
            for b in eintrag:
                if erst and b['t'] in ('Para', 'Plain'):
                    self.para([{'t': 'Str', 'c': marke}, {'t': 'Space'}] + b['c'], ctx)
                    erst = False
                else:
                    self.block(b, ctx)

    # -- Bereiche (fenced divs) ---------------------------------------------
    def div(self, attr, bloecke, ctx):
        klassen, kv = attr[1], dict(attr[2])
        if 'loesung' in klassen:
            if self.modus != 'loesung':
                return
            props = dict(LAUF['loesung'], u='single')
            titel = kv.get('titel', 'L\u00f6sung:')
            if titel:
                p = E('w:p', None, ppr(ABSATZ['links'], props, keepNext=True), lauf(titel, props))
                self.anker_platzieren(p)
                self.anhaengen(p)
            self.bloecke(bloecke, ctx.mit(art='loesung'))
        elif 'nur-aufgabe' in klassen:
            if self.modus == 'aufgabe':
                self.bloecke(bloecke, ctx)
        elif 'nur-loesung' in klassen:
            if self.modus == 'loesung':
                self.bloecke(bloecke, ctx)
        elif 'theorie' in klassen or 'grundlagen' in klassen:
            self.bloecke(bloecke, ctx.mit(art='theorie', satz=satz_aus(kv, ctx.satz)))
            self.anker_ohne_text()
            if self.offenes_bild:
                self.unter_bild()
        elif 'ergebnis' in klassen:
            self.bloecke(bloecke, ctx.mit(rot=True, jc=None if 'links' in klassen else 'center'))
        elif 'lit' in klassen:
            # Zweig B: Stelle aus den Buch-Dossiers; alle Absaetze des Bereichs schattieren
            start = len(self.ziel)
            self.bloecke(bloecke, ctx.mit(lit=True))
            for el in list(self.ziel)[start:]:
                absatz_schattieren(el, LIT_FARBE)
        elif 'teil' in klassen:
            # Abschnitt des Blatts: blaue Linie über die Textbreite, kleine Überschrift, kursive Einleitung
            titel = kv.get('titel', '')
            props = dict(LAUF['text'], b=True, bCs=True, farbe=BLAU, sz=24)
            spec = dict(ABSATZ['links'], abstand=(360, 40), keepNext=True, keepLines=True, rand_oben=True)
            if self.offenes_bild:
                self.unter_bild()
            p = E('w:p', None, ppr(spec, props), lauf(titel, props))
            self.anker_platzieren(p)
            self.anhaengen(p)
            self.bloecke(bloecke, ctx.mit(kursiv=True, zusammen=True,
                                          satz={'abstand': (40, 120)}))
        elif 'uebergang' in klassen:
            # Erzählsatz zwischen den Teilen: Wo stehen wir in der Geschichte? Bleibt beim folgenden Teil.
            self.bloecke(bloecke, ctx.mit(kursiv=True, zusammen=True,
                                          satz={'abstand': (240, 40)}))
        elif 'hinweis' in klassen:
            self.bloecke(bloecke, ctx.mit(hinweis=[True]))
        elif 'seitenumbruch' in klassen:
            self.seitenumbruch()
        elif 'unter-bild' in klassen:
            self.unter_bild()
        elif 'platz' in klassen:
            tw = int(laenge_emu(kv.get('hoehe', '3cm'), self.textbreite_emu) / EMU_JE_TWIP)
            self.anhaengen(E('w:p', None, ppr({'abstand': (0, 0), 'zeile': (tw, 'exact')},
                                              LAUF['text'])))
        elif 'tabelle' in klassen:
            for b in bloecke:
                if b['t'] == 'Table':
                    self.tabelle(b['c'], ctx, kv)
                else:
                    self.block(b, ctx)
        elif 'nebeneinander' in klassen:
            self.nebeneinander(bloecke, kv, ctx)
        elif 'kasten' in klassen:
            self.kasten(bloecke, kv, ctx)
        elif 'kompakt' in klassen:
            self.bloecke(bloecke, ctx.mit(kompakt=True))
        elif 'links' in klassen and 'ergebnis' not in klassen:
            self.bloecke(bloecke, ctx.mit(jc='left'))
        elif 'satz' in klassen:
            self.bloecke(bloecke, ctx.mit(satz=satz_aus(kv, ctx.satz)))
        elif 'zentriert' in klassen:
            self.bloecke(bloecke, ctx.mit(jc='center'))
        elif 'aufrecht' in klassen:
            self.bloecke(bloecke, ctx.mit(aufrecht=True))
        else:
            self.warn('Unbekannter Bereich %s: Inhalt normal gesetzt' % ' '.join(klassen))
            self.bloecke(bloecke, ctx)

    def seitenumbruch(self):
        if self.offenes_bild:
            self.unter_bild()
        letzt = self.letztes()
        br = E('w:r', None, E('w:br', {'w:type': 'page'}))
        if (letzt is not None and letzt.tag == qn('w:p')
                and letzt.find(qn('m:oMathPara')) is None
                and letzt.find('.//' + qn('w:drawing')) is None):
            marke = letzt.find(qn('w:pPr') + '/' + qn('w:rPr'))
            if marke is not None:
                br.insert(0, copy.deepcopy(marke))
            letzt.append(br)
        else:
            self.anhaengen(E('w:p', None, ppr(ABSATZ['links'], LAUF['text']), br))

    # -- Bilder -----------------------------------------------------------
    def bild_registrieren(self, url):
        pfad = url if os.path.isabs(url) else os.path.normpath(os.path.join(self.basis, url))
        if not os.path.isfile(pfad):
            raise SystemExit('Bild nicht gefunden: %s' % pfad)
        if pfad not in self.bilder:
            n = len(self.bilder) + 1
            endung = os.path.splitext(pfad)[1].lower().lstrip('.')
            if endung not in BILD_TYPEN:
                raise SystemExit('Bildformat nicht unterstuetzt: %s' % pfad)
            self.bilder[pfad] = ('rIdBild%d' % n, 'bild%d.%s' % (n, endung))
        return pfad, self.bilder[pfad][0]

    def bild_groesse(self, pfad, kv):
        wpx = hpx = None
        dpi = 96.0
        if PILImage is not None:
            with PILImage.open(pfad) as im:
                wpx, hpx = im.size
                d = im.info.get('dpi')
                if d and d[0]:
                    dpi = float(d[0])
        breite = laenge_emu(kv.get('width'), self.textbreite_emu)
        hoehe = laenge_emu(kv.get('height'), self.textbreite_emu)
        if wpx:
            if breite and not hoehe:
                hoehe = breite * hpx / wpx
            elif hoehe and not breite:
                breite = hoehe * wpx / hpx
            elif not breite and not hoehe:
                breite, hoehe = wpx / dpi * 914400, hpx / dpi * 914400
        if not breite or not hoehe:
            raise SystemExit('Bildgroesse fuer %s fehlt (width und height angeben)' % pfad)
        if breite > self.textbreite_emu:
            hoehe, breite = hoehe * self.textbreite_emu / breite, self.textbreite_emu
        return int(breite), int(hoehe)

    def bild_lauf(self, img, art, rahmen_linie=False):
        attr, alt, ziel = img['c']
        pfad, rid = self.bild_registrieren(ziel[0])
        cx, cy = self.bild_groesse(pfad, dict(attr[2]))
        self.docpr_id += 1
        did = self.docpr_id
        name = os.path.basename(pfad)
        sppr = E('pic:spPr', None,
                 E('a:xfrm', None, E('a:off', {'x': 0, 'y': 0}), E('a:ext', {'cx': cx, 'cy': cy})),
                 E('a:prstGeom', {'prst': 'rect'}, E('a:avLst')))
        if rahmen_linie:
            sppr.append(E('a:ln', None, E('a:solidFill', None,
                                          E('a:sysClr', {'val': 'windowText', 'lastClr': '000000'}))))
        grafik = E('a:graphic', None, E('a:graphicData',
                   {'uri': 'http://schemas.openxmlformats.org/drawingml/2006/picture'},
                   E('pic:pic', None,
                     E('pic:nvPicPr', None, E('pic:cNvPr', {'id': 0, 'name': name}),
                       E('pic:cNvPicPr')),
                     E('pic:blipFill', None, E('a:blip', {'r:embed': rid}),
                       E('a:stretch', None, E('a:fillRect'))),
                     sppr, nsmap={'pic': NS['pic']})), nsmap={'a': NS['a']})
        eff = 19050 if rahmen_linie else 0
        sperre = E('wp:cNvGraphicFramePr', None,
                   E('a:graphicFrameLocks', {'noChangeAspect': 1}, nsmap={'a': NS['a']}))
        if art == 'inline':
            huelle = E('wp:inline', {'distT': 0, 'distB': 0, 'distL': 0, 'distR': 0},
                      E('wp:extent', {'cx': cx, 'cy': cy}),
                      E('wp:effectExtent', {'l': eff, 't': eff, 'r': eff, 'b': eff}),
                      E('wp:docPr', {'id': did, 'name': 'Grafik %d' % did}),
                      sperre, grafik)
        else:  # freigestellt rechts, Text links daneben ("Quadrat")
            huelle = E('wp:anchor', {'distT': 0, 'distB': 0, 'distL': 114300, 'distR': 0,
                                    'simplePos': 0, 'relativeHeight': 251659264 + did,
                                    'behindDoc': 0, 'locked': 0, 'layoutInCell': 1,
                                    'allowOverlap': 0},
                      E('wp:simplePos', {'x': 0, 'y': 0}),
                      E('wp:positionH', {'relativeFrom': 'margin'}, E('wp:align', text='right')),
                      E('wp:positionV', {'relativeFrom': 'paragraph'},
                        E('wp:posOffset', text='0')),
                      E('wp:extent', {'cx': cx, 'cy': cy}),
                      E('wp:effectExtent', {'l': eff, 't': eff, 'r': eff, 'b': eff}),
                      E('wp:wrapSquare', {'wrapText': 'left'}),
                      E('wp:docPr', {'id': did, 'name': 'Grafik %d' % did}),
                      sperre, grafik)
        return E('w:r', None, rpr({'schrift': 'major_cal', 'noProof': True}),
                 E('w:drawing', None, huelle))

    def bild_rechts(self, img, ctx):
        if self.anker is not None:
            self.anker_ohne_text()
        self.anker = self.bild_lauf(img, 'anker', 'rahmen' in img['c'][0][1])
        self.offenes_bild = True

    def abbildung(self, img, beschr, ident, ctx, klassen):
        props = self.lauf_props(ctx)
        spec = dict(ABSATZ['bild'])
        if not beschr:
            spec['keepNext'] = False
            spec['abstand'] = (120, 120)
        p = E('w:p', None, ppr(spec, props))
        self.anker_platzieren(p)
        p.append(self.bild_lauf(img, 'inline', 'rahmen' in klassen))
        self.anhaengen(p)
        if beschr:
            self.beschriftung('Abbildung', beschr, ident, ctx)

    def beschriftung(self, art, xs, ident, ctx):
        self.zaehler[art] += 1
        n = self.zaehler[art]
        props = dict(LAUF['beschriftung'])
        p = E('w:p', None, ppr(ABSATZ['beschriftung'], props))
        kinder = []
        if ident:
            bm, bid = self.neue_bm(ident)
            kinder.append(E('w:bookmarkStart', {'w:id': bid, 'w:name': bm}))
        kinder.append(lauf(art + ' ', props))
        laeufe, _ = feld(' SEQ %s \\* ARABIC ' % art, str(n), props)
        kinder.extend(laeufe)
        if ident:
            kinder.append(E('w:bookmarkEnd', {'w:id': bid}))
            self.labels[ident] = (bm, '%s %d' % (art, n))
        self.inlines([{'t': 'Str', 'c': ':'}, {'t': 'Space'}] + list(xs), props,
                     ctx.mit(art='beschriftung', rot=False), kinder)
        for k in kinder:
            p.append(k)
        self.anhaengen(p)

    def figur(self, c, ctx):
        attr, caption, inhalt = c
        beschr = []
        for b in caption[1]:
            if b['t'] in ('Plain', 'Para'):
                if beschr:
                    beschr.append({'t': 'Space'})
                beschr.extend(b['c'])
        bilder = []
        for b in inhalt:
            if b['t'] in ('Plain', 'Para'):
                bilder.extend(x for x in b['c'] if x['t'] == 'Image')
        for img in bilder:
            iattr = img['c'][0]
            klassen = list(iattr[1]) + list(attr[1])
            ident = attr[0] or iattr[0]
            if 'rechts' in klassen:
                if beschr:
                    self.warn('Beschriftung bei .rechts nicht moeglich; fuer Bild mit '
                              'Beschriftung rechts: ::: nebeneinander')
                self.bild_rechts(img, ctx)
            else:
                self.abbildung(img, beschr, ident, ctx, klassen)

    # -- Tabellen ---------------------------------------------------------
    def tabelle(self, c, ctx, opts):
        attr, caption, colspecs, kopf, koerper, fuss = c
        art = opts.get('art', 'werte')
        n = len(colspecs)
        if opts.get('breiten'):
            cm = [float(x.replace(',', '.')) for x in re.split(r'[;\s]+', opts['breiten'].strip()) if x]
            if len(cm) != n:
                raise SystemExit('breiten: %d Werte fuer %d Spalten' % (len(cm), n))
            breiten = [int(x * EMU_JE_CM / EMU_JE_TWIP) for x in cm]
        elif all(cs[1]['t'] == 'ColWidth' for cs in colspecs):
            rel = [cs[1]['c'] for cs in colspecs]
            s = sum(rel)
            breiten = [int(TABELLE_BREITE * r / s) for r in rel]
        else:
            breiten = [TABELLE_BREITE // n] * n
        verfuegbar = TABELLE_BREITE - (self.textbreite - self.breite)
        if sum(breiten) > verfuegbar and not opts.get('breiten'):
            breiten = [int(b * verfuegbar / sum(breiten)) for b in breiten]
        ausr = [AUSRICHTUNG.get(cs[0]['t'], 'both') for cs in colspecs]
        # Beschriftung (oberhalb, wie in Word ueblich)
        beschr = []
        for b in caption[1]:
            if b['t'] in ('Plain', 'Para'):
                beschr.extend(b['c'])
        marke = attr[0] or opts.get('id', '')
        if beschr and beschr[-1]['t'] == 'Str' and re.fullmatch(r'\{#[^}\s]+\}', beschr[-1]['c']):
            marke = marke or beschr[-1]['c'][2:-1]       # ": Text {#tab:x}"
            beschr = beschr[:-1]
            while beschr and self._leer(beschr[-1]):
                beschr.pop()
        if beschr:
            self.beschriftung('Tabelle', beschr, marke, ctx)
        if self.anker is not None:
            self.anker_ohne_text()
        tblpr = E('w:tblPr', None, E('w:tblStyle', {'w:val': 'Tabellenraster2'}),
                  E('w:tblW', {'w:w': 0, 'w:type': 'auto'}), E('w:jc', {'w:val': 'center'}))
        if art == 'werte':
            tblpr.append(rahmen(('left', 'right', 'insideH', 'insideV')))
        elif art == 'ohne':
            tblpr.append(rahmen(('top', 'left', 'bottom', 'right', 'insideH', 'insideV')))
        if art == 'gitter':
            tblpr.append(E('w:tblLayout', {'w:type': 'fixed'}))
        tblpr.append(tbl_look())
        tab = E('w:tbl', None, tblpr,
                E('w:tblGrid', None, *[E('w:gridCol', {'w:w': b}) for b in breiten]))
        zeilen = []
        kopfzeilen = kopf[1]
        if any(zelle[4] for zeile in kopfzeilen for zelle in zeile[1]):
            zeilen += [(z, True) for z in kopfzeilen]
        for k in koerper:
            zeilen += [(z, False) for z in k[2]] + [(z, False) for z in k[3]]
        zeilen += [(z, False) for z in fuss[1]]
        hoehe = opts.get('zeilenhoehe')
        hoehe_tw = int(laenge_emu(hoehe, self.textbreite_emu) / EMU_JE_TWIP) if hoehe else None
        offen_vmerge = {}
        teilbar = str(opts.get('teilbar', '')).lower() in ('ja', 'true', '1')
        trenn_spalte = int(opts['linie_nach_spalte']) if opts.get('linie_nach_spalte') else None
        zell_satz = satz_aus(opts) if (opts.get('zeile') or opts.get('abstand')) else ctx.satz
        gruppen = str(opts.get('gruppen', '')).lower() in ('ja', 'true', '1')
        trenn = {'w:val': 'single', 'w:sz': 4, 'w:space': 0, 'w:color': TRENN_FARBE}

        def gruppenkopf(zeile):
            erste = zeile[1][0][4] if zeile[1] else []
            inl = erste[0]['c'] if erste and erste[0]['t'] in ('Plain', 'Para') else []
            echt = [x for x in inl if not self._leer(x)]
            return bool(echt) and all(x['t'] == 'Strong' for x in echt)
        for zi, (zeile, istkopf) in enumerate(zeilen):
            # Standard: Tabelle nicht teilen. teilbar=ja: nur Kopf und erste Zeile zusammenhalten
            zusammen = (zi < 1) if teilbar else (zi < len(zeilen) - 1)
            trpr = E('w:trPr', None, E('w:cantSplit'))
            if hoehe_tw:
                trpr.append(E('w:trHeight', {'w:val': hoehe_tw, 'w:hRule': 'atLeast'}))
            if istkopf and art == 'gitter':
                trpr.append(E('w:tblHeader'))
            trpr.append(E('w:jc', {'w:val': 'center'}))
            tr = E('w:tr', None, trpr)
            spalte = 0
            for zelle in zeile[1]:
                while offen_vmerge.get(spalte, 0) > 0:   # verbundene Zelle von oben
                    rest, span = offen_vmerge[spalte]
                    tc = E('w:tc', None, E('w:tcPr', None,
                                           E('w:tcW', {'w:w': sum(breiten[spalte:spalte + span]), 'w:type': 'dxa'}),
                                           E('w:gridSpan', {'w:val': span}) if span > 1 else None,
                                           E('w:vMerge')),
                           E('w:p', None, ppr(ABSATZ['text'], LAUF['text'])))
                    tr.append(tc)
                    offen_vmerge[spalte] = (rest - 1, span) if rest > 1 else 0
                    spalte += span
                zattr, zausr, rowspan, colspan, inhalt = zelle
                b = sum(breiten[spalte:spalte + colspan])
                tcpr = E('w:tcPr', None, E('w:tcW', {'w:w': b, 'w:type': 'dxa'}))
                if colspan > 1:
                    tcpr.append(E('w:gridSpan', {'w:val': colspan}))
                if rowspan > 1:
                    tcpr.append(E('w:vMerge', {'w:val': 'restart'}))
                    offen_vmerge[spalte] = (rowspan - 1, colspan)
                linien = []
                if gruppen and zi > 0 and gruppenkopf(zeile):
                    linien.append(E('w:top', trenn))
                if trenn_spalte and spalte + colspan == trenn_spalte:
                    linien.append(E('w:right', trenn))
                if linien:
                    tcpr.append(E('w:tcBorders', None, *linien))
                tcpr.append(E('w:vAlign', {'w:val': 'center'}))
                tc = E('w:tc', None, tcpr)
                jc = AUSRICHTUNG.get(zausr['t']) if zausr['t'] != 'AlignDefault' else ausr[spalte]
                if art == 'gitter' and jc == 'both':
                    jc = 'left'          # Textzellen im Gitter linksbuendig statt Blocksatz
                alt, alt_b = self.ziel, self.breite
                self.ziel, self.breite = tc, b - 216
                self.bloecke(inhalt, ctx.mit(zelle=True, tabelle=True, jc=jc, ebene=None,
                                             hinweis=None, satz=zell_satz,
                                             kompakt=(art == 'gitter' or str(opts.get('kompakt', '')).lower() in ('ja', 'true', '1')),
                                             zusammen=zusammen))
                self.ziel, self.breite = alt, alt_b
                if len(tc) == 1 or tc[-1].tag != qn('w:p'):
                    leer_spec = (dict(ABSATZ['text'], abstand=(40, 40), zeile=(240, 'auto'))
                                 if art == 'gitter' else ABSATZ['text'])
                    tc.append(E('w:p', None, ppr(leer_spec,
                                                 self.lauf_props(ctx.mit(tabelle=True)), jc=jc,
                                                 **({'keepNext': True} if zusammen else {}))))
                tr.append(tc)
                spalte += colspan
            tab.append(tr)
        self.anhaengen(tab)

    def kasten(self, bloecke, kv, ctx):
        """Einzellige Tabelle mit blauer Linie und hellblauer Fuellung (Lernziele)."""
        if self.anker is not None:
            self.anker_ohne_text()
        linie = {'w:val': 'single', 'w:sz': 8, 'w:space': 0, 'w:color': KASTEN_LINIE}
        rand = E('w:tblBorders', None, *[E('w:' + s_, linie) for s_ in ('top', 'left', 'bottom', 'right')])
        innen = 170                                    # 0,3 cm Innenabstand
        tab = E('w:tbl', None,
                E('w:tblPr', None, E('w:tblStyle', {'w:val': 'Tabellenraster2'}),
                  E('w:tblW', {'w:w': self.textbreite, 'w:type': 'dxa'}), E('w:jc', {'w:val': 'center'}),
                  rand, E('w:tblLayout', {'w:type': 'fixed'}),
                  E('w:tblCellMar', None, E('w:top', {'w:w': 60, 'w:type': 'dxa'}),
                    E('w:left', {'w:w': innen, 'w:type': 'dxa'}),
                    E('w:bottom', {'w:w': 60, 'w:type': 'dxa'}),
                    E('w:right', {'w:w': innen, 'w:type': 'dxa'})),
                  tbl_look()),
                E('w:tblGrid', None, E('w:gridCol', {'w:w': self.textbreite})))
        tc = E('w:tc', None, E('w:tcPr', None, E('w:tcW', {'w:w': self.textbreite, 'w:type': 'dxa'}),
                                E('w:shd', {'w:val': 'clear', 'w:color': 'auto', 'w:fill': KASTEN_FUELLUNG})))
        alt, alt_b = self.ziel, self.breite
        self.ziel, self.breite = tc, self.textbreite - 2 * innen
        titel = kv.get('titel')
        if titel:
            props = dict(LAUF['text'], b=True, bCs=True, farbe=BLAU, sz=24)
            tc.append(E('w:p', None, ppr(dict(ABSATZ['links'], abstand=(60, 60)), props, keepNext=True),
                        lauf(titel, props)))
        self.bloecke(bloecke, ctx.mit(kompakt=True))
        self.ziel, self.breite = alt, alt_b
        if len(tc) == 1 or tc[-1].tag != qn('w:p'):
            tc.append(E('w:p', None, ppr(ABSATZ['text'], LAUF['text'])))
        tab.append(E('w:tr', None, E('w:trPr', None, E('w:cantSplit')), tc))
        self.anhaengen(tab)

    def nebeneinander(self, bloecke, kv, ctx):
        """Zweispaltige Tabelle ohne Rahmen: Inhalt links, Bild (mit Beschriftung) rechts."""
        if not kv.get('bild'):
            raise SystemExit('::: nebeneinander braucht bild="pfad"')
        breite_emu = laenge_emu(kv.get('breite', '6cm'), self.textbreite_emu)
        abstand = 284                                  # 0,5 cm Luft zwischen den Spalten
        rechts = int(breite_emu / EMU_JE_TWIP)
        links = self.textbreite - rechts
        tab = E('w:tbl', None,
                E('w:tblPr', None, E('w:tblStyle', {'w:val': 'Tabellenraster2'}),
                  E('w:tblW', {'w:w': self.textbreite, 'w:type': 'dxa'}),
                  rahmen(('top', 'left', 'bottom', 'right', 'insideH', 'insideV')),
                  E('w:tblLayout', {'w:type': 'fixed'}),
                  E('w:tblCellMar', None, E('w:left', {'w:w': 0, 'w:type': 'dxa'}),
                    E('w:right', {'w:w': 0, 'w:type': 'dxa'})),
                  tbl_look()),
                E('w:tblGrid', None, E('w:gridCol', {'w:w': links}), E('w:gridCol', {'w:w': rechts})))
        tc1 = E('w:tc', None, E('w:tcPr', None, E('w:tcW', {'w:w': links, 'w:type': 'dxa'}),
                                E('w:tcMar', None, E('w:right', {'w:w': abstand, 'w:type': 'dxa'}))))
        alt, alt_b = self.ziel, self.breite
        self.ziel, self.breite = tc1, links - abstand
        self.bloecke(bloecke, ctx.mit(tabelle=True))
        self.ziel, self.breite = alt, alt_b
        if len(tc1) == 1 or tc1[-1].tag != qn('w:p'):
            tc1.append(E('w:p', None, ppr(ABSATZ['text'], self.lauf_props(ctx.mit(tabelle=True)))))
        tc2 = E('w:tc', None, E('w:tcPr', None, E('w:tcW', {'w:w': rechts, 'w:type': 'dxa'})))
        img = {'t': 'Image', 'c': [['', [], [['width', '%.4fcm' % (breite_emu / EMU_JE_CM)]]],
                                   [], [kv['bild'], '']]}
        alt = self.ziel
        self.ziel = tc2
        beschr = kv.get('beschriftung')
        self.abbildung(img, [{'t': 'Str', 'c': beschr}] if beschr else [], kv.get('id', ''),
                       ctx.mit(tabelle=True), ['rahmen'] if kv.get('rahmen') == 'ja' else [])
        self.ziel = alt
        if kv.get('bildseite') == 'links':
            # Spalten tauschen: Bild links, Text rechts mit Abstand nach links
            tab.find(qn('w:tblGrid'))[0].set(qn('w:w'), str(rechts))
            tab.find(qn('w:tblGrid'))[1].set(qn('w:w'), str(links))
            mar = tc1.find(qn('w:tcPr')).find(qn('w:tcMar'))
            mar[0].tag = qn('w:left')
            tc2.find(qn('w:tcPr')).append(E('w:vAlign', {'w:val': 'center'}))
            tc1.find(qn('w:tcPr')).append(E('w:vAlign', {'w:val': 'center'}))
            tab.append(E('w:tr', None, E('w:trPr', None, E('w:cantSplit')), tc2, tc1))
        else:
            tab.append(E('w:tr', None, tc1, tc2))
        self.anhaengen(tab)

    # -- Abschluss --------------------------------------------------------
    def fertig(self):
        self.anker_ohne_text()
        if self.offenes_bild:
            self.unter_bild()
        if self.letztes() is not None and self.letztes().tag == qn('w:tbl'):
            self.anhaengen(E('w:p', None, ppr(ABSATZ['text'], LAUF['text'])))
        for marke, instr, t, laeufe in self.refs:
            if marke in self.labels:
                bm, text = self.labels[marke]
                instr.text = ' REF %s \\h ' % bm
                t.text = text
            else:
                self.warn('Querverweis auf unbekannte Marke @%s' % marke)
                # Feld durch sichtbaren Platzhalter ersetzen
                eltern = laeufe[0].getparent()
                pos = eltern.index(laeufe[0])
                for l in laeufe:
                    eltern.remove(l)
                eltern.insert(pos, lauf('[@%s ?]' % marke, {'schrift': 'major', 'farbe': ROT}))
        return list(self.wurzel)


# ---------------------------------------------------------------------------
# Paket schreiben (Vorlage kopieren, nur den Inhalt ersetzen)
# ---------------------------------------------------------------------------
def vorlage_lesen(vorlage):
    with zipfile.ZipFile(vorlage) as z:
        doc = etree.fromstring(z.read('word/document.xml'))
        styles = etree.fromstring(z.read('word/styles.xml'))
        numbering = etree.fromstring(z.read('word/numbering.xml'))
    sect = doc.find(qn('w:body')).find(qn('w:sectPr'))
    pgsz, pgmar = sect.find(qn('w:pgSz')), sect.find(qn('w:pgMar'))
    textbreite = (int(pgsz.get(qn('w:w'))) - int(pgmar.get(qn('w:left')))
                  - int(pgmar.get(qn('w:right'))))
    # Aufzaehlung der UPB-Vorlage: Formatvorlage "Aufzaehlung 1" -> numId
    numid = None
    for s in styles.findall(qn('w:style')):
        if s.get(qn('w:styleId')) == 'Aufzhlung1':
            n = s.find('.//' + qn('w:numId'))
            if n is not None:
                numid = n.get(qn('w:val'))
    if numid is None:
        abstr = {a.get(qn('w:abstractNumId')) for a in numbering.findall(qn('w:abstractNum'))
                 if a.find(qn('w:styleLink')) is not None
                 and a.find(qn('w:styleLink')).get(qn('w:val')) == 'zzzListeAufzhlung'}
        for n in numbering.findall(qn('w:num')):
            if n.find(qn('w:abstractNumId')).get(qn('w:val')) in abstr:
                numid = n.get(qn('w:numId'))
                break
    return textbreite, numid or '2'


def rels_ziel(quelle, ziel):
    """Ziel einer Beziehung relativ zum Teil 'quelle' als Paketpfad."""
    if ziel.startswith('/'):
        return ziel.lstrip('/')
    basis = os.path.dirname(os.path.dirname(quelle))     # ".../_rels/x.rels" -> "..."
    return os.path.normpath(os.path.join(basis, ziel)).replace('\\', '/')


def paket_schreiben(vorlage, ausgabe, kinder, bilder):
    zin = zipfile.ZipFile(vorlage)
    namen = zin.namelist()
    doc = etree.fromstring(zin.read('word/document.xml'))
    body = doc.find(qn('w:body'))
    sect = body.find(qn('w:sectPr'))
    for k in list(body):
        if k is not sect:
            body.remove(k)
    for k in kinder:
        sect.addprevious(k)
    # Beziehungen: verwaiste Bildbeziehungen der Vorlage entfernen, neue anfuegen
    rels = etree.fromstring(zin.read('word/_rels/document.xml.rels'))
    benutzt = set(doc.xpath('//@r:embed | //@r:id | //@r:link', namespaces={'r': NS['r']}))
    for rel in list(rels):
        if rel.get('Type') == RT_BILD and rel.get('Id') not in benutzt:
            rels.remove(rel)
    for pfad, (rid, datei) in bilder.items():
        rels.append(etree.Element('{%s}Relationship' % NS['pr'],
                                  Id=rid, Type=RT_BILD, Target='media/' + datei))
    neue_teile = {
        'word/document.xml': etree.tostring(doc, xml_declaration=True, encoding='UTF-8',
                                            standalone=True),
        'word/_rels/document.xml.rels': etree.tostring(rels, xml_declaration=True,
                                                       encoding='UTF-8', standalone=True),
    }
    for pfad, (rid, datei) in bilder.items():
        with open(pfad, 'rb') as f:
            neue_teile['word/media/' + datei] = f.read()
    # noch referenzierte Medien bestimmen (alle .rels nach der Aenderung)
    referenziert = set()
    for n in namen + list(neue_teile):
        if not n.endswith('.rels'):
            continue
        daten = neue_teile.get(n) or zin.read(n)
        for rel in etree.fromstring(daten):
            if rel.get('TargetMode') == 'External':
                continue
            referenziert.add(rels_ziel(n, rel.get('Target')))
    weg = {n for n in namen if n.startswith('word/media/') and n not in referenziert}
    # Inhaltstypen fuer neue Bildendungen
    ct = etree.fromstring(zin.read('[Content_Types].xml'))
    vorhanden = {d.get('Extension').lower() for d in ct.findall('{%s}Default' % NS['ct'])}
    ct_neu = False
    for pfad, (rid, datei) in bilder.items():
        endung = datei.rsplit('.', 1)[1]
        if endung not in vorhanden:
            d = etree.SubElement(ct, '{%s}Default' % NS['ct'], Extension=endung,
                                 ContentType=BILD_TYPEN[endung])
            ct.insert(0, d)
            vorhanden.add(endung)
            ct_neu = True
    if ct_neu:
        neue_teile['[Content_Types].xml'] = etree.tostring(ct, xml_declaration=True,
                                                           encoding='UTF-8', standalone=True)
    tmp = ausgabe + '.tmp'
    with zipfile.ZipFile(tmp, 'w', zipfile.ZIP_DEFLATED) as zout:
        reihenfolge = ['[Content_Types].xml'] + [n for n in namen if n != '[Content_Types].xml']
        for n in reihenfolge:
            if n in weg or n.endswith('/'):
                continue
            info = zin.getinfo(n)
            daten = neue_teile.pop(n) if n in neue_teile else zin.read(n)
            zi = zipfile.ZipInfo(n, date_time=info.date_time)
            zi.compress_type = zipfile.ZIP_DEFLATED
            zout.writestr(zi, daten)
        for n, daten in neue_teile.items():
            zi = zipfile.ZipInfo(n, date_time=(1980, 1, 1, 0, 0, 0))
            zi.compress_type = zipfile.ZIP_DEFLATED
            zout.writestr(zi, daten)
    zin.close()
    os.replace(tmp, ausgabe)
    return sorted(weg)


# ---------------------------------------------------------------------------
# Pruefungen
# ---------------------------------------------------------------------------
def pruefen(ausgabe, vorlage):
    """Liefert (Befunde, Kennzahlen). Leere Befundliste = bestanden."""
    befunde, kz = [], {}
    with zipfile.ZipFile(ausgabe) as z:
        if z.testzip() is not None:
            befunde.append('ZIP beschaedigt')
        namen = z.namelist()
        if namen[0] != '[Content_Types].xml':
            befunde.append('[Content_Types].xml ist nicht der erste Eintrag')
        if any(n.endswith('/') for n in namen):
            befunde.append('Ordnereintraege im ZIP')
        teile = {n: z.read(n) for n in namen}
    with zipfile.ZipFile(vorlage) as z:
        vteile = {n: z.read(n) for n in z.namelist()}
    for n, d in teile.items():
        if n.endswith('.xml') or n.endswith('.rels'):
            try:
                etree.fromstring(d)
            except etree.XMLSyntaxError as e:
                befunde.append('XML nicht wohlgeformt: %s (%s)' % (n, e))
    # unveraenderte Teile
    erlaubt = {'word/document.xml', 'word/_rels/document.xml.rels', '[Content_Types].xml'}
    gleich, anders = 0, []
    for n, d in vteile.items():
        if n in teile and n not in erlaubt:
            if teile[n] == d:
                gleich += 1
            else:
                anders.append(n)
    if anders:
        befunde.append('Teile der Vorlage veraendert: %s' % ', '.join(anders))
    kz['unveraenderte Teile'] = gleich
    kz['entfernte Medien der Vorlage'] = len([n for n in vteile if n not in teile])
    doc = etree.fromstring(teile['word/document.xml'])
    body = doc.find(qn('w:body'))
    # Lesezeichen, Felder, Bild-IDs, Beziehungen
    starts = [b.get(qn('w:id')) for b in doc.iter(qn('w:bookmarkStart'))]
    ends = [b.get(qn('w:id')) for b in doc.iter(qn('w:bookmarkEnd'))]
    if len(starts) != len(set(starts)) or sorted(starts) != sorted(ends):
        befunde.append('Lesezeichen nicht paarig oder doppelt')
    for p in doc.iter(qn('w:p')):
        stapel = []
        for fc in p.iter(qn('w:fldChar')):
            typ = fc.get(qn('w:fldCharType'))
            if typ == 'begin':
                stapel.append('b')
            elif typ == 'separate':
                if not stapel or stapel[-1] != 'b':
                    befunde.append('Feld: separate ohne begin')
                else:
                    stapel[-1] = 's'
            elif typ == 'end':
                if not stapel:
                    befunde.append('Feld: end ohne begin')
                else:
                    stapel.pop()
        if stapel:
            befunde.append('Feld nicht geschlossen')
    ids = [d.get('id') for d in doc.iter(qn('wp:docPr'))]
    for n, d in teile.items():
        if re.match(r'word/(header|footer)\d*\.xml$', n):
            ids += [x.get('id') for x in etree.fromstring(d).iter(qn('wp:docPr'))]
    if len(ids) != len(set(ids)):
        befunde.append('doppelte Bild-IDs (wp:docPr)')
    rels = etree.fromstring(teile['word/_rels/document.xml.rels'])
    rids = {r.get('Id'): r.get('Target') for r in rels}
    for e in doc.xpath('//@r:embed | //@r:id', namespaces={'r': NS['r']}):
        if e not in rids:
            befunde.append('Beziehung fehlt: %s' % e)
    for rid, ziel in rids.items():
        if ziel.startswith('media/') and 'word/' + ziel not in teile:
            befunde.append('Bilddatei fehlt: %s' % ziel)
    # Reihenfolge in m:r und Zellen
    for r in doc.iter(qn('m:r')):
        rang = [{qn('m:rPr'): 0, qn('w:rPr'): 1}.get(k.tag, 2) for k in r]
        if rang != sorted(rang):
            befunde.append('m:r: Reihenfolge m:rPr, w:rPr, m:t verletzt')
            break
    for tc in doc.iter(qn('w:tc')):
        if not len(tc) or tc[-1].tag != qn('w:p'):
            befunde.append('Tabellenzelle endet nicht mit Absatz')
            break
    kz['Absaetze'] = len(body.findall('.//' + qn('w:p')))
    kz['Tabellen'] = len(body.findall('.//' + qn('w:tbl')))
    kz['Formeln im Text'] = len([o for o in body.iter(qn('m:oMath'))
                                if o.getparent().tag != qn('m:oMathPara')])
    kz['abgesetzte Formeln'] = len(list(body.iter(qn('m:oMathPara'))))
    kz['Bilder'] = len(list(body.iter(qn('w:drawing'))))
    kz['Felder'] = len([f for f in body.iter(qn('w:fldChar'))
                        if f.get(qn('w:fldCharType')) == 'begin'])
    # Oeffnen und Speichern mit python-docx
    try:
        import docx  # python-docx
        d = docx.Document(ausgabe)
        _ = [p.text for p in d.paragraphs]
        with tempfile.TemporaryDirectory() as td:
            ziel = os.path.join(td, 'neu.docx')
            d.save(ziel)
            docx.Document(ziel)
        kz['python-docx'] = 'oeffnen und speichern ohne Fehler'
    except ImportError:
        kz['python-docx'] = 'nicht installiert'
    except Exception as e:  # noqa: BLE001
        befunde.append('python-docx: %s' % e)
    return befunde, kz


def pdf_und_seiten(docx_pfad, ordner, dpi=80):
    """DOCX -> PDF (LibreOffice, eigenes Profil) -> PNG je Seite."""
    os.makedirs(ordner, exist_ok=True)
    umg = dict(os.environ)
    if os.path.isfile(SCHRIFTEN_KONF):
        umg['FONTCONFIG_FILE'] = SCHRIFTEN_KONF
    profil = tempfile.mkdtemp(prefix='lo_profil_')
    try:
        res = subprocess.run(['soffice', '-env:UserInstallation=file://' + profil, '--headless',
                              '--norestore', '--convert-to', 'pdf', '--outdir', ordner, docx_pfad],
                             capture_output=True, text=True, env=umg, timeout=300)
    finally:
        shutil.rmtree(profil, ignore_errors=True)
    name = os.path.splitext(os.path.basename(docx_pfad))[0]
    pdf = os.path.join(ordner, name + '.pdf')
    if not os.path.isfile(pdf):
        raise SystemExit('LibreOffice hat kein PDF erzeugt:\n' + res.stdout + res.stderr)
    for alt in os.listdir(ordner):
        if re.fullmatch(re.escape(name) + r'-\d+\.png', alt):
            os.remove(os.path.join(ordner, alt))
    subprocess.run(['pdftoppm', '-r', str(dpi), '-png', pdf, os.path.join(ordner, name)],
                   check=True)
    seiten = len([x for x in os.listdir(ordner) if re.fullmatch(re.escape(name) + r'-\d+\.png', x)])
    return pdf, seiten


# ---------------------------------------------------------------------------
def baue(eingabe, modus, ausgabe, vorlage, ast=None):
    ast = ast if ast is not None else pandoc_ast(eingabe)
    ast = copy.deepcopy(ast)
    finfo = formeln_sammeln(ast)
    omml = formeln_umwandeln(finfo, ast['pandoc-api-version'])
    textbreite, numid = vorlage_lesen(vorlage)
    bau = Bau(modus, os.path.dirname(os.path.abspath(eingabe)), omml, finfo, numid, textbreite)
    bau.bloecke(ast['blocks'], Ctx())
    kinder = bau.fertig()
    weg = paket_schreiben(vorlage, ausgabe, kinder, bau.bilder)
    return bau, weg


def main(argv=None):
    ap = argparse.ArgumentParser(description='Markdown mit LaTeX-Formeln -> Word im Format '
                                             'der Vorlage Tutorium 5 (FVT, UPB).')
    ap.add_argument('eingabe', help='Markdown-Datei')
    ap.add_argument('--modus', choices=['aufgabe', 'loesung', 'beide'], default='beide')
    ap.add_argument('-o', '--ausgabe', help='Ausgabedatei (bei --modus beide: Namensanfang)')
    ap.add_argument('--vorlage-aufgabe', default=STANDARD_VORLAGE['aufgabe'])
    ap.add_argument('--vorlage-loesung', default=STANDARD_VORLAGE['loesung'])
    ap.add_argument('--pruefen', action='store_true', help='Ergebnis pruefen (Struktur, '
                    'unveraenderte Vorlagenteile, python-docx)')
    ap.add_argument('--pdf', metavar='ORDNER', help='zusaetzlich PDF und Seitenbilder '
                    '(LibreOffice) in ORDNER ablegen')
    a = ap.parse_args(argv)

    modi = ['aufgabe', 'loesung'] if a.modus == 'beide' else [a.modus]
    stamm = os.path.splitext(a.eingabe)[0]
    stamm = re.sub(r'_eingabe$', '', stamm)
    ast = pandoc_ast(a.eingabe)
    fehler = False
    for modus in modi:
        if a.ausgabe and a.modus != 'beide':
            ziel = a.ausgabe
        else:
            ziel = '%s_%s.docx' % (re.sub(r'\.docx$', '', a.ausgabe) if a.ausgabe else stamm, modus)
        vorlage = a.vorlage_aufgabe if modus == 'aufgabe' else a.vorlage_loesung
        bau, weg = baue(a.eingabe, modus, ziel, vorlage, ast)
        print('%s: %s geschrieben (Vorlage %s)' % (modus, ziel, os.path.basename(vorlage)))
        for wn in bau.warnungen:
            print('  Hinweis: ' + wn)
        if a.pruefen:
            befunde, kz = pruefen(ziel, vorlage)
            for k, v in kz.items():
                print('  %s: %s' % (k, v))
            if befunde:
                fehler = True
                for b in befunde:
                    print('  FEHLER: ' + b)
            else:
                print('  Pruefung bestanden')
        if a.pdf:
            pdf, n = pdf_und_seiten(ziel, a.pdf)
            print('  PDF: %s (%d Seiten, Seitenbilder daneben)' % (pdf, n))
    return 1 if fehler else 0


if __name__ == '__main__':
    sys.exit(main())
