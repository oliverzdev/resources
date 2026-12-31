"""Trace short quotations to supplied text without fetching or verifying external sources."""
from datetime import date


def nonempty(s):
    return isinstance(s,str) and bool(s.strip())


def run(data):
    if not isinstance(data['sources'],list) or not isinstance(data['claims'],list) or not data['claims']:
        raise ValueError('Provide source and claim lists with at least one claim')
    sources = {}
    for s in data['sources']:
        if not isinstance(s,dict) or not nonempty(s['id']) or s['id'] in sources:
            raise ValueError('Use a unique ID for each source')
        if s['kind'] not in ('document','measurement','anecdote'):
            raise ValueError('Use document, measurement or anecdote')
        if s.get('date') is not None and date.fromisoformat(s['date']).isoformat()!=s['date']:
            raise ValueError('Use YYYY-MM-DD or null')
        if s.get('text') is not None and not isinstance(s['text'],str):
            raise ValueError('Text must be a string or null')
        sources[s['id']]=s
    result=dict(traceable=[],review=[])
    for c in data['claims']:
        if not isinstance(c,dict) or not nonempty(c['claim']) or not nonempty(c['source']):
            raise ValueError('Each claim needs wording and a source reference')
        quote=c.get('quote')
        source=sources.get(c['source'],{})
        text=source.get('text')
        warnings=[]
        line=None
        if not nonempty(text):
            warnings.append('source unavailable')
        elif not nonempty(quote):
            warnings.append('missing quotation')
        else:
            pos=text.find(quote)
            if pos<0:
                warnings.append('quote not found')
            elif text.find(quote,pos+1)>=0:
                warnings.append('ambiguous quote')
            else:
                line=len(text[:pos].split('\n'))
        if not source.get('date'):
            warnings.append('date missing')
        if source.get('kind')=='anecdote':
            warnings.append('anecdotal')
        if c.get('challenge'):
            warnings.append('check counterevidence')
        record=dict(claim=c['claim'],source=c['source'],date=source.get('date'),kind=source.get('kind'),
                    quote=quote,line=line,challenge=c.get('challenge'),warnings=warnings)
        result['review' if warnings else 'traceable'].append(record)
    return result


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
