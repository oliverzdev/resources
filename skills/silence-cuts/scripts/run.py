"""Offline helper. Run from the extracted Skill folder with Python 3.9+."""
import argparse
import json
import math
import sys
from pathlib import Path


def require(test, message):
    if not test:
        raise ValueError(message)


def number(value):
    require(type(value) in (float, int) and math.isfinite(value) and value >= 0,
            'Expected a nonnegative, finite number')
    return value


def intervals(rows):
    last = 0
    for start, end, *extra in rows:
        require(last <= number(start) < number(end), 'Use ordered, non-overlapping seconds')
        last = end
        yield start, end, extra


def run(d):
    handle = number(d['handle'])
    threshold = number(d['threshold'])
    cuts = []
    for start, end, flags in intervals(d['pauses']):
        require(not flags or flags == ['keep'], 'Optional third item must be keep')
        if not flags and end-start >= threshold-1e-9 and end-start > 2*handle:
            cuts.append([round(start+handle, 5), round(end-handle, 5)])
    return {'remove': cuts, 'secondsRemoved': round(sum(b-a for a,b in cuts), 5)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', nargs='?', type=Path,
                        default=Path(__file__).resolve().parents[1] / 'sample.json')
    parser.add_argument('-o', '--output', type=Path, help='New output file, never overwritten')
    args = parser.parse_args()
    data = json.loads(args.input.read_text(encoding='utf8'))
    require(isinstance(data, dict) and data, 'Expected an object like sample.json')
    result = run(data)
    text = result if isinstance(result, str) else json.dumps(result, indent=2, ensure_ascii=False, allow_nan=False)
    if args.output:
        with args.output.open('x', encoding='utf8') as out:
            print(text, file=out)
    else:
        print(text)


if __name__ == '__main__':
    try:
        main()
    except (KeyError, ValueError, TypeError, IndexError, AttributeError, OverflowError, OSError, ZeroDivisionError) as exc:
        sys.exit(f'Check the input, paths and sample format: {exc}')
