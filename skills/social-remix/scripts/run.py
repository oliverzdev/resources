"""Create text and vertical drafts from one supplied, qualified excerpt."""
from urllib.parse import urlsplit


def clean(value):
    if not isinstance(value,str) or not value.strip():
        raise ValueError('Use nonempty strings')
    return ' '.join(value.split())


def run(data):
    article,point,caveat,opening=[clean(data[k]) for k in ('article','point','caveat','opening')]
    if point not in article or caveat not in article:
        raise ValueError('Use exact excerpts for point and caveat')
    if len({t.casefold() for t in (opening,point,caveat)})!=3:
        raise ValueError('Use distinct opening, point and caveat')
    post=point+' '+caveat
    if 'url' in data:
        link=clean(data['url'])
        parsed=urlsplit(link)
        if parsed.scheme!='https' or not parsed.hostname or parsed.username is not None or ' ' in link:
            raise ValueError('Supply a public HTTPS URL or omit it')
        post+='\n'+link
    shots,pace=data['shots'],data['wpm']
    if not isinstance(shots,list) or len(shots)!=3 or type(pace)!=int or not 40<=pace<=400:
        raise ValueError('Use three shots and an integer pace of 40 to 400')
    t=0
    timeline=[]
    for line,pair in zip((opening,point,caveat),shots):
        if not isinstance(pair,list) or len(pair)!=2 or type(pair[1])!=int or not 1<=pair[1]<=600:
            raise ValueError('Use [visual, whole seconds]')
        length=pair[1]
        timeline.append(dict(start=t,end=t+length,visual=clean(pair[0]),voice=line,
                             overBudget=len(line.split())*60>length*pace))
        t+=length
    return dict(post=post,shots=timeline,seconds=t)


def render(report):
    lines=['TEXT POST',report['post'],'','VERTICAL DRAFT']
    for shot in report['shots']:
        warning=' [check pace]' if shot['overBudget'] else ''
        lines.extend([f"{shot['start']}–{shot['end']}s  {shot['visual']}{warning}",shot['voice'],''])
    return '\n'.join(lines)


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
    outputs=cli.add_mutually_exclusive_group()
    outputs.add_argument('-o','--output',type=Path)
    outputs.add_argument('--text',type=Path)
    args = cli.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding='utf-8-sig'), object_pairs_hook=unique)
        if not isinstance(data, dict) or not data:
            raise ValueError('Use an object like sample.json')
        report=run(data)
        if args.text:
            args.output=args.text
            if args.output.suffix.lower()!='.txt':
                cli.error('Use .txt for drafts')
            result=render(report)
        else:
            result=json.dumps(report,indent=2,ensure_ascii=False)
        if args.output:
            with args.output.open('x', encoding='utf-8') as output:
                print(result, file=output)
        else:
            print(result)
    except (ValueError, OSError, OverflowError, TypeError, KeyError) as exc:
        cli.error(str(exc))
