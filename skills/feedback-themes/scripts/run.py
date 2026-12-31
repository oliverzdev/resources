"""Count anonymous reporters and message mentions by supplied issue label."""
import argparse
import csv
import json
import re
from collections import Counter, defaultdict
from pathlib import Path


def summarize(stream):
    rows = csv.reader(stream, strict=True)
    if next(rows, None) != ['message', 'reporter', 'issue']:
        raise ValueError('Expected message,reporter,issue in that order')
    owners = {}
    seen = set()
    reporters = defaultdict(set)
    mentions = Counter()
    skipped = 0
    for n, row in enumerate(rows, 2):
        if len(row) != 3:
            raise ValueError(f'Row {n}: expected three columns')
        message, person, tag = (value.strip() for value in row)
        if not re.fullmatch('M[1-9][0-9]{0,11}', message) or not re.fullmatch('R[1-9][0-9]{0,11}', person):
            raise ValueError(f'Row {n}: use anonymous IDs like M12 and R7')
        if len(tag)>64 or not re.fullmatch('[a-z][a-z0-9]*(-[a-z0-9]+)*', tag):
            raise ValueError(f'Row {n}: use a short lowercase issue tag such as missing-date')
        if owners.setdefault(message, person) != person:
            raise ValueError(f'Row {n}: same message linked to different reporters')
        if (message, tag) in seen:
            skipped += 1
            continue
        seen.add((message, tag))
        reporters[tag].add(person)
        mentions[tag] += 1
    if not seen:
        raise ValueError('No feedback rows')
    themes = [dict(issue=k, reporters=len(reporters[k]), mentions=v) for k,v in mentions.items()]
    themes.sort(key=lambda x: (-x['reporters'], -x['mentions'], x['issue']))
    return dict(messages=len(owners), reporters=len(set(owners.values())),
                duplicateRows=skipped, themes=themes)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('csv', type=Path)
    parser.add_argument('-o','--output',type=Path)
    args = parser.parse_args()
    try:
        with args.csv.open(encoding='utf-8-sig',newline='') as stream:
            result = json.dumps(summarize(stream),indent=2)
        if args.output:
            with args.output.open('x',encoding='utf-8') as out:
                print(result,file=out)
        else:
            print(result)
    except (ValueError,OSError,csv.Error) as exc:
        parser.error(str(exc))


if __name__ == '__main__':
    main()
