#!/usr/bin/env python3
"""Download a conference schedule and link it from an event note.

Stores the schedule unchanged under raw/events/<series>/<acronym>.schedule.<ext>
and sets `schedule_url` plus `schedule_xml` / `schedule_json` in the event
note's frontmatter.

Usage:
  python3 scripts/fetch_schedule.py <event-note.md> <series> <acronym> <url> [<url> ...]

Example:
  python3 scripts/fetch_schedule.py "01_event-series/Subscribe/Subscribe 11.md" subscribe subscribe11 \\
      https://pretalx.c3voc.de/subscribe11/schedule/export/schedule.xml \\
      https://pretalx.c3voc.de/subscribe11/schedule.json

For a file you already have (e.g. an export from tracker.c3voc.de), pass its
local path instead of a URL; `schedule_url` is then left unchanged.

Only the Python standard library is used.
"""
from __future__ import annotations

import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent.parent
TIMEOUT = 30


def fetch(src: str) -> bytes:
    if re.match(r'^https?://', src):
        with urlopen(Request(src, headers={'User-Agent': 'podcasterei-schedule-fetch'}), timeout=TIMEOUT) as r:
            return r.read()
    return Path(src).read_bytes()


def kind(data: bytes) -> str:
    head = data.lstrip()[:1]
    if head == b'<':
        ET.fromstring(data)  # raises if not well-formed
        return 'xml'
    if head in (b'{', b'['):
        json.loads(data)
        return 'json'
    raise ValueError('neither XML nor JSON')


def set_fields(note: Path, fields: dict[str, str]) -> None:
    text = note.read_text()
    if not text.startswith('---\n'):
        raise ValueError(f'{note}: no frontmatter')
    end = text.find('\n---', 4)
    fm, body = text[4:end], text[end:]
    anchor = 'url'
    for key in ('schedule_url', 'schedule_xml', 'schedule_json'):
        if key not in fields:
            continue
        line = f'{key}: {fields[key]}'
        if re.search(rf'^{key}:.*$', fm, re.M):
            fm = re.sub(rf'^{key}:.*$', line, fm, count=1, flags=re.M)
        elif re.search(rf'^{anchor}:.*$', fm, re.M):
            fm = re.sub(rf'^({anchor}:.*)$', lambda m: m.group(1) + '\n' + line, fm, count=1, flags=re.M)
        else:
            fm = fm.rstrip('\n') + '\n' + line
        anchor = key
    note.write_text('---\n' + fm + body)


def main(argv: list[str]) -> int:
    if len(argv) < 5:
        print(__doc__)
        return 2
    note, series, acronym, sources = ROOT / argv[1], argv[2], argv[3], argv[4:]
    if not note.is_file():
        print(f'event note not found: {note}')
        return 1
    outdir = ROOT / 'raw' / 'events' / series
    outdir.mkdir(parents=True, exist_ok=True)
    fields: dict[str, str] = {}
    for src in sources:
        data = fetch(src)
        ext = kind(data)
        target = outdir / f'{acronym}.schedule.{ext}'
        target.write_bytes(data)
        fields[f'schedule_{ext}'] = str(target.relative_to(ROOT))
        if re.match(r'^https?://', src) and 'schedule_url' not in fields:
            fields['schedule_url'] = src
        print(f'{src} -> {target.relative_to(ROOT)} ({len(data)} bytes)')
    set_fields(note, fields)
    print(f'updated {note.relative_to(ROOT)}: {", ".join(fields)}')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
