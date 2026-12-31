"""Conservative candidate extraction for a known owner list."""
import argparse
from datetime import date
import json
from pathlib import Path
import re

COMMIT = re.compile(
    r'(?P<owner>.+?) will (?P<task>.+?) by '
    r'(?P<due>Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday|today|tomorrow|[0-9]{4}-[0-9]{2}-[0-9]{2})\.?$'
)
UNCERTAIN = re.compile(
    r'[,;:!?\"]|\b(?:not|no|never|unless|if|when|once|maybe|possibly|probably|would|should|may|might|could|try|hope|consider|will|by|or|but|pending|tentatively|instead)\b|n[’\x27]t\b',
    re.IGNORECASE,
)


def collect(data):
    if not isinstance(data, dict):
        raise ValueError('Expected a JSON object')
    owners, lines = data.get('owners'), data.get('lines')
    for group in (owners,lines):
        if not isinstance(group,list) or not group or not all(
            isinstance(x,str) and x.strip() and len(x.splitlines())==1 for x in group
        ):
            raise ValueError('Supply nonempty owners and lines, one statement per item')
    names = {name.strip() for name in owners}
    if len(names)!=len(owners) or any(
        name.casefold() in {'we','they','i','you','someone','anyone','everyone','team','he','she','tbd'} for name in names
    ):
        raise ValueError('Use distinct named owners')
    report = dict(candidates=[], decisions=[], questions=[], review=[])
    for number, original in enumerate(lines, 1):
        line = original.strip()
        entry = dict(line=number, source=original)
        if line.endswith('?'):
            report['questions'].append(entry)
            continue
        if re.fullmatch(r'Decision:\s+\S.*',line):
            report['decisions'].append(entry)
            continue
        match = COMMIT.fullmatch(line)
        if match and match['owner'] in names and match['task'].strip() and not UNCERTAIN.search(match['task']):
            try:
                if match['due'][0].isdigit():
                    date.fromisoformat(match['due'])
            except ValueError:
                pass
            else:
                report['candidates'].append(dict(entry,**match.groupdict()))
                continue
        report['review'].append(entry)
    return report


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('input',type=Path)
    cli.add_argument('-o','--output',type=Path)
    args=cli.parse_args()
    try:
        result=json.dumps(collect(json.loads(args.input.read_text(encoding='utf-8-sig'))),indent=2,ensure_ascii=False)
        if args.output:
            with args.output.open('x',encoding='utf-8') as output:
                print(result,file=output)
        else:
            print(result)
    except (ValueError,OSError) as exc:
        cli.error(str(exc))
