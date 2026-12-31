"""Review visitor paths using explicit observations, without network access."""


def label(text):
    if not isinstance(text,str) or not text.strip():
        raise ValueError('Supply concise text for every label')
    return text.strip()


def status(value):
    if value not in ('pass','fail','unknown'):
        raise ValueError('Use pass, fail or unknown')
    return value


def run(data):
    goal=label(data['goal'])
    event=label(data['event'])
    if not isinstance(data['paths'],list) or not data['paths']:
        raise ValueError('List the observed calls to action in reading order')
    paths=[]
    for index,item in enumerate(data['paths'],1):
        if not isinstance(item,dict) or not isinstance(item['steps'],list) or not item['steps']:
            raise ValueError('Record at least one step for each entry point')
        matches=label(item['goal']).casefold()==goal.casefold()
        obstacle=None
        for step in item['steps']:
            if not isinstance(step,list) or len(step)!=2:
                raise ValueError('Use [step label, status]')
            name,state=label(step[0]),status(step[1])
            if state!='pass' and obstacle is None:
                obstacle=dict(step=name,status=state)
        result=status(item['outcome'])
        if result=='pass' and obstacle:
            raise ValueError('A passing path requires evidence for every step')
        if result!='pass' and not obstacle:
            obstacle=dict(step=event if matches else 'Other outcome',status=result)
        paths.append(dict(position=index,label=label(item['label']),matches=matches,
                          outcome=result,firstUnresolved=obstacle))
    primary=paths[0]
    verified=next((p for p in paths if p['matches'] and p['outcome']=='pass'),None)
    relevant=next((p for p in paths if p['matches']),None)
    if verified==primary:
        change='Keep the first action and measure completed tasks.'
    elif verified:
        change=f"Test placing action {verified['position']} beside the promise."
    elif relevant:
        issue=relevant['firstUnresolved']
        verb='Verify' if issue['status']=='unknown' else 'Fix'
        change=f"{verb} the first unresolved step on action {relevant['position']}: "+issue['step']
    else:
        change='Provide a testable path to the promised task.'
    return dict(promise=label(data['promise']),goal=goal,measure=event,paths=paths,
                verifiedPosition=verified['position'] if verified else None,nextTest=change)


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
