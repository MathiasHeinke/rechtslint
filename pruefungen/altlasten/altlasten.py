"""A01 bis A04: Altlasten im geltenden Bundesrecht.

A01 abgelaufene Fristen und erledigte Übergangsvorschriften (Norm und Gesetz getrennt)
A02 alte Währung (Regelbetrag gegen historischen Bezug)
A03 alte Behörden und Staaten (übergeleitet gegen ungeklärt)
A04 alte Rechtschreibung (nur Zählung je Gesetz)

Ausgaben: ../../befunde/A0x.jsonl, zaehlung/A0x.tsv
Aufruf: python3 pruefungen/altlasten/altlasten.py
"""
import collections
import os
import re

from quelle import BEFUNDE, HIER, STICHTAG, gesetze, beleg, ausschnitt, schreibe_jsonl

MON = {'januar': 1, 'februar': 2, 'märz': 3, 'april': 4, 'mai': 5, 'juni': 6, 'juli': 7, 'august': 8,
       'september': 9, 'oktober': 10, 'november': 11, 'dezember': 12}
STJ = int(STICHTAG[:4])

# ---------------------------------------------------------------- A01
DATUM = re.compile(r'\b(\d{1,2})\.\s*(' + '|'.join(MON) + r')\s+(\d{4})\b|\b(\d{1,2})\.(\d{1,2})\.(\d{4})\b', re.I)
JAHR = re.compile(r'\b(?:Haushaltsjahr(?:e|es)?|Kalenderjahr(?:e|es)?|Wirtschaftsjahr(?:e|es)?|Beitragsjahr(?:e|es)?|'
                  r'für das Jahr|in den Jahren|für die Jahre|bis zum Jahr|bis einschließlich des Jahres)\s+(\d{4})(?:\s*(?:bis|und)\s*(\d{4}))?\b')
FRIST_VOR = re.compile(r'(?:bis zum|bis spätestens(?: zum)?|spätestens (?:am|bis zum|zum)|bis einschließlich|mit Ablauf des|'
                       r'bis Ende|bis zu(?:m)? Ablauf des|längstens bis zum|bis|endet am|ablaufend am|innerhalb[^.]{0,40}bis zum)\s*$', re.I)
STICH_VOR = re.compile(r'(?:ab dem Jahr|beginnend mit dem Jahr|vor dem|nach dem|ab dem|seit dem|seit|ab|nach|vor|in der am|in der bis zum|in der vom|in der vor dem|'
                       r'in der bis|mit Wirkung vom|mit Wirkung zum|über den|am|zum|vom|Stichtag)\s*$', re.I)
FASSUNG_NACH = re.compile(r'\s*(?:\([^)]*\)\s*)?(?:geltenden?|gültigen?|maßgebenden?|anzuwendenden?)\b')
ALTFALL_NACH = re.compile(r'\s*(?:\S+\s+){0,3}?(?:begonnen|gestellt|eingeleitet|erteilt|abgeschlossen|getroffen|entstanden|beantragt|eingelegt|erhoben|anhängig)', re.I)
ZITATDATUM = re.compile(r'(?:Gesetz(?:es)?|Verordnung|Bekanntmachung|Fassung|Vertrag(?:es)?|Abkommen(?:s)?|Übereinkommen(?:s)?|'
                        r'Beschluss(?:es)?|Richtlinie|Satzung|Erlass(?:es)?|Anordnung|Ordnung|Protokoll(?:s)?|Urteil(?:s)?|Gesetzbuch(?:es)?)\s+vom\s*$')
INKRAFT = re.compile(r'(?:tritt|treten)\s[^.]{0,120}(?:in Kraft|außer Kraft)|Inkrafttreten|Außerkrafttreten|Geltungsdauer', re.I)
UEBERG = re.compile(r'Übergang|Überleitung|Anwendungs|Erstmalig|Befristet|Sonderregelung|Ausnahme', re.I)


