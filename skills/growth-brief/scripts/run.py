"""Write a scoped experiment brief without mixing search clicks with completion data."""
from collections import Counter
from datetime import date,timedelta


def count(n):
    if type(n)!=int or not 0<=n<=10**15:
        raise ValueError('Expected nonnegative whole counts')
    return n


def text(s):
    if not isinstance(s,str) or not s.strip():
        raise ValueError('Use nonempty text labels')
    return s.strip()


def run(data):
    page=text(data['page'])
    start,end=(date.fromisoformat(data[key]) for key in ('start','end'))
    days=(end-start).days+1
    if not 1<=days<=366 or not isinstance(data['rows'],list) or not isinstance(data['blockers'],list):
        raise ValueError('Supply lists of rows and blockers, with a 1–366 day interval')
    seen=set()
    impressions=clicks=0
    for row in data['rows']:
        if not isinstance(row,list) or len(row)!=4:
            raise ValueError('Expected date, page, impressions and clicks')
        day,url,total,visits=row
        d=date.fromisoformat(day)
        if url!=page or not start<=d<=end:
            continue
        if d in seen or count(visits)>count(total):
            raise ValueError('Check duplicate days or clicks above impressions')
        seen.add(d)
        impressions+=total
        clicks+=visits
    if len(seen)!=days:
        raise ValueError('Missing daily page totals in this window')
    completed=data.get('completions')
    if completed is not None:
        count(completed)
    tags=Counter(text(x).casefold() for x in data['blockers'])
    return dict(page=page,filters=text(data['filter']),window=[str(start),str(end)],
                impressions=impressions,clicks=clicks,
                ctrPercent=round(100*clicks/impressions,4) if impressions else None,
                blockerMentions=tags.most_common(),change=text(data['change']),
                event=text(data['event']),completions=completed,
                nextWindow=[str(end+timedelta(days=1)),str(end+timedelta(days=days))])


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError('Duplicate JSON key: ' + key)
        result[key] = value
    return result


if __name__ == '__main__':
    import argparse
    import json
    from pathlib import Path

    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('input', type=Path)
    cli.add_argument('-o', '--output', type=Path)
    args = cli.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding='utf-8-sig'), object_pairs_hook=unique)
        if not isinstance(data, dict) or not data:
            raise ValueError('Use an object like sample.json')
        result = json.dumps(run(data), indent=2, ensure_ascii=False, allow_nan=False)
        if args.output:
            with args.output.open('x', encoding='utf-8') as output:
                print(result, file=output)
        else:
            print(result)
    except (ValueError, OSError, OverflowError, TypeError, KeyError) as exc:
        cli.error(str(exc))
