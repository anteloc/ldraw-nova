#!/usr/bin/env python3
"""Turn a parts list exported by LeoCAD into a CSV file for Rebrickable.

    leocad -l data/ldraw MODEL.mpd -csv parts.csv
    .venv/bin/python scripts/rebrickable_csv.py parts.csv rebrickable.csv
"""
import argparse
import csv
from pathlib import Path

LEOCAD = ['Part Name', 'Color', 'Quantity', 'Part ID', 'Color Code']
REBRICKABLE = ['Part Name', 'Color Name', 'Quantity', 'Part', 'Color']


def convert(source, target):
    with open(source, newline='', encoding='utf-8-sig') as file:
        header, *rows = csv.reader(file)
    if header != LEOCAD:
        raise SystemExit(f'{source} is not a LeoCAD parts list: expected the columns {",".join(LEOCAD)}')
    part = LEOCAD.index('Part ID')
    for row in rows:
        row[part] = row[part].removesuffix('.dat')
    with open(target, 'w', newline='', encoding='utf-8') as file:
        csv.writer(file, lineterminator='\n').writerows([REBRICKABLE, *rows])
    return len(rows)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('source', type=Path, help='parts CSV file exported by LeoCAD')
    parser.add_argument('target', type=Path, help='CSV file to write')
    args = parser.parse_args()
    print(f'{args.target}: {convert(args.source, args.target)} rows')
