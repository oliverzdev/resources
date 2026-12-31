"""Draft three English openings and compare estimated reading times."""
from fractions import Fraction


def run(data):
    fields={}
    for key in ('problem','action','result','before','after'):
        text=data[key]
        if not isinstance(text,str) or not text.strip().rstrip('.!?'):
            raise ValueError('Provide the observed problem, fix, result and two shot descriptions')
        fields[key]=' '.join(text.split()).rstrip('.!?')
    for key in ('wpm','budget','proof','duration'):
        value=data[key]
        if type(value) not in (int,float) or not .01<=value<=86400:
            raise ValueError('Use positive seconds and words per minute')
    if not 40<=data['wpm']<=400 or not data['budget']<=data['proof']<data['duration']:
        raise ValueError('Use a realistic pace and put proof after the opening but before the end')
    ideas=[('question',f"Can you spot the mistake? {fields['problem']}.",'before'),
           ('result',f"{fields['result']}.",'after'),
           ('mistake',f"{fields['problem']}. {fields['action']}.",'before')]
    options=[]
    for angle,line,frame in ideas:
        words=len(line.split())
        seconds=Fraction(60*words)/Fraction(str(data['wpm']))
        options.append(dict(angle=angle,line=line,firstFrame=fields[frame],wordCount=words,
                            estimatedSeconds=round(float(seconds),3),
                            needsShortening=seconds>Fraction(str(data['budget']))))
    return dict(openings=options,proofSecond=data['proof'],show=fields['after'],explain=fields['action'])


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
