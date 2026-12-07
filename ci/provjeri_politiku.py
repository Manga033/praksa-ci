#!/usr/bin/env python3
"""Statička CI provjera nastavne politike, bez mreže i bez tokena."""
import json
from pathlib import Path
import sys


def provjeri(data):
    errors = []
    limit = data.get('limit')
    if type(limit) is not int or not 1 <= limit <= 10:
        errors.append('limit mora biti cijeli broj od 1 do 10')
    if type(data.get('window_seconds')) is not int or data['window_seconds'] != 60:
        errors.append('window_seconds mora biti 60')
    return errors


def main():
    if len(sys.argv) != 3:
        print('Upotreba: provjeri_politiku.py policy.json izvjestaj.json', file=sys.stderr)
        return 2
    try:
        data = json.loads(Path(sys.argv[1]).read_text())
        errors = provjeri(data) if isinstance(data, dict) else ['Politika mora biti JSON objekat.']
    except (OSError, ValueError) as exc:
        errors = ['Nečitljiva ili neispravna JSON politika: ' + type(exc).__name__]
    output = Path(sys.argv[2]); output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps({'ok': not errors, 'errors': errors}, indent=2, ensure_ascii=False) + '\n')
    print('PASS' if not errors else 'FAIL: ' + '; '.join(errors))
    return 0 if not errors else 1


if __name__ == '__main__': raise SystemExit(main())
