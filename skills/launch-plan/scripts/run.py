"""Create a dated, draft-only launch checklist from explicit readiness flags."""
from datetime import date, timedelta


def run(data):
    if set(data) - {'launch','owner','approver','primary','backup'}:
        raise ValueError('Use only the fields in sample.json')
    launch = date.fromisoformat(data['launch'])
    if launch.isoformat() != data['launch']:
        raise ValueError('Use YYYY-MM-DD')
    missing = []
    people = {}
    for role in ('owner','approver'):
        name = data.get(role,'')
        if not isinstance(name,str):
            raise ValueError(f'Use text for {role}')
        if name.strip().casefold() in ('','unknown','tbd','unassigned','pending','n/a'):
            missing.append(role)
        else:
            people[role] = name.strip()
    checks = {}
    selected = None
    names = set()
    for role in ('primary','backup'):
        asset = data.get(role)
        if asset is None and role == 'backup':
            checks[role] = ['not supplied']
            continue
        if not isinstance(asset,dict) or set(asset) != {'name','ready','approved'}:
            raise ValueError(f'Check {role} fields')
        name = asset['name']
        if not isinstance(name,str) or not name.strip() or name.strip().casefold() in names:
            raise ValueError('Use distinct asset names')
        names.add(name.strip().casefold())
        if any(type(asset[k]) is not bool for k in ('ready','approved')):
            raise ValueError('Use true or false for readiness and approval')
        checks[role] = ['not '+k for k in ('ready','approved') if not asset[k]]
        if not missing and selected is None and not checks[role]:
            selected = dict(role=role, name=name.strip())
    tasks = [
        (-2,'owner','Rehearse available assets and record blockers'),
        (-1,'approver','Verify usage permission and version for each option'),
        (0,'owner','Review selected asset before any release' if selected else 'Hold and resolve blockers'),
        (1,'owner','Record the decision, outcomes and remaining work')
    ]
    return dict(status='review' if selected else 'hold', selected=selected,
                missingRoles=missing, assetIssues=checks,
                checklist=[dict(date=str(launch+timedelta(days=n)), role=role,
                                person=people.get(role), task=task) for n,role,task in tasks])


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