def datumsstellen(t):
    """(jahr, monat, tag, rolle, start, ende); rolle frist|stichtag|zitat|sonst."""
    out = []
    for m in DATUM.finditer(t):
        if m.group(1):
            d, mo, j = int(m.group(1)), MON[m.group(2).lower()], int(m.group(3))
        else:
            d, mo, j = int(m.group(4)), int(m.group(5)), int(m.group(6))
        vor = t[max(0, m.start() - 60):m.start()]
        if ZITATDATUM.search(vor) or re.search(r'\(BGBl|BGBl\.|BAnz|ABl\.', t[m.end():m.end() + 12]):
            rolle = 'zitat'
        elif FASSUNG_NACH.match(t, m.end()):
            rolle = 'stichtag'
        elif ALTFALL_NACH.match(t, m.end()):
            rolle = 'frist' if j < STJ - 5 else 'stichtag'
        elif FRIST_VOR.search(vor):
            rolle = 'frist'
        elif STICH_VOR.search(vor):
            rolle = 'stichtag'
        else:
            rolle = 'sonst'
        out.append((j, mo, d, rolle, m.start(), m.end()))
    for m in JAHR.finditer(t):
        j = int(m.group(2) or m.group(1))
        if 1900 <= j <= 2100:
            out.append((j, 12, 31, 'jahr', m.start(), m.end()))
    return out


def vergangen(j, mo, d):
    return f'{j:04d}-{mo:02d}-{d:02d}' < STICHTAG


def abdeckung(t, fr):
    """Anteil des Normtexts (nach Zeichen) in Absätzen, die selbst eine vergangene Frist tragen.
    Ein langer Paragraph mit einer alten Frist in einem Nebensatz ist nicht erledigt."""
    pos, abs_, gesamt, gedeckt = 0, [], 0, 0
    for teil in t.split('\n'):
        ende = pos + len(teil)
        if any(pos <= x[4] < ende for x in fr):
            gedeckt += len(teil)
        gesamt += len(teil)
        pos = ende + 1
    return gedeckt / gesamt if gesamt else 0


def a01_norm(g, n, t):
    ds = datumsstellen(t)
    if not ds:
        return None
    titel = n.get('titel') or ''
    if INKRAFT.search(titel) or (INKRAFT.search(t) and len(t) < 400 and not re.search(r'bis zum|spätestens', t)):
        return ('inkrafttreten', ds)
    rel = [x for x in ds if x[3] != 'zitat']
    if not rel:
        return None
    if any(not vergangen(*x[:3]) for x in rel):
        return ('zukunft', ds)
    fr = [x for x in rel if x[3] in ('frist', 'jahr')]
    st = [x for x in rel if x[3] == 'stichtag']
    so = [x for x in rel if x[3] == 'sonst']
    if fr and not st:
        return ('ganz', ds) if abdeckung(t, fr) >= 0.6 else ('teilweise', ds)
    if fr and st:
        return ('teilweise', ds)
    if st or so:
        return ('stichtag', ds)
    return None


JAHRESAKT = re.compile(r'(?:\b(?:19|20)\d{2}\b)')
JAHRESTITEL = re.compile(r'Haushalt|Rechengröße|Bezugsgröße|Beitragssatz|Anpassung|Festsetzung|Bekanntmachung|Zuschuss|'
                         r'Regelbedarf|Rentenwert|Sachbezug|Pfändungsfrei|Mindestlohn|Ausgleichsabgabe|Jahresbericht|'
                         r'Bundesergänzungszuweisung|Ausgleichsjahr|Ausgleichsbetr|Zuteilung', re.I)

# ---------------------------------------------------------------- A02
ZAHL = r'(\d{1,3}(?:[ . ]\d{3})+|\d+)(?:,(\d{1,2}|-))?'
WAEHRUNG = re.compile(r'(?:' + ZAHL + r'\s*(?:Millionen|Milliarden|Mio\.|Mrd\.)?\s*)?'
                      r'\b(Deutsche[rn]?\s+Mark|DM|Reichsmark|Goldmark|Rentenmark|Pfennig(?:e|en)?|'
                      r'Mark der Deutschen Demokratischen Republik|Mark der DDR)\b(?!-)')
