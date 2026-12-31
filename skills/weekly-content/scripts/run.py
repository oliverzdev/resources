"""Schedule a fixed queue of indivisible tasks with prerequisite checks."""
import argparse
import json
from pathlib import Path
from graphlib import TopologicalSorter, CycleError


def rows(data, key, size):
    items = data.get(key)
    if not isinstance(items,list) or not items:
        raise ValueError(f'Provide a nonempty list of {key}')
    names = set()
    for item in items:
        if not isinstance(item,list) or len(item)!=size:
            raise ValueError(f'Check the sample format for {key}')
        label, minutes = item[:2]
        if not isinstance(label,str) or not label.strip() or label!=label.strip() or label in names:
            raise ValueError(f'Use distinct, trimmed names in {key}')
        names.add(label)
        if type(minutes)!=int or not (int(key=="tasks") <= minutes <= 1440):
            raise ValueError(f'Check minutes in {key}')
    return items


def plan(data):
    if not isinstance(data,dict) or set(data)!={'blocks','tasks'}:
        raise ValueError('Provide blocks and tasks')
    blocks = rows(data,'blocks',2)
    tasks = rows(data,'tasks',3)
    if sum(t for _,t in blocks)>7*1440:
        raise ValueError('More than one week of available time')
    names = {name for name,_,_ in tasks}
    graph = TopologicalSorter()
    for name,_,deps in tasks:
        if not isinstance(deps,list) or not all(isinstance(dep,str) and dep in names for dep in deps):
            raise ValueError(f'Unknown or invalid prerequisite for {name}')
        graph.add(name,*deps)
    try:
        graph.prepare()
    except CycleError as exc:
        raise ValueError('Circular task dependencies') from exc
    done = set()
    schedule = []
    for block,capacity in blocks:
        used = 0
        slots = []
        while True:
            ready = next(((name,t) for name,t,deps in tasks if name not in done
                          and t<=capacity-used and done.issuperset(deps)), None)
            if ready is None:
                break
            name,t = ready
            slots.append(dict(task=name,offsetMinutes=used,minutes=t))
            done.add(name)
            used += t
        schedule.append(dict(block=block,tasks=slots,spareMinutes=capacity-used))
    deferred = [dict(task=name,minutes=t,waitingFor=[x for x in deps if x not in done])
                for name,t,deps in tasks if name not in done]
    return dict(schedule=schedule,deferred=deferred)


if __name__=='__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('input',type=Path)
    cli.add_argument('-o','--output',type=Path)
    args = cli.parse_args()
    try:
        text = json.dumps(plan(json.loads(args.input.read_text(encoding='utf-8-sig'))),indent=2,ensure_ascii=False)
        if args.output:
            with args.output.open('x',encoding='utf-8') as out:
                print(text,file=out)
        else:
            print(text)
    except (ValueError,OSError) as exc:
        cli.error(str(exc))
