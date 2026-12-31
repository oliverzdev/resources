"""Choose complete tagged exchanges and render a separate portrait preview."""
import math
import subprocess


def valid(t):
    return type(t) in (float,int) and 0<=t<=86400 and math.isfinite(t)


def run(data):
    limit,rows=data['maxSeconds'],data['segments']
    if not valid(limit) or not limit or not isinstance(rows,list) or not rows:
        raise ValueError('Supply timed segments and a positive maxSeconds')
    last=0
    chosen=[]
    rejected=[]
    active=None
    answered=False

    def finish():
        if not active:
            return
        duration=round(active['end']-active['start'],6)
        if not answered or duration>limit:
            rejected.append(dict(start=active['start'],reason='over limit' if answered else 'no answer'))
        else:
            chosen.append(dict(**active,seconds=duration,pick=len(chosen)+1))

    for row in rows:
        if not isinstance(row,list) or len(row)!=4:
            raise ValueError('Use [start, end, tag, text] rows')
        a,b,tag,text=row
        if not valid(a) or not valid(b) or a<last or b-a<0.001:
            raise ValueError('Use ordered, non-overlapping seconds within one day')
        if not isinstance(text,str) or not text.strip():
            raise ValueError('Each row needs transcript text')
        last=b
        if tag in ('break','question'):
            finish()
            active=dict(start=a,end=b,opening=text) if tag=='question' else None
            answered=False
        elif tag in ('detail','answer','qualifier'):
            if not active or (tag=='qualifier' and not answered):
                raise ValueError('Check the question, answer and qualifier order')
            active['end']=b
            answered=answered or tag=='answer'
        else:
            raise ValueError('Unknown segment tag')
    finish()
    return dict(candidates=chosen,skipped=rejected)


def render(args,report):
    if not args.video or not args.pick or args.pick<1 or args.pick>len(report['candidates']):
        raise ValueError('Provide a video and valid one-based pick number')
    source=args.video.resolve(strict=True)
    dest=args.preview.absolute()
    if source.suffix.lower()!='.mp4' or dest.suffix.lower()!='.mp4' or dest.exists() or dest.is_symlink():
        raise ValueError('Use an existing MP4 source and a new MP4 destination')
    cut=report['candidates'][args.pick-1]
    probe=subprocess.run(['ffprobe','-v','error','-show_entries','stream=codec_type,duration','-of','json',source],
                         check=True,capture_output=True,text=True)
    streams=json.loads(probe.stdout)['streams']
    for kind in ('audio','video'):
        stream=next((s for s in streams if s['codec_type']==kind),None)
        if not stream or float(stream.get('duration',0))+0.001<cut['end']:
            raise ValueError('Missing or too short '+kind+' stream')
    fit=('increase,crop=540:960' if args.crop else 'decrease,pad=540:960:(ow-iw)/2:(oh-ih)/2')
    subprocess.run(['ffmpeg','-nostdin','-v','error','-n','-ss',str(cut['start']),'-i',source,
                    '-t',str(cut['seconds']),'-map','0:v:0','-map','0:a:0',
                    '-vf','scale=540:960:force_original_aspect_ratio='+fit+',setsar=1',
                    '-pix_fmt','yuv420p','-c:v','mpeg4','-q:v','3','-c:a','aac',dest],check=True)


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
    cli.add_argument('--video',type=Path)
    cli.add_argument('--preview',type=Path)
    cli.add_argument('--pick',type=int)
    cli.add_argument('--crop',action='store_true')
    args = cli.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding='utf-8-sig'), object_pairs_hook=unique)
        if not isinstance(data, dict) or not data:
            raise ValueError('Use an object like sample.json')
        report = run(data)
        if args.preview:
            if args.output:
                cli.error('Render separately from the JSON output')
            render(args,report)
        elif args.video or args.pick is not None or args.crop:
            cli.error('Specify --preview for rendering')
        result = json.dumps(report, indent=2, ensure_ascii=False, allow_nan=False)
        if args.output:
            with args.output.open('x', encoding='utf-8') as output:
                print(result, file=output)
        else:
            print(result)
    except (ValueError, OSError, OverflowError, subprocess.CalledProcessError, TypeError, KeyError) as exc:
        cli.error(str(exc))
