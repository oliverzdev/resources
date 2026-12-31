"""Create chart slides and speaker notes from comparable count windows."""
from datetime import date
from html import escape


def window(row):
    if not isinstance(row,list) or len(row)!=2:
        raise ValueError('Use two dates per period')
    a,b=map(date.fromisoformat,row)
    if b<a:
        raise ValueError('Check the order of the dates')
    return a,b


def run(data):
    a,b=window(data['before'])
    c,d=window(data['after'])
    if c<=b or b-a!=d-c:
        raise ValueError('Use non-overlapping windows of equal length')
    wpm=data['wpm']
    if type(wpm)!=int or not 40<=wpm<=400 or not isinstance(data['metrics'],list) or not data['metrics']:
        raise ValueError('Supply metrics and a measured speaking pace')
    slides=[]
    elapsed=0
    seen=set()
    for row in data['metrics']:
        if not isinstance(row,list) or len(row)!=5:
            raise ValueError('Use five values per metric')
        name,old,new,source,limit=row
        if not all(isinstance(t,str) and t.strip() for t in (name,source,limit)):
            raise ValueError('Provide a label, source and limitation')
        if name.strip().casefold() in seen:
            raise ValueError('Use distinct labels')
        seen.add(name.strip().casefold())
        if any(type(x)!=int or not 0<=x<10**12 for x in (old,new)):
            raise ValueError('Use nonnegative whole counts')
        diff=new-old
        pct=round(diff*100/old,2) if old else None
        if not old:
            comparison='The baseline was zero, so relative change is undefined.'
        elif diff==0:
            comparison='The count was unchanged.'
        else:
            comparison=f"That is {'up' if diff>0 else 'down'} {abs(pct):g} percent." if pct else 'The change was below 0.005 percent.'
        script=f'{name} went from {old} to {new}. {comparison} {limit}'
        end=elapsed+round(60*len(script.split())/wpm,2)
        slides.append(dict(name=name,previous=old,current=new,delta=diff,changePercent=pct,
                           source=source,narration=script,start=round(elapsed,2),end=round(end,2)))
        elapsed=end
    return dict(before=f'{a} to {b}',after=f'{c} to {d}',slides=slides)


def preview(report):
    cards=[]
    for i,row in enumerate(report['slides']):
        maximum=max(row['previous'],row['current'],1)
        bars=[]
        for period,key in [('before','previous'),('after','current')]:
            bars.append(f'<div>{report[period]} <b>{row[key]}</b></div><meter min="0" max="{maximum}" value="{row[key]}"></meter>')
        cards.append(f"""<article {'hidden' if i else ''}>
<small>SLIDE {i+1} · {row['start']}–{row['end']}s estimated</small>
<h1>{escape(row['name'])} ({row['delta']:+d})</h1>
{''.join(bars)}<p>{escape(row['narration'])}</p><small>Source: {escape(row['source'])}</small></article>""")
    return """<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'">
<title>Report slides</title>
<style>
body{margin:5vw auto;width:min(90%,720px);font:18px/1.5 system-ui;background:#faf9f5;color:#161714}
article{padding:6%;background:#e1ff79;border-radius:22px;overflow-wrap:anywhere}
h1{font-size:clamp(30px,5vw,52px);letter-spacing:-.045em;line-height:1.04}
div{font-size:14px} b{float:right}meter{width:100%;height:30px;margin-bottom:14px}
nav{display:flex;gap:8px;flex-wrap:wrap;margin-top:18px}
button{padding:12px 18px;border-radius:24px;background:#161714;color:white;font-size:15px;cursor:pointer}
button:disabled{opacity:.45}small{font:13px monospace}
</style><main>""" + ''.join(cards) + """</main>
<nav><button id="back">Previous</button><button id="next">Next</button><button id="read">Read aloud</button><button id="stop">Stop</button></nav>
<p role="status"></p>
<script>
const cards=Array.from(document.querySelectorAll('article')),speech=window.speechSynthesis
const byId=id=>document.getElementById(id), statusLine=document.querySelector('[role=status]')
let index=0
function show(i){
 speech?.cancel()
 index=i
 cards.forEach((card,n)=>card.hidden=n!==i)
 byId('back').disabled=i===0
 byId('next').disabled=i===cards.length-1
 statusLine.textContent=''
}
byId('back').onclick=()=>show(index-1)
byId('next').onclick=()=>show(index+1)
byId('stop').onclick=()=>speech?.cancel()
byId('read').onclick=()=>{
 const voice=speech?.getVoices().find(v=>v.localService && /^en/i.test(v.lang))
 if(!voice){statusLine.textContent='No local English voice available. Use the transcript above.';return}
 speech.cancel()
 const line=new SpeechSynthesisUtterance(cards[index].querySelector('p').textContent)
 line.voice=voice
 line.onerror=()=>{statusLine.textContent='Speech stopped. Use the transcript above.'}
 speech.speak(line)
}
show(0)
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
    outputs=cli.add_mutually_exclusive_group()
    outputs.add_argument('-o','--output',type=Path)
    outputs.add_argument('--preview',type=Path)
    outputs.add_argument('--narrate',type=Path,help='On macOS, write one AIFF recording per slide using the default system voice')
    args = cli.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding='utf-8-sig'), object_pairs_hook=unique)
        if not isinstance(data, dict) or not data:
            raise ValueError('Use an object like sample.json')
        report=run(data)
        if args.narrate:
            import sys
            import subprocess
            if sys.platform!='darwin':
                cli.error('AIFF export needs macOS say. Use the HTML preview on other systems.')
            if any('[[' in row['narration'] for row in report['slides']):
                cli.error('Remove speech control sequences from the input')
            args.narrate.mkdir()
            for index,row in enumerate(report['slides'],1):
                target=args.narrate/f'slide-{index:02}.aiff'
                proc=subprocess.run(['/usr/bin/say','-r',str(data['wpm']),'-o',target],
                                    input=row['narration'],text=True)
                if proc.returncode or not target.is_file() or target.stat().st_size<=4096:
                    cli.error('No usable speech output. Verify the local macOS voice and use a fresh folder.')
            raise SystemExit(0)
        if args.preview:
            args.output=args.preview
            if args.output.suffix.lower()!='.html':
                cli.error('Use .html for previews')
            result=preview(report)
        else:
            result=json.dumps(report,indent=2,ensure_ascii=False)
        if args.output:
            with args.output.open('x', encoding='utf-8') as output:
                print(result, file=output)
        else:
            print(result)
    except (ValueError, OSError, OverflowError, TypeError, KeyError) as exc:
        cli.error(str(exc))
