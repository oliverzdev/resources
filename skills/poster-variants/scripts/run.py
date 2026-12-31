"""Build editable SVG text layouts from reviewed, short, left-to-right copy."""
from html import escape
import re
import unicodedata

SIZES={'square':(1080,1080),'portrait':(1080,1920),'landscape':(1920,1080)}


def clean(value):
    if not isinstance(value,str) or not value.strip() or any(unicodedata.category(c).startswith('C') for c in value):
        raise ValueError('Use short plain text lines without controls')
    return value.strip()


def fit(lines,space,preferred):
    units=max(sum(1.1 if unicodedata.east_asian_width(c) in ('W','F') or c in 'WMwm@' else .71
                  for c in text) for text in lines)
    size=min(preferred,int(space/units))
    if size<34:
        raise ValueError('Shorten the text or split the headline into more lines')
    return size


def run(data):
    brand=clean(data['brand'])
    sizes,copy=data['sizes'],data['copy']
    if not isinstance(sizes,list) or not sizes or not all(k in SIZES for k in sizes) or len(set(sizes))!=len(sizes):
        raise ValueError('Choose unique sizes: square, portrait or landscape')
    if not isinstance(copy,dict) or not 1<=len(copy)<=30:
        raise ValueError('Supply 1 to 30 locales')
    plans=[]
    for locale,row in copy.items():
        if not re.fullmatch('[a-z]{2,3}(?:-[A-Z]{2})?',locale):
            raise ValueError('Use language codes like en or en-US')
        lines=row['lines']
        if not isinstance(lines,list) or not 1<=len(lines)<=3:
            raise ValueError('Supply one to three headline lines')
        lines=list(map(clean,lines))
        action=clean(row['action'])
        for key in sizes:
            w,h=SIZES[key]
            plans.append(dict(file=f'poster-{locale}-{key}.svg',locale=locale,width=w,height=h,
                              brand=brand,lines=lines,action=action,brandSize=fit([brand],w*.58,42),
                              headlineSize=fit(lines,w*.80,126 if w>h else 110),
                              actionSize=fit([action],w*.56,46)))
    return plans


def svg(plan):
    w,h=plan['width'],plan['height']
    x=w*.09
    size=plan['headlineSize']
    spacing=size*1.25
    first=h*.49-(len(plan['lines'])-1)*spacing/2
    elements=[f'<svg xmlns="http://www.w3.org/2000/svg" xml:lang="{plan["locale"]}" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
              f'<title>{escape(plan["brand"])}</title>',
              '<rect width="100%" height="100%" fill="#e1ff79"/>',
              f'<g transform="translate({w*.83} {h*.14}) rotate(12)" stroke="#161714" stroke-width="16">',
              ''.join(f'<path transform="rotate({angle})" d="M-65 0H65"/>' for angle in range(0,180,30)),
              '</g><g fill="#161714" font-family="Arial,sans-serif" font-weight="700">',
              f'<text x="{x}" y="{h*.16}" font-size="{plan["brandSize"]}">{escape(plan["brand"])}</text>']
    for i,line in enumerate(plan['lines']):
        elements.append(f'<text x="{x}" y="{first+i*spacing}" font-size="{size}">{escape(line)}</text>')
    elements.extend([f'<rect x="{x}" y="{h*.78-60}" width="{w*.64}" height="120" rx="60" fill="#161714"/>',
                     f'<text x="{x+w*.32}" y="{h*.78+plan["actionSize"]*.33}" font-size="{plan["actionSize"]}" text-anchor="middle" fill="#faf9f5">{escape(plan["action"])}</text>',
                     '</g></svg>'])
    return '\n'.join(elements)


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
    outputs.add_argument('--export',type=Path)
    args = cli.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding='utf-8-sig'), object_pairs_hook=unique)
        if not isinstance(data, dict) or not data:
            raise ValueError('Use an object like sample.json')
        plans=run(data)
        if args.export:
            args.export.mkdir()
            for plan in plans:
                with (args.export/plan['file']).open('x',encoding='utf8') as out:
                    print(svg(plan),file=out)
            raise SystemExit(0)
        result = json.dumps(plans, indent=2, ensure_ascii=False, allow_nan=False)
        if args.output:
            with args.output.open('x', encoding='utf-8') as output:
                print(result, file=output)
        else:
            print(result)
    except (ValueError, OSError, OverflowError, TypeError, KeyError) as exc:
        cli.error(str(exc))
