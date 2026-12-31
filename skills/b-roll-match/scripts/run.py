"""Match labeled, cleared source ranges to voice timeline windows."""
from decimal import Decimal


def ms(value):
    if type(value) not in (float,int) or not 0<=value<=86400:
        raise ValueError('Use nonnegative seconds up to one day')
    ticks = Decimal(str(value))*1000
    if ticks != int(ticks):
        raise ValueError('Use at most three decimal places')
    return int(ticks)


def label(value):
    if not isinstance(value,str) or not value.strip():
        raise ValueError('Use nonempty text labels')
    return value.strip()


def run(data):
    clips,windows=data['clips'],data['windows']
    if not isinstance(clips,list) or not isinstance(windows,list) or not windows:
        raise ValueError('Supply a clip list and at least one narration window')
    pool={}
    ids=set()
    for row in clips:
        if not isinstance(row,list) or len(row)!=5 or type(row[4])!=bool:
            raise ValueError('Use [ID, action, source in, source out, true or false]')
        key,tag,start,end,cleared=row
        key=label(key)
        tag=label(tag).casefold()
        start,end=ms(start),ms(end)
        if key.casefold() in ids or end<=start:
            raise ValueError('Duplicate clip ID or invalid source range')
        ids.add(key.casefold())
        if cleared:
            pool.setdefault(tag,[]).append((end-start,key,start))
    for group in pool.values():
        group.sort()
    requests=[]
    last=0
    for row in windows:
        if not isinstance(row,list) or len(row)!=3:
            raise ValueError('Use [timeline in, timeline out, action]')
        a,b,action=row
        a,b=ms(a),ms(b)
        if a<last or b<=a:
            raise ValueError('Use non-overlapping, ordered timeline windows')
        last=b
        requests.append((a,b,label(action)))
    edits=[]
    gaps=[]
    for a,b,action in sorted(requests,key=lambda item:item[0]-item[1]):
        candidates=pool.get(action.casefold(),[])
        index=next((i for i,clip in enumerate(candidates) if clip[0]>=b-a),None)
        base=dict(action=action,timelineIn=a/1000,timelineOut=b/1000)
        if index is None:
            gaps.append(dict(**base,neededSeconds=(b-a)/1000))
        else:
            _,key,start=candidates.pop(index)
            edits.append(dict(**base,clip=key,sourceIn=start/1000,sourceOut=(start+b-a)/1000))
    return dict(inserts=sorted(edits,key=lambda x:x['timelineIn']),
                shotRequests=sorted(gaps,key=lambda x:x['timelineIn']),audio='Keep original narration')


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
