"""Draw a three-beat paper ticket animation with a local timeline."""
from html import escape


def validate(value,limit):
    if not isinstance(value,str) or not value.strip() or len(value)>limit:
        raise ValueError(f'Use nonempty text up to {limit} characters')
    return value.strip()


def run(data):
    labels,seconds,beats=data['tickets'],data['seconds'],data['beats']
    if not isinstance(labels,list) or not 2<=len(labels)<=6:
        raise ValueError('Use two to six tickets')
    labels=[validate(v,3) for v in labels]
    if len(set(labels))!=len(labels):
        raise ValueError('Use unique ticket labels')
    if type(seconds) not in (float,int) or not 3<=seconds<=90:
        raise ValueError('Use 3–90 seconds')
    if not isinstance(beats,list) or len(beats)!=3:
        raise ValueError('Use exactly three captions')
    timeline=[dict(start=round(i*seconds/3,4),end=round((i+1)*seconds/3,4),
                   caption=validate(v,100)) for i,v in enumerate(beats)]
    return dict(title=validate(data['title'],60),tickets=labels,seconds=seconds,timeline=timeline)


def preview(report):
    colors=['#ff9366','#dafe68','#bfaaff','#8de4e0','#ffca72','#ffa2cc']
    cards=[]
    for i,label in enumerate(report['tickets']):
        cards.append(f"""<g class="ticket">
        <path d="M-55 -86 H55 Q68 -86 68 -73 V30 a10 10 0 0 0 0 20 V73 Q68 86 55 86 H-55 Q-68 86 -68 73 V50 a10 10 0 0 0 0 -20 V-73 Q-68 -86 -55 -86Z" fill="{colors[i]}" stroke="#222" stroke-width="3"/>
        <path d="M-52 40H52" stroke="#222" stroke-dasharray="5 5" stroke-width="2"/>
        <text y="-54" font-size="13" letter-spacing="3">TICKET</text>
        <text y="14" font-size="48" font-weight="bold">{escape(label)}</text>
        <path d="M-38 62H38" stroke="#222" stroke-width="16" stroke-dasharray="2 4 5 2 1 3"/>
        </g>""")
    captions=''.join('<span hidden>'+escape(row['caption'])+'</span>' for row in report['timeline'])
    return """<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'">
<title>Paper queue</title><style>
*{box-sizing:border-box}body{background:#faf9f5;color:#161714;font:16px system-ui;margin:0}
main{max-width:920px;margin:5vh auto;padding:4vw;overflow-wrap:anywhere}
h1{font:600 clamp(32px,6vw,68px)/1 Georgia;letter-spacing:-.05em}
svg{display:block;background:radial-gradient(#3c4038 1px,transparent 1px) 0 0/14px 14px,#1c201d;border-radius:22px;width:100%}
.ticket{filter:drop-shadow(0 8px 0 #0005);font-family:monospace}
p{font-size:clamp(19px,3vw,28px);min-height:2.6em}
section{display:flex;align-items:center;gap:14px}
input{min-width:0;flex:1;accent-color:#171715}button{background:#171715;color:white;border:none;border-radius:30px;min-width:88px;height:44px;font:bold 15px system-ui;cursor:pointer}
output{font:14px monospace;min-width:54px}
</style><main><h1>""" + escape(report['title']) + """</h1>
<svg viewBox="0 0 1024 520" text-anchor="middle" role="img" aria-label="Tickets line up and the first exits before the others advance">
<path d="M50 405H974" stroke="#93958b" stroke-dasharray="7 7"/>
""" + ''.join(cards) + '</svg><p aria-live="polite">'+captions+"""</p>
<section><button>Play</button><input aria-label="Seconds" type="range" min="0" step="any" value="0" max=""" + '"' + str(report['seconds']) + '"' + """><output></output></section></main>
<script>
const tickets=[...document.querySelectorAll('.ticket')], captions=document.querySelectorAll('p span')
const slider=document.querySelector('input'), button=document.querySelector('button'), duration=Number(slider.max)
const gap=Math.min(202,950/tickets.length), first=512-gap*(tickets.length-1)/2
let frame=0, origin=0
function ease(t){ t=Math.min(1,Math.max(0,t)); return t*t*(3-2*t) }
function show(t){
 const u=t*3/duration
 slider.value=t
 document.querySelector('output').textContent=t.toFixed(2)+'s'
 captions.forEach((el,i)=>el.hidden=i!==Math.min(2,Math.floor(u)))
 tickets.forEach((el,i)=>{
   const arrive=ease((u-i*.07)/.55), exit=i===0?ease(u-1):0
   const x=first+i*gap+(1-arrive)*30-gap*ease(u-2)
   const y=270-exit*450-20*Math.sin(Math.PI*arrive)
   el.setAttribute('transform','translate('+x+' '+y+') rotate('+((i%2?2:-2)-exit*24)+')')
 })
}
function stop(){cancelAnimationFrame(frame);frame=0;button.textContent=Number(slider.value)>=duration?'Replay':'Play'}
function tick(now){
 const t=Math.min(duration,Math.max(0,(now-origin)/1000))
 show(t)
 if(t>=duration)stop();else frame=requestAnimationFrame(tick)
}
slider.oninput=()=>{show(Number(slider.value));stop()}
button.onclick=()=>{
 if(frame){stop();return}
 if(Number(slider.value)>=duration)show(0)
 origin=performance.now()-Number(slider.value)*1000
 button.textContent='Pause'
 frame=requestAnimationFrame(tick)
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
    args = cli.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding='utf-8-sig'), object_pairs_hook=unique)
        if not isinstance(data, dict) or not data:
            raise ValueError('Use an object like sample.json')
        report=run(data)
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
