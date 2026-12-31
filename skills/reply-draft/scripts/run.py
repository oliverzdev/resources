"""Compose a local draft from trusted customer-facing text only."""
import re


def snippet(value):
    if not isinstance(value,str) or not value.strip() or len(value.splitlines())!=1:
        raise ValueError('Use a nonempty single line for each snippet')
    return value.strip()


def run(data):
    if set(data)-{'topics','approved','clarify'}:
        raise ValueError('Use the sample fields only')
    topics=data['topics']
    approved=data['approved']
    clarify=data.get('clarify',{})
    if not isinstance(topics,list) or not topics or not all(
        isinstance(key,str) and re.fullmatch('[a-z][a-z0-9-]{0,60}',key) for key in topics
    ):
        raise ValueError('Use short lowercase topic keys')
    if not isinstance(approved,dict) or not isinstance(clarify,dict):
        raise ValueError('Use objects keyed by topic')
    if (set(approved)|set(clarify))-set(topics) or set(approved)&set(clarify):
        raise ValueError('Use one response type per requested topic only')
    answers=[]
    questions=[]
    pending=[]
    sources={}
    for key in dict.fromkeys(topics):
        if key in approved:
            row=approved[key]
            if not isinstance(row,dict) or set(row)!={'text','source'}:
                raise ValueError('Approved text requires a source')
            sources[key]=snippet(row['source'])
            answers.append(snippet(row['text']))
        else:
            pending.append(key)
            if key in clarify:
                question=snippet(clarify[key])
                if not question.endswith(('?', '？')):
                    raise ValueError('Clarifications must be questions')
                questions.append(question)
    draft=' '.join(dict.fromkeys(answers+questions))
    return {'draft':draft or None,'internal':{'sources':sources,'unresolved':pending},'humanReviewRequired':True}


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
