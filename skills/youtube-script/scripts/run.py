"""Build a source-linked demonstration script with separate spoken and screen tracks."""


def text(value):
    if not isinstance(value,str) or not value.strip():
        raise ValueError('Each script field needs text')
    return ' '.join(value.split())


def run(data):
    notes=data['notes']
    if not isinstance(notes,dict) or not notes:
        raise ValueError('Provide a note map')
    pace=data['wpm']
    if type(pace)!=int or not 40<=pace<=400:
        raise ValueError('Use a speaking pace of 40 to 400 words per minute')
    audience=text(data['audience'])
    opening=text(data['question'])
    if not opening.endswith(('?', '？')):
        raise ValueError('Start with a question')
    rows=[dict(beat='open',say=opening,show='Show the starting state.')]
    evidence=[]
    for name in ('demo','failure','repair'):
        entry=data[name]
        if not isinstance(entry,list) or len(entry)!=4:
            raise ValueError('Provide [source ID, excerpt, voice, visual] per middle beat')
        key,quote,voice,visual=map(text,entry)
        if key not in notes or quote not in text(notes[key]):
            raise ValueError('Check the source excerpt for '+name)
        evidence.append(dict(beat=name,source=key,excerpt=quote))
        rows.append(dict(beat=name,say=voice,show=visual))
    rows.append(dict(beat='practice',say=text(data['exercise']),show='Hold on the exercise.'))
    words=sum(len(row['say'].split()) for row in rows)
    return dict(audience=audience,script=rows,spokenWords=words,
                estimatedSeconds=round(words*60/pace,2),evidence=evidence)


def render(report):
    return 'SPOKEN\tON SCREEN\n'+'\n'.join(row['say']+'\t'+row['show'] for row in report['script'])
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