RM_BETRAG = re.compile(ZAHL + r'\s*RM\b')
HIST_GELD = re.compile(r'umgestellt|Umstellung|umgerechnet|Umrechnung|Euro|vor dem 1\. Januar 2002|bis zum 31\. Dezember 2001|'
                       r'Währungs|Eröffnungsbilanz|1948|Altguthaben|Altforderung|Uraltguthaben|Altsparer|Entschädigung|'
                       r'Lastenausgleich|Kriegsschad|Vertreibungsschad|Reparation|Wiedergutmachung|Hauptentschädigung|'
                       r'Reichsschuld|vor dem 1\. Juli 1990|bis zum 30\. Juni 1990|Beitritt|Schuldverschreibung|'
                       r'gezahlt worden|entrichtet worden|erhalten hat|bezogen hat|in der bis|gewährt worden|'
                       r'an die Stelle des (?:Geld)?[Bb]etrag|\b(?:19[4-9]\d|200[01])\b|Ortszuschlag|Bezugszeit', re.I)
HIST_GESETZ = re.compile(r'Lastenausgleich|Entschädigung|Währung|Umstellung|Kriegs|Reparation|Wiedergutmachung|Vertrieben|'
                         r'Heimkehrer|DM-Bilanz|D-Markbilanz|Altsparer|Feststellung|Allgemeines Kriegsfolgen|Bereinigung|'
                         r'Häftlingshilfe|Rehabilitierung|Vermögens|Ausgleichsleistung|Reichs|Gold|Münz|Flüchtl|Einigungsvertrag', re.I)
SPENT_ABK = re.compile(r'ÄndG|NeuRegG|NG\b|AnpG|AnpV|^RAG|^RAV|^UhAnpV|Vtr|Abk|Übk|BkG|FinG|^BerlinFG|VNG|UmwG|VerkG|Olymp|'
                       r'^KredFin|^FinAusgl|ÜbergG|Bek\b|Bek\s|^BesV|^EStRGEG|ÜbkG|AbkG|^BSV|^BSG|^DEFG|^KonjAusgl|^EVZStiftG|^BerlinFG')
KURS = 1.95583
FORTWIRKEND = re.compile(r'Euro-Gedenkmünze|Euro-Münze|Amtsbezeichnung')


def abgeloest():
    """Gesetzeskennungen, zu deren Jahresversion es eine jüngere im Bestand gibt (AELV 2015 neben AELV 2024)."""
    from quelle import index
    basis = collections.defaultdict(list)
    for x in index():
        m = re.match(r'^(.*?)\s*((?:19|20)\d{2})$', x['abk'] or '')
        if m:
            basis[m.group(1)].append((int(m.group(2)), x['id']))
    out = set()
    for b, v in basis.items():
        v.sort()
        out |= {i for j, i in v[:-1]}
    return out


def euro(zahl, dez, waehr, mult):
    if not zahl or not waehr.startswith(('Deutsch', 'DM')):
        return None
    v = float(re.sub(r'[ . ]', '', zahl) + ('.' + dez if dez and dez != '-' else ''))
    v *= {'Millionen': 1e6, 'Mio.': 1e6, 'Milliarden': 1e9, 'Mrd.': 1e9}.get(mult, 1)
    return round(v / KURS, 2)


