"""Kennungen nach Datenvertrag: bund/<gesetz>/<norm>."""
import re

UML = str.maketrans({'ä': 'ae', 'ö': 'oe', 'ü': 'ue', 'ß': 'ss', 'Ä': 'ae', 'Ö': 'oe', 'Ü': 'ue'})


def gesetz_kennung(gii_slug, ebene='bund'):
    s = gii_slug.lower().replace('_', '-')
    s = re.sub(r'-{2,}', '-', s).strip('-')
    return f'{ebene}/{s}'


def norm_slug(bez):
    """'§ 823' -> '823', 'Art 20a' -> 'art-20a', 'Art 229 § 6' -> 'art-229-6', 'Anlage 1' -> 'anlage-1'."""
    s = bez.replace('(XXXX)', '').translate(UML).lower()
    s = s.replace('§§', ' ').replace('§', ' ')
    s = re.sub(r'\b(?:artikel|art\.?)(?=\s|$|-|\d)', 'art', s)
    s = re.sub(r'[^a-z0-9]+', '-', s).strip('-')
    return s


def schluessel(nr):
    """Sortier- und Vergleichsschlüssel einer Nummer wie '48a' -> (48, 'a')."""
    m = re.match(r'(\d+)\s*([a-z]*)', nr)
    if not m:
        return (10 ** 9, nr)
    return (int(m.group(1)), m.group(2))
