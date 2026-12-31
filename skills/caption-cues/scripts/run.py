"""Convert timed transcript segments to plain UTF-8 SRT. Python 3.9+."""
import argparse
import json
import math
import sys
import textwrap
from pathlib import Path


def stamp(ms):
    seconds, millis = divmod(ms, 1000)
    minutes, seconds = divmod(seconds, 60)
    hours, minutes = divmod(minutes, 60)
    return f'{hours:02}:{minutes:02}:{seconds:02},{millis:03}'


def convert(data, width=42, cps=20):
    if not isinstance(data, dict):
        raise ValueError('Expected a JSON object with lines or segments')
    rows = data.get('lines', data.get('segments'))
    if not isinstance(rows, list) or not rows:
        raise ValueError('Expected at least one timed line')
    cues, warnings = [], []
    previous = 0
    for i, row in enumerate(rows, 1):
        if isinstance(row, dict):
            row = [row.get(key) for key in ('start', 'end', 'text')]
        if not isinstance(row, list) or len(row) != 3 or not isinstance(row[2], str):
            raise ValueError(f'Cue {i}: expected [start, end, text]')
        start, end, raw = row
        if not all(type(t) in (int, float) and 0 <= t < 360000 and math.isfinite(t)
                   for t in (start, end)):
            raise ValueError(f'Cue {i}: timestamps must be seconds under 100 hours')
        a, b = round(start*1000), round(end*1000)
        if start < previous or b <= a:
            raise ValueError(f'Cue {i}: check overlap, order and duration')
        previous = end
        line = ' '.join(raw.split())
        if not line or any(token in line for token in ('-->', '<', '>', '\x00')):
            raise ValueError(f'Cue {i}: use nonempty plain text without markup')
        parts = textwrap.wrap(line, width, break_long_words=False, break_on_hyphens=False)
        if len(parts) > 2 or any(len(part) > width for part in parts):
            raise ValueError(f'Cue {i}: split at a timed boundary or increase --width')
        speed = len(line)*1000/(b-a)
        if speed > cps:
            warnings.append(f'Cue {i}: {speed:.1f} characters/sec. Review timing.')
        cues.append(f'{i}\n{stamp(a)} --> {stamp(b)}\n' + '\n'.join(parts))
    return '\n\n'.join(cues) + '\n\n', warnings


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('input', nargs='?', type=Path, default=Path(__file__).resolve().parents[1]/'sample.json')
    p.add_argument('-o', '--output', type=Path, help='New .srt path. Defaults to stdout.')
    p.add_argument('--width', type=int, default=42, help='Characters per line')
    p.add_argument('--cps', type=int, default=20, help='Warn above this many characters per second')
    args = p.parse_args()
    if args.width < 1 or args.cps < 1:
        p.error('Width and cps must be positive')
    try:
        text, warnings = convert(json.loads(args.input.read_text(encoding='utf-8-sig')), args.width, args.cps)
        for warning in warnings:
            print(warning, file=sys.stderr)
        if args.output:
            if args.output.suffix.lower() != '.srt':
                p.error('Choose a new .srt file')
            with args.output.open('x', encoding='utf-8', newline='\n') as out:
                out.write(text)
        else:
            sys.stdout.buffer.write(text.encode('utf-8'))
    except (OSError, ValueError) as exc:
        p.error(str(exc))


if __name__ == '__main__':
    main()