# ---------------------------------------------------------------- A03
GESETZNAME = r'(?![\wäöüß]*(?:gesetz|ordnung|gesetzbuch|gesetzblatt|vertrag|abkommen|mark)(?:es|s|e|en)?\b)'
BEHOERDEN = [
    ('reich', re.compile(r'\bReichs' + GESETZNAME + r'(?:minister|regierung|kanzler|präsident|arbeitsminister|finanzminister|'
                         r'versicherungsamt|amt|anstalt|patentamt|gericht|finanzhof|knappschaft|stelle|monopol|aufsichtsamt|'
                         r'bank|schuldenverwaltung|verwaltung|behörde|statthalter|tag\b|rat\b)[\wäöüß]*'),
     'Reichsbehörde', 'Art. 129 GG (Verordnungsermächtigungen gehen auf die sachlich zuständige Stelle über); sonst Einzelfall'),
    ('reich_staat', re.compile(r'\bDeutsche[nms]? Reich(?:es|s)?\b'), 'Deutsches Reich (Staat)', 'alter Staat; Art. 123 bis 125 GG, Rechtsnachfolge des Bundes'),
    ('ddr', re.compile(r'\bDeutschen? Demokratischen? Republik\b|\bDDR\b'), 'DDR (Staat)', 'alter Staat; Einigungsvertrag vom 31. August 1990'),
    ('ddr_stelle', re.compile(r'\b(?:Ministerrat(?:es)?|Volkskammer|Volkspolizei|Nationalen? Volksarmee|Ministerium(?:s)? für Staatssicherheit|'
                              r'Staatlichen? Versicherung|Staatsbank|Rat(?:es)? des Bezirk(?:es|s)|Rat(?:es)? der Stadt)\b'),
     'DDR-Stelle', 'Einigungsvertrag Art. 13, 21, 22 (Überleitung der Verwaltung und des Vermögens)'),
    ('bundespost', re.compile(r'\bDeutschen? Bundespost\b|\bOberpostdirektion\w*|\bBundesminister(?:ium)?s? für Post und Telekommunikation\b'),
     'Deutsche Bundespost', 'Art. 143b GG, PTNeuOG 1994 (Postnachfolgeunternehmen, Bundesanstalt für Post und Telekommunikation); keine allgemeine Bezeichnungsklausel gefunden'),
    ('bundesbahn', re.compile(r'\bDeutschen? (?:Bundesbahn|Reichsbahn)\b|\bBundesbahndirektion\w*'),
     'Deutsche Bundesbahn / Reichsbahn', 'BEZNG § 1 (Bundeseisenbahnvermögen), Art. 87e, 143a GG'),
    ('bundesgrenzschutz', re.compile(r'\bBundesgrenzschutz(?!gesetz|neuregelung|beamtengesetz)\w*'),
     'Bundesgrenzschutz', 'umbenannt in Bundespolizei 2005; allgemeine Bezeichnungsklausel im Bestand nicht gefunden (offen)'),
    ('bundesanstalt_arbeit', re.compile(r'\bBundesanstalt für Arbeit\b(?!s)'),
     'Bundesanstalt für Arbeit', 'umbenannt in Bundesagentur für Arbeit 2004; allgemeine Bezeichnungsklausel im Bestand nicht gefunden (offen)'),
    ('rentenversicherung_alt', re.compile(r'\bBundesversicherungsanstalt für Angestellte\b|\bLandesversicherungsanstalt(?:en)?\b|\bBundesknappschaft\b'),
     'Rentenversicherungsträger alt', 'Organisationsreform 2005 (Deutsche Rentenversicherung); Klausel offen'),
    ('treuhand', re.compile(r'\bTreuhandanstalt\b'), 'Treuhandanstalt', 'TreuhUmbenV § 1 (umbenannt in BvS)'),
    ('aufsichtsamt_alt', re.compile(r'\bBundesaufsichtsamt(?:es|s)? für das (?:Kreditwesen|Versicherungswesen)\b|\bBundesaufsichtsamt(?:es|s)? für den Wertpapierhandel\b'),
     'Bundesaufsichtsämter (vor BaFin)', 'FinDAG 2002 (BaFin); Klausel offen'),
    ('bundesamt_finanzen', re.compile(r'\bBundesamt(?:es|s)? für Finanzen\b'), 'Bundesamt für Finanzen', 'seit 2006 Bundeszentralamt für Steuern; Klausel offen'),
]
MIN = re.compile(r'Bundesminist(?:er(?:in)?|eriums?|erien)\s+((?:(?:der|des|für|und|,)\s+[A-ZÄÖÜ][\wäöüß\-]+\s*){1,8})')
MIN_AKTUELL = {'der Finanzen', 'des Innern', 'des Inneren', 'des Auswärtigen', 'für Wirtschaft und Energie', 'der Justiz',
               'für Arbeit und Soziales', 'der Verteidigung', 'für Landwirtschaft, Ernährung und Heimat',
               'für Bildung, Familie, Senioren, Frauen und Jugend', 'für Gesundheit', 'für Verkehr',
               'für Umwelt, Klimaschutz, Naturschutz', 'für Forschung, Technologie und Raumfahrt',
               'für Wohnen, Stadtentwicklung und Bauwesen', 'für Digitales und Staatsmodernisierung', 'für Verteidigung',
               'für Justiz'}
