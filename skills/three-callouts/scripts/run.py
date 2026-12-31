"""Create an editable ASS track or a local portrait video preview."""
import re
from decimal import Decimal


def ticks(n):
    if type(n) not in (int,float) or not 0<=n<36000:
        raise ValueError('Use seconds below ten hours')
    value=Decimal(str(n))*100
    if value!=int(value):
        raise ValueError('Use at most two decimal places')
    return int(value)


def stamp(n):
    return f'{n//360000}:{n//6000%60:02}:{n//100%60:02}.{n%100:02}'


def run(data):
    labels=data['labels']
    bottom=data.get('bottom',480)
    color=data.get('color','D7FF3A')
    if type(bottom)!=int or not 320<=bottom<=960 or not re.fullmatch('[a-fA-F0-9]{6}',color):
        raise ValueError('Use a bottom margin of 320 to 960 pixels and six hex digits')
    if not isinstance(labels,list) or len(labels)!=3:
        raise ValueError('Supply exactly three cues')
    cues=[]
    last=0
    for row in labels:
        if not isinstance(row,list) or len(row)!=3:
            raise ValueError('Each cue needs start, end and text')
        a,b,text=row
        start,end=ticks(a),ticks(b)
        if start<last or end<=start:
            raise ValueError('Use ordered, non-overlapping ranges')
        if not isinstance(text,str) or not text.strip() or len(text)>18 or re.search(r'[{}<>\\]|[\x00-\x1f]',text):
            raise ValueError('Use 1–18 plain characters without markup')
        last=end
        cues.append(dict(start=a,end=b,text=text.strip()))
    return dict(cues=cues,bottom=bottom,color=color)


def ass(report):
    color=report['color']
    bgr=color[4:]+color[2:4]+color[:2]
    lines=['[Script Info]','ScriptType: v4.00+','PlayResX: 1080','PlayResY: 1920',
           'ScaledBorderAndShadow: yes','[V4+ Styles]',
           'Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding',
           f"Style: Default,Arial,64,&H00000000,&H00000000,&H00{bgr},&H00000000,-1,0,0,0,100,100,0,0,3,12,0,2,60,60,{report['bottom']},1",
           '[Events]','Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text']
    for cue in report['cues']:
        a,b=stamp(ticks(cue['start'])),stamp(ticks(cue['end']))
        lines.append(f"Dialogue: 0,{a},{b},Default,,0,0,0,,{cue['text']}")
    return '\n'.join(lines)


def preview(report):
    return """<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; media-src blob:">
<title>Three Callouts</title><style>
body{margin:16px;background:#faf9f5;font:16px system-ui;text-align:center}
input{max-width:100%}main{width:min(100%,38vh,420px);margin:12px auto;position:relative;container-type:inline-size}
video{width:100%;aspect-ratio:9/16;display:block;background:#222}
strong{position:absolute;left:50%;transform:translateX(-50%);font:700 6cqw Arial;max-width:88%;overflow-wrap:anywhere;padding:1cqw;color:black;pointer-events:none}
</style><label>Choose a portrait video <input type="file" accept="video/*"></label>
<main><video controls playsinline></video><strong hidden></strong></main>
<p role="status">Local preview only</p><script>
const config=""" + json.dumps(report) + """
const player=document.querySelector('video'), badge=document.querySelector('strong')
badge.style.bottom=(config.bottom/1920*100)+'%'
badge.style.background='#'+config.color
const track=player.addTextTrack('metadata','Callouts')
track.mode='hidden'
for(const c of config.cues)track.addCue(new VTTCue(c.start,c.end,c.text))
function show(){
 const cue=track.activeCues?.[0]
 badge.hidden=!cue
 badge.textContent=cue?.text || ''
}
track.oncuechange=show
player.onseeked=show
player.onloadedmetadata=()=>{
 document.querySelector('p').textContent=player.duration<config.cues[2].end?'Video ends before the final cue.':'Check placement and timing before export.'
}
document.querySelector('input').onchange=e=>{
 const f=e.target.files[0]
 if(!f)return
 if(player.src)URL.revokeObjectURL(player.src)
 badge.hidden=true
 player.src=URL.createObjectURL(f)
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
    outputs=cli.add_mutually_exclusive_group()
    outputs.add_argument('-o','--output',type=Path)
    outputs.add_argument('--preview',type=Path)
    outputs.add_argument('--ass',type=Path)
    args = cli.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding='utf-8-sig'), object_pairs_hook=unique)
        if not isinstance(data, dict) or not data:
            raise ValueError('Use an object like sample.json')
        report=run(data)
        if args.preview or args.ass:
            args.output=args.preview or args.ass
            if args.output.suffix.lower()!=('.html' if args.preview else '.ass'):
                cli.error('Use .html for previews and .ass for subtitle tracks')
            result=preview(report) if args.preview else ass(report)
        else:
            result=json.dumps(report,indent=2,ensure_ascii=False)
        if args.output:
            with args.output.open('x', encoding='utf-8') as output:
                print(result, file=output)
        else:
            print(result)
    except (ValueError, OSError, OverflowError, TypeError, KeyError) as exc:
        cli.error(str(exc))
