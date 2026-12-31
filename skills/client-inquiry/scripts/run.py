"""Review quoted requirements in a redacted video brief. No network or messaging."""
import argparse
import json
import re
from pathlib import Path

QUESTIONS = {
    'source': 'What footage will you provide?',
    'quantity': 'How many finished clips do you need?',
    'format': 'Which aspect ratio should each clip use?',
    'language': 'Do you need captions, and in which languages?',
    'deadline': 'What is the delivery date, time and time zone?',
    'rights': 'What permission do you have to edit and publish this footage for the intended use?'
}
UNCERTAIN = re.compile(r'\?|\b(?:not|no|pending|maybe|unknown|tbd|tbc|unclear|unconfirmed|tentative|unsure|unavailable|denied|awaiting|or)\b|n[’\x27]t\b', re.I)


def check(data):
    if not isinstance(data, dict) or set(data) - {'brief','quotes','review'}:
        raise ValueError('Use only brief, quotes and review as in sample.json')
    brief, quotes, review = data.get('brief'), data.get('quotes'), data.get('review', [])
    if not isinstance(brief, str) or not brief.strip() or not isinstance(quotes, dict):
        raise ValueError('Provide the brief text and a quotes object')
    if not isinstance(review, list) or not all(isinstance(k,str) and k in QUESTIONS for k in review):
        raise ValueError('review must list known field names')
    if set(quotes) - QUESTIONS.keys():
        raise ValueError('Unknown quote field. Check sample.json and the six field names.')
    evidence, missing, issues = {}, [], {}
    for key in QUESTIONS:
        values = quotes.get(key, [])
        if isinstance(values, str):
            values = [values]
        if not isinstance(values, list) or not all(isinstance(v,str) and v.strip() for v in values):
            raise ValueError(f'{key}: supply exact nonempty excerpts or omit this field')
        values = list(dict.fromkeys(v.strip() for v in values))
        if not values:
            missing.append(key)
            continue
        evidence[key] = [v for v in values if v in brief]
        reasons = []
        if len(evidence[key]) != len(values):
            reasons.append('unmatched excerpt')
        if len(values)>1:
            reasons.append('multiple statements')
        if key in review or any(UNCERTAIN.search(v) for v in values):
            reasons.append('check context')
        if reasons:
            issues[key] = reasons
    questions = [q for k,q in QUESTIONS.items() if k in missing or k in issues]
    draft = ('Thanks for the brief. Could you clarify the following?\n\n' +
             '\n'.join('- '+q for q in questions)) if questions else None
    return dict(excerpts=evidence, missing=missing, review=issues, draft=draft,
                humanReviewRequired=True)


def unique(pairs):
    result = {}
    for k,v in pairs:
        if k in result:
            raise ValueError(f'Duplicate key {k}. Use a list for multiple statements.')
        result[k] = v
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', nargs='?', type=Path, default=Path(__file__).resolve().parents[1]/'sample.json')
    parser.add_argument('-o','--output',type=Path)
    args = parser.parse_args()
    try:
        report = check(json.loads(args.input.read_text(encoding='utf-8-sig'), object_pairs_hook=unique))
        text = json.dumps(report, ensure_ascii=False, indent=2)
        if args.output:
            with args.output.open('x', encoding='utf-8') as out:
                print(text,file=out)
        else:
            print(text)
    except (ValueError,OSError) as exc:
        parser.error(str(exc))


if __name__ == '__main__':
    main()