HIST_BEH = re.compile(r'damalig|ehemalig|früher|bisherig|vor dem \d|bis zum \d|in der bis|zuständig gewesen|erteilt|erlassen|'
                      r'ausgestellt|beschäftigt|Beitrittsgebiet|Einigungsvertrag|Dienstzeit|Versorgung|nach dem Recht der|'
                      r'gehört hat|angehört|gewesen|war\b|waren\b|wurde|worden|Rechtsnachfolge|Vermögen|Wiedergutmachung|'
                      r'Verfolgte|Verfolgung|Staatsangehörig|Rehabilit', re.I)

# ---------------------------------------------------------------- A04
ALT_RS = re.compile(r'\b[\wäöüÄÖÜ]*(?:daß|muß|müßt|läßt|laßt|faß|paß|miß|wuß|gewiß|schluß|schuß|schüß|fluß|flüß|guß|nuß|'
                    r'prozeß|kongreß|streß|laß|haß|meß|(?<!i)eß(?=[a-zäöü])|biß|riß|genuß|verdruß|schiffahrt|schlußf|stewardeß|'
                    r'kompromiß|zeugnis(?=se))[\wäöü]*', re.I)
ALT_RS_NICHT = re.compile(r'spaß|zeugnisse', re.I)
NEU_DASS = re.compile(r'\bdass\b')


