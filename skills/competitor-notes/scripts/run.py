"""Compare recurring offers in their original currencies without estimating missing charges."""
from datetime import date
from decimal import Decimal, ROUND_HALF_UP
import re


def amount(value):
    if value is None:
        return None
    if not isinstance(value,str) or not re.fullmatch(r'[0-9]{1,12}(?:\.[0-9]{1,6})?',value):
        raise ValueError('Amounts need decimal strings or null')
    return Decimal(value)


def run(data):
    task,offers=data['task'],data['offers']
    if not isinstance(task,str) or not task.strip() or not isinstance(offers,list) or len(offers)<2:
        raise ValueError('Specify a task and two or more offers')
    names=set()
    rows=[]
    for offer in offers:
        if not isinstance(offer,dict) or set(offer)!={'name','currency','months','base','extras','source','captured'}:
            raise ValueError('Match the offer fields in sample.json')
        name,months=offer['name'],offer['months']
        if not all(isinstance(offer[k],str) and offer[k].strip() for k in ('name','source')):
            raise ValueError('Provide the plan name and its source')
        if name.strip().casefold() in names:
            raise ValueError('Use distinct plan names')
        names.add(name.strip().casefold())
        if type(months)!=int or not 1<=months<=120:
            raise ValueError('Use a period of one to 120 months')
        if not re.fullmatch('[A-Z]{3}',offer['currency']):
            raise ValueError('Use a three-letter currency code')
        if date.fromisoformat(offer['captured']).isoformat()!=offer['captured']:
            raise ValueError('Use YYYY-MM-DD')
        base,extras=amount(offer['base']),amount(offer['extras'])
        missing=[k for k in ('base','extras') if offer[k] is None]
        total,monthly=None,None
        if not missing:
            total=base+extras
            monthly=str((total/months).quantize(Decimal('0.01'),rounding=ROUND_HALF_UP))
        rows.append(dict(**offer,termTotal=str(total) if total is not None else None,
                         monthlyEquivalent=monthly,verify=missing))
    return dict(task=task,offers=rows,mixedCurrencies=len({r['currency'] for r in rows})>1,
                mixedTerms=len({r['months'] for r in rows})>1)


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
