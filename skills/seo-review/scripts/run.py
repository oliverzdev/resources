"""Review static HTML supplied by the user. No network access."""
from html.parser import HTMLParser
from urllib.parse import urljoin, urlsplit
import re


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.values = {'title':[], 'h1':[], 'p':[]}
        self.open = {}
        self.canonical = []
        self.robots = []
        self.base = None
        self.template = 0
        self.skip = False

    def handle_starttag(self, tag, attrs):
        if tag in ('script','style'):
            self.skip=True
        if tag=='template':
            self.template+=1
        if self.template:
            return
        fields = {k:v or '' for k,v in attrs}
        if tag=='base' and 'href' in fields and self.base is None:
            self.base=fields['href']
        if tag=='link' and 'canonical' in fields.get('rel','').lower().split():
            self.canonical.append(fields.get('href','').strip())
        if tag=='meta' and fields.get('name','').lower() in ('robots','googlebot'):
            self.robots.append(fields.get('content',''))
        if tag in self.values:
            self.open[tag]=[]
            self.values[tag].append(self.open[tag])

    def handle_endtag(self, tag):
        if tag in ('script','style'):
            self.skip=False
        if tag=='template':
            self.template=max(0,self.template-1)
        elif not self.template:
            self.open.pop(tag,None)

    def handle_data(self, text):
        if not self.template and not self.skip:
            for parts in self.open.values():
                parts.append(text)

    def get(self, tag):
        return [' '.join(''.join(parts).split()) for parts in self.values[tag]]


def run(data):
    url,query,html=data['url'],data['query'],data['html']
    if not all(isinstance(v,str) and v.strip() for v in (url,query,html)):
        raise ValueError('Provide a final URL, a phrase and HTML')
    parts=urlsplit(url)
    if parts.scheme not in ('http','https') or not parts.hostname or parts.username or parts.fragment:
        raise ValueError('Use an absolute public URL without credentials or a fragment')
    status,header=data.get('status'),data.get('xRobotsTag')
    if status is not None and (type(status)!=int or not 100<=status<=599):
        raise ValueError('Use an HTTP status number or null')
    if header is not None and not isinstance(header,str):
        raise ValueError('Use a header string or null')
    p=Page()
    p.feed(html)
    p.close()
    base=urljoin(url,p.base or '')
    canon=[urljoin(base,x) if x else None for x in p.canonical]
    review=[]
    if status is not None and status!=200:
        review.append('Check final HTTP status')
    if any(re.search(r'\b(noindex|none)\b',s,re.I) for s in p.robots+[header or '']):
        review.append('Check indexing directive and crawler scope')
    if len(canon)!=1 or not canon[0]:
        review.append('Expected one nonempty canonical')
    elif canon[0]!=url:
        review.append('Check canonical destination')
    for tag in ('title','h1'):
        values=p.get(tag)
        if len(values)!=1 or not values[0]:
            review.append('Check '+tag+' count and text')
    opening=next((v for v in p.get('p') if v),None)
    phrase=' '.join(query.casefold().split())
    return dict(url=url,status=status,xRobotsTag=header,robots=p.robots,canonical=canon,
                title=p.get('title'),h1=p.get('h1'),opening=opening,review=review,
                literalMatch={tag:any(phrase in x.casefold() for x in p.get(tag)) for tag in ('title','h1')},
                indexStatus='unknown')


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
    cli.add_argument('--html',type=Path)
    args = cli.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding='utf-8-sig'), object_pairs_hook=unique)
        if not isinstance(data, dict) or not data:
            raise ValueError('Use an object like sample.json')
        if args.html:
            data['html']=args.html.read_text(encoding='utf-8-sig')
        result = json.dumps(run(data), indent=2, ensure_ascii=False, allow_nan=False)
        if args.output:
            with args.output.open('x', encoding='utf-8') as output:
                print(result, file=output)
        else:
            print(result)
    except (ValueError, OSError, OverflowError, TypeError, KeyError) as exc:
        cli.error(str(exc))