def main():
    befunde = {c: [] for c in ('A01', 'A02', 'A03', 'A04')}
    z = {c: collections.defaultdict(collections.Counter) for c in ('A01', 'A02', 'A03', 'A04')}
    a01_gesetz = []
    alt_version = abgeloest()
    for g in gesetze():
        gid = g['id']
        titel_g = g.get('titel') or ''
        geltend = [n for n in g['normen'] if n['status'] == 'geltend']
        norm_klassen = collections.Counter()
        a01 = {}
        for n in geltend:
            a01[n['id']] = a01_norm(g, n, '\n'.join(a['text'] for a in n['absaetze'] if not a.get('weggefallen')))
            norm_klassen[a01[n['id']][0] if a01[n['id']] else 'ohne_datum'] += 1
        inhalt = sum(v for k, v in norm_klassen.items() if k not in ('inkrafttreten',))
        jahre = [int(j) for j in JAHRESAKT.findall(titel_g + ' ' + (g.get('abk') or ''))]
        grund = None
        if inhalt and norm_klassen['ganz'] and norm_klassen['ganz'] == inhalt - norm_klassen['ohne_datum'] and norm_klassen['ganz'] >= max(1, inhalt * 0.5):
            grund = 'alle datierten Normen erledigt'
        elif jahre and max(jahre) < STJ - 1 and JAHRESTITEL.search(titel_g) and not norm_klassen['zukunft']:
            grund = f'Jahresakt für {max(jahre)}'
        if grund and FORTWIRKEND.search(titel_g):
            grund = None   # Euro-Gedenkmünzen bleiben Zahlungsmittel, festgesetzte Amtsbezeichnungen gelten fort
        geld_hist_gesetz = bool(SPENT_ABK.search(g.get('abk') or '')) or gid in alt_version or bool(HIST_GESETZ.search(titel_g))
        for n in geltend:
            a02 = []   # (klasse, zitat, absatz, eu)
            for a in n['absaetze']:
                if a.get('weggefallen'):
                    continue
                t = a['text']
                # A02
                for m in WAEHRUNG.finditer(t):
                    w = m.group(3)
                    erl = grund or (a01[n['id']] and a01[n['id']][0] in ('ganz', 'inkrafttreten'))
                    hist = (not w.startswith(('Deutsch', 'DM'))) or bool(erl) \
                        or bool(HIST_GELD.search(t[max(0, m.start() - 200):m.end() + 200])) or geld_hist_gesetz
                    kl = 'historisch' if hist else ('regelbetrag' if m.group(1) else 'bezug')
                    z['A02'][gid][kl] += 1
                    a02.append((kl, ausschnitt(t, m.start(), m.end()), a.get('nr'),
                                euro(m.group(1), m.group(2), w, None) if kl == 'regelbetrag' else None))
                for m in RM_BETRAG.finditer(t):
                    z['A02'][gid]['historisch'] += 1
                    a02.append(('historisch', ausschnitt(t, m.start(), m.end()), a.get('nr'), None))
                # A03 (ohne Eingangs- und Schlussformeln, Organisationserlasse und zitierte Änderungsbefehle)
                formel = bool(re.search(r'(?:eingangsformel|schlussformel|unterschrift)$', n['id'])) or \
                    bool(re.search(r'Eingangsformel|Schlußformel|Schlussformel', n.get('titel') or '')) or \
                    bool(re.match(r'(?:BKOrgErl|.*OrgErl)', g.get('abk') or '')) or 'Organisationserla' in titel_g
                for key, rx, name, ueber in ([] if formel else BEHOERDEN):
                    for m in rx.finditer(t):
                        vor = t[max(0, m.start() - 300):m.start()]
                        if vor.count('„') > vor.count('“') or vor.count('"') % 2 == 1:
                            continue
                        umg = t[max(0, m.start() - 160):m.end() + 160]
                        hist = bool(HIST_BEH.search(umg)) or key in ('ddr', 'reich_staat')
                        kl = 'historisch' if hist else 'bezeichnung_in_regel'
                        z['A03'][gid][key + ':' + kl] += 1
                        befunde['A03'].append({'ort': n['id'], 'absatz': a.get('nr'), 'zitat': ausschnitt(t, m.start(), m.end()), 'ziel': '',
                                               'beleg': beleg(g, n), 'klasse': kl, 'stelle': key,
                                               'notiz': f'{name}. Überleitung: {ueber}. ' + ('Bezug wirkt historisch.' if hist else
                                                        'Bezeichnung in geltender Regel: überholt; ob übergeleitet oder ins Leere zeigend, hängt an der Überleitung.'),
                                               'vorschlag': '' if hist else 'Bezeichnung der heute zuständigen Stelle einsetzen'})
                for m in ([] if formel else MIN.finditer(t)):
                    vor = t[max(0, m.start() - 300):m.start()]
                    if vor.count('„') > vor.count('“') or vor.count('"') % 2 == 1:
                        continue
                    k = re.sub(r'\s+(?:und|,)$', '', m.group(1).strip())
                    k = re.sub(r'\s+der Bundesrepublik.*$', '', k)
                    if k in MIN_AKTUELL or not re.match(r'(?:der|des|für) ', k) or k.startswith('und'):
                        continue
                    umg = t[max(0, m.start() - 160):m.end() + 160]
                    hist = bool(HIST_BEH.search(umg))
                    kl = 'historisch' if hist else 'bezeichnung_in_regel'
                    z['A03'][gid]['ministerium_alt:' + kl] += 1
                    befunde['A03'].append({'ort': n['id'], 'absatz': a.get('nr'), 'zitat': ausschnitt(t, m.start(), m.end()), 'ziel': '',
                                           'beleg': beleg(g, n), 'klasse': kl, 'stelle': 'ministerium_alt', 'ressort': k,
                                           'notiz': f'Frühere Ressortbezeichnung „Bundesministerium {k}“. Zuständigkeit geht nach § 1 ZustAnpG '
                                                    'auf das heute zuständige Ressort über: überholte Bezeichnung, nicht ins Leere.',
                                           'vorschlag': '' if hist else 'Ressortbezeichnung bei nächster Zuständigkeitsanpassungsverordnung (§ 2 ZustAnpG) anpassen'})
                # A04
                alt = [m.group(0) for m in ALT_RS.finditer(t) if not ALT_RS_NICHT.search(m.group(0))]
                if alt:
                    z['A04'][gid]['alt'] += len(alt)
                    for w in alt:
                        z['A04'][gid]['w:' + w.lower()] += 1
                z['A04'][gid]['dass_neu'] += len(NEU_DASS.findall(t))
            if a02:
                rang = {'regelbetrag': 0, 'bezug': 1, 'historisch': 2}
                kl = min((x[0] for x in a02), key=rang.get)
                bsp = next(x for x in a02 if x[0] == kl)
                z['A02'][gid]['normen_' + kl] += 1
                befunde['A02'].append({'ort': n['id'], 'absatz': bsp[2], 'zitat': bsp[1], 'ziel': '', 'beleg': beleg(g, n),
                                       'klasse': kl, 'betraege': len(a02),
                                       'notiz': ('Betrag in Deutscher Mark in fortgeltender Regel: gilt kraft Art. 14 VO (EG) Nr. 974/98 als Euro-Betrag '
                                                 '(1 Euro = 1,95583 DM). Überholt, nicht falsch.' if kl == 'regelbetrag' else
                                                 'Historischer Bezug auf alte Währung (erledigte Norm, Jahresakt, Umstellung, Altforderung, Änderungsbefehl); gewollt.'
                                                 if kl == 'historisch' else 'Nennung der Deutschen Mark ohne Betrag; Bezug prüfen.')
                                                + f' {len(a02)} Währungsangaben in der Norm.',
                                       'vorschlag': (f'Betrag in Euro fassen (rund {bsp[3]:,.2f} Euro)'.replace(',', ' ').replace('.', ',') if bsp[3] else
                                                     'Beträge in Euro fassen' if kl == 'regelbetrag' else '')})
            # A01 je Norm
            t = '\n'.join(a['text'] for a in n['absaetze'] if not a.get('weggefallen'))
            r = a01[n['id']]
            if not r:
                continue
            kl, ds = r
            z['A01'][gid][kl] += 1
            if kl in ('ganz', 'teilweise'):
                fr = [x for x in ds if x[3] in ('frist', 'jahr')]
                spaet = max(fr)
                bsp = fr[0]
                befunde['A01'].append({'ort': n['id'], 'absatz': None, 'zitat': ausschnitt(t, bsp[4], bsp[5]), 'ziel': '',
                                       'beleg': beleg(g, n), 'klasse': 'norm_ganz' if kl == 'ganz' else 'norm_teilweise',
                                       'spaetestes_datum': f'{spaet[0]:04d}-{spaet[1]:02d}-{spaet[2]:02d}',
                                       'uebergangsnorm': bool(UEBERG.search(n.get('titel') or '')),
                                       'notiz': ('Alle Fristen und Jahresangaben der Norm liegen vor dem Stichtag, kein Stichtag einer fortgeltenden Regel erkannt: '
                                                 'Regelungsgehalt vermutlich erledigt.' if kl == 'ganz' else
                                                 'Abgelaufene Frist neben Stichtag: Teil der Norm vermutlich erledigt, Rest kann fortgelten.')
                                                + f' Spätestes Datum {spaet[2]}.{spaet[1]}.{spaet[0]}. Altfälle können noch offen sein.',
                                       'vorschlag': 'Norm als gegenstandslos aufheben (nach Prüfung auf offene Altfälle)' if kl == 'ganz' else
                                                    'Erledigten Satz streichen'})
        # A01 je Gesetz
        if grund:
            a01_gesetz.append({'ort': gid, 'absatz': None, 'zitat': titel_g[:200], 'ziel': '', 'beleg': beleg(g),
                               'klasse': 'gesetz_ganz', 'grund': grund, 'normen': inhalt,
                               'notiz': f'Kandidat „ganzes Gesetz erledigt“: {grund}. Kann für vergangene Zeiträume noch angewendet werden.',
                               'vorschlag': 'Gesetz als gegenstandslos aufheben oder in die Bereinigung aufnehmen'})
    befunde['A01'] = a01_gesetz + befunde['A01']

    # Befunddateien: A02 und A03 ohne den rein historischen Teil als Befund? Nein: alle Treffer, Klasse im Feld.
    for code, zeilen in befunde.items():
        if code == 'A04':
            continue
        for i, b in enumerate(zeilen, 1):
            b['id'] = f'{code}-{i:06d}'
            b['code'] = code
            b['stufe'] = 'kandidat'
        schreibe_jsonl(os.path.join(BEFUNDE, f'{code}.jsonl'), [{k: b[k] for k in ['id', 'code', 'ort', 'absatz', 'zitat', 'ziel', 'stufe', 'beleg', 'notiz', 'vorschlag']} |
                                                                {k: v for k, v in b.items() if k not in ('id', 'code', 'ort', 'absatz', 'zitat', 'ziel', 'stufe', 'beleg', 'notiz', 'vorschlag')}
                                                                for b in zeilen])
    # A04 als Zählung je Gesetz, Befund je Gesetz
    a04 = []
    for gid, c in sorted(z['A04'].items(), key=lambda kv: -kv[1]['alt']):
        if not c['alt']:
            continue
        top = sorted(((k[2:], v) for k, v in c.items() if k.startswith('w:')), key=lambda kv: -kv[1])[:5]
        a04.append({'id': f'A04-{len(a04) + 1:06d}', 'code': 'A04', 'ort': gid, 'absatz': None,
                    'zitat': ', '.join(f'{w} ({v})' for w, v in top), 'ziel': '', 'stufe': 'kandidat',
                    'beleg': f"https://www.gesetze-im-internet.de/{gid.split('/')[1]}/",
                    'notiz': f"{c['alt']} Wörter in alter Rechtschreibung, daneben {c['dass_neu']}× „dass“. "
                             'Alte Schreibung ist rechtlich unschädlich; amtliche Texte werden erst bei Änderung angepasst.'
                             + (' Gemischte Schreibung im selben Gesetz.' if c['dass_neu'] else ''),
                    'vorschlag': 'Bei der nächsten Neubekanntmachung auf geltende Rechtschreibung umstellen',
                    'alt': c['alt'], 'dass_neu': c['dass_neu']})
    schreibe_jsonl(os.path.join(BEFUNDE, 'A04.jsonl'), a04)

    os.makedirs(os.path.join(HIER, 'zaehlung'), exist_ok=True)
    for code in ('A01', 'A02', 'A03', 'A04'):
        spalten = sorted({k for c in z[code].values() for k in c if not k.startswith('w:')})
        with open(os.path.join(HIER, 'zaehlung', f'{code}.tsv'), 'w') as f:
            f.write('gesetz\t' + '\t'.join(spalten) + '\n')
            for gid, c in sorted(z[code].items(), key=lambda kv: -sum(v for k, v in kv[1].items() if not k.startswith('w:'))):
                if any(c[k] for k in spalten if k != 'dass_neu'):
                    f.write(gid + '\t' + '\t'.join(str(c[k]) for k in spalten) + '\n')
    # Kurzübersicht
    for code in ('A01', 'A02', 'A03'):
        k = collections.Counter(b['klasse'] for b in befunde[code])
        print(code, len(befunde[code]), dict(k), 'Gesetze', len({b['ort'].split('/')[1] for b in befunde[code]}))
    print('A01 Normklassen', dict(sum((c for c in z['A01'].values()), collections.Counter())))
    print('A03 Stellen', dict(collections.Counter(b['stelle'] for b in befunde['A03'])))
    print('A04 Gesetze', len(a04), 'Wörter', sum(b['alt'] for b in a04), 'gemischt', sum(1 for b in a04 if b['dass_neu']))


if __name__ == '__main__':
    main()
