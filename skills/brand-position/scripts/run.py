"""Draft two positioning options using explicitly reviewed evidence references."""


def text(value):
    if not isinstance(value,str) or not value.strip() or len(value.splitlines())!=1:
        raise ValueError('Use one nonempty line per field')
    return value.strip()


def run(data):
    audience,task,action,artifact=[text(data[k]) for k in ('audience','task','action','artifact')]
    if not isinstance(data['claims'],list) or not data['claims'] or not isinstance(data['evidence'],dict):
        raise ValueError('Supply a claim list and evidence object')
    accepted=[]
    held=[]
    seen=set()
    for row in data['claims']:
        if not isinstance(row,list) or len(row)!=2:
            raise ValueError('Each claim needs a sentence and an evidence ID')
        sentence,key=map(text,row)
        if sentence.casefold() in seen:
            raise ValueError('Review duplicate claims before continuing')
        seen.add(sentence.casefold())
        proof=data['evidence'].get(key)
        if proof is None:
            held.append(dict(claim=sentence,reason='missing reference'))
            continue
        if not isinstance(proof,dict) or type(proof.get('reviewed'))!=bool:
            raise ValueError('Use an explicit reviewed boolean')
        if not proof['reviewed']:
            held.append(dict(claim=sentence,reason='awaiting review'))
            continue
        accepted.append(dict(claim=sentence,id=key,label=text(proof['label']),observation=text(proof['observation'])))
    options=[]
    if accepted:
        cta='Open the '+artifact
        support=accepted[0]['claim']
        options=[dict(headline=action,body=f'{audience} can {task}. {support}',button=cta),
                 dict(headline=f'{audience}, {task}',body=support,button=cta)]
    return dict(options=options,reviewedClaims=accepted,heldClaims=held,requiresHumanReview=True)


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
