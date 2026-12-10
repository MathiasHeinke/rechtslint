"""Aufruf: python3 -m rechtslint <befehl>

bauen      Korpus lesen, Verweise erkennen, daten/bund/ und befunde/ schreiben
nurtext    nur daten/bund/ ohne Verweise (schnell)
md         md/<kennung>.md aus daten/bund/ schreiben
stichprobe <code> [n]  Stichprobe am amtlichen Text ziehen
neuris     gelesene echte Befunde gegen NeuRIS abgleichen (Zweitquelle)
test       Tests der Verweiserkennung
"""
import sys


def main(argv):
    cmd = argv[1] if len(argv) > 1 else ''
    if cmd == 'bauen':
        from .bauen import bauen
        from .befunde import schreibe_befunde
        gesetze = bauen()
        schreibe_befunde(gesetze)
    elif cmd == 'nurtext':
        from .bauen import bauen
        bauen(mit_verweisen=False)
    elif cmd == 'md':
        from .markdown import schreibe_md
        schreibe_md()
    elif cmd == 'stichprobe':
        from .stichprobe import ziehen
        ziehen(argv[2], int(argv[3]) if len(argv) > 3 else 50)
    elif cmd == 'neuris':
        from .neuris import abgleich
        abgleich(tuple(argv[2:]) or ('V01', 'V02', 'V05', 'T03'))
    elif cmd == 'test':
        import unittest
        import os
        here = os.path.dirname(os.path.abspath(__file__))
        r = unittest.TextTestRunner(verbosity=1).run(unittest.defaultTestLoader.discover(os.path.join(here, 'tests')))
        sys.exit(0 if r.wasSuccessful() else 1)
    else:
        print(__doc__)
        sys.exit(2)


if __name__ == '__main__':
    main(sys.argv)
