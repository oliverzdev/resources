"""Check supplied copy pairs and optionally render a local phone-size comparison."""
from html import escape
import re
import unicodedata


def words(value):
    return tuple(re.findall(r'[^\W_]+',unicodedata.normalize('NFKC',value).casefold()))


def run(data):
    rows=data.get('pairs')
    if not isinstance(rows,list) or not rows:
        raise ValueError('Supply pairs of title, overlay and crop note in the sample format')
    accepted=[]
    rejected=[]
    seen=set()
    for index,row in enumerate(rows,1):
        if not isinstance(row,list) or len(row)!=3 or not all(isinstance(v,str) and v.strip() for v in row):
            raise ValueError(f'Row {index}: supply three nonempty strings')
        title,overlay,focus=[' '.join(v.split()) for v in row]
        key=words(overlay)
        headline=words(title)
        reasons=[]
        if not key or not headline:
            reasons.append('missing words')
        if len(overlay.split())>4:
            reasons.append('over four words')
        if key in seen:
            reasons.append('duplicate overlay')
        if key and any(headline[i:i+len(key)]==key for i in range(len(headline))):
            reasons.append('repeats title')
        if reasons:
            rejected.append(dict(row=index,reasons=reasons))
        else:
            seen.add(key)
            accepted.append(dict(row=index,title=title,overlay=overlay,focus=focus))
    return dict(accepted=accepted,rejected=rejected)


def preview(report):
    cards=[]
    for item in report['accepted']:
        title,overlay,focus=[escape(item[key]) for key in ('title','overlay','focus')]
        cards.append(f'<article><div><strong>{overlay}</strong></div><h2>{title}</h2><p>{focus}</p><label>Text position <select><option value="end">Bottom</option><option value="center">Middle</option><option value="start">Top</option></select></label></article>')
    if not cards:
        raise ValueError('No valid pairs. Review the JSON report first.')
    return """<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; img-src blob:">
<title>Thumbnail comparison</title>
<style>
body{margin:4vw;background:#faf9f5;color:#191a17;font:16px system-ui}
main{display:flex;flex-wrap:wrap;gap:24px;margin-top:28px}
article{width:min(100%,320px);overflow-wrap:anywhere}
div{aspect-ratio:16/9;display:grid;align-content:end;overflow:hidden;border-radius:14px;background:linear-gradient(120deg,#292253,#9871e1);background-position:center;background-size:cover}
strong{width:fit-content;max-width:84%;padding:5px 10px;background:#daff46;line-height:1.05;font-size:27px;transform:rotate(-2deg);margin:12px 4%}
h2{font-size:18px;line-height:1.25;margin:12px 0 4px}p{margin:0 0 10px;color:#555}select{font:inherit;padding:4px}
input{max-width:100%}</style>
<h1>Compare at phone size</h1>
<label>Choose a local image <input type="file" accept="image/png,image/jpeg"></label>
<main>""" + ''.join(cards) + """</main>
<script>
for(const select of document.querySelectorAll('select')){
 select.onchange=()=>select.closest('article').querySelector('div').style.alignContent=select.value
}
let previous
document.querySelector('input').onchange = event => {
 const file=event.target.files[0]
 if (!file || !['image/png','image/jpeg'].includes(file.type)) return
 if(previous) URL.revokeObjectURL(previous)
 previous=URL.createObjectURL(file)
 for(const box of document.querySelectorAll('article div')) box.style.backgroundImage='url('+previous+')'
}
</script></html>"""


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
    destination = cli.add_mutually_exclusive_group()
    destination.add_argument('-o', '--output', type=Path)
    destination.add_argument('--preview', type=Path)
    args = cli.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding='utf-8-sig'), object_pairs_hook=unique)
        if not isinstance(data, dict) or not data:
            raise ValueError('Use an object like sample.json')
        report = run(data)
        if args.preview and args.preview.suffix.lower() != '.html':
            cli.error('Choose a new .html file')
        result = preview(report) if args.preview else json.dumps(report, indent=2, ensure_ascii=False)
        args.output = args.preview or args.output
        if args.output:
            with args.output.open('x', encoding='utf-8') as output:
                print(result, file=output)
        else:
            print(result)
    except (ValueError, OSError, OverflowError, TypeError, KeyError) as exc:
        cli.error(str(exc))
