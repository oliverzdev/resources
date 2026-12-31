"""Build a 30 fps shot list and optionally assemble a still-image preview."""
from decimal import Decimal, ROUND_HALF_UP
import re
import subprocess


def seconds(x):
    if type(x) not in (float,int) or not 0<x<=3600:
        raise ValueError('Use durations greater than zero up to one hour')
    return Decimal(str(x))


def image(name):
    if not isinstance(name,str) or not re.fullmatch(r'[a-z0-9_-]+\.(?:png|jpe?g)',name,re.I|re.ASCII):
        raise ValueError('Use a simple PNG or JPEG basename')
    return name


def run(data):
    target=seconds(data['seconds'])
    if not isinstance(data['assets'],list) or not isinstance(data['shots'],list) or not 1<=len(data['shots'])<=60:
        raise ValueError('Use an asset list and 1 to 60 shots')
    assets={image(x) for x in data['assets']}
    elapsed=Decimal(0)
    frame=0
    board=[]
    for row in data['shots']:
        if not isinstance(row,list) or len(row)!=3 or not isinstance(row[0],str) or not row[0].strip():
            raise ValueError('Use [spoken line, filename, seconds]')
        text,name,duration=row
        elapsed+=seconds(duration)
        end=int((elapsed*30).to_integral_value(rounding=ROUND_HALF_UP))
        if end<=frame:
            raise ValueError('Each shot needs at least one frame')
        board.append(dict(startFrame=frame,endExclusive=end,line=text,image=image(name),missing=name not in assets))
        frame=end
    if abs(elapsed-target)>Decimal('0.000001'):
        raise ValueError('Shot lengths do not match the target')
    return dict(fps=30,frames=frame,shots=board)


def render(args,report):
    if not args.images or args.preview.suffix.lower()!='.mp4' or args.preview.exists() or args.preview.is_symlink():
        raise ValueError('Provide --images and a new MP4 destination')
    base=args.images.resolve(strict=True)
    cmd=['ffmpeg','-nostdin','-v','error','-n']
    graph=[]
    shots=report['shots']
    for i,shot in enumerate(shots):
        path=base/shot['image']
        if shot['missing'] or path.is_symlink() or not path.is_file():
            raise ValueError('Check asset list and local file: '+shot['image'])
        cmd.extend(['-loop','1','-framerate','30','-i',path])
        frames=shot['endExclusive']-shot['startFrame']
        graph.append(f'[{i}:v]trim=end_frame={frames},setpts=PTS-STARTPTS,scale=960:540:force_original_aspect_ratio=decrease,pad=960:540:(ow-iw)/2:(oh-ih)/2,setsar=1,format=yuv420p[s{i}]')
    if args.voice:
        voice=args.voice.resolve(strict=True)
        if voice.suffix.lower()!='.wav' or not voice.is_file():
            raise ValueError('Supply a local WAV recording')
        duration=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',voice]))
        if abs(duration-report['frames']/30)>0.05:
            raise ValueError('Voice duration differs by over 50 ms')
        cmd.extend(['-i',voice])
    graph.append(''.join(f'[s{i}]' for i in range(len(shots)))+f'concat=n={len(shots)}:v=1:a=0[v]')
    cmd.extend(['-filter_complex',';'.join(graph),'-map','[v]'])
    if args.voice:
        cmd.extend(['-map',f'{len(shots)}:a:0','-c:a','aac'])
    subprocess.run(cmd+['-c:v','mpeg4','-q:v','3',args.preview.absolute()],check=True,timeout=600)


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
    cli.add_argument('--images',type=Path)
    cli.add_argument('--preview',type=Path)
    cli.add_argument('--voice',type=Path)
    args = cli.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding='utf-8-sig'), object_pairs_hook=unique)
        if not isinstance(data, dict) or not data:
            raise ValueError('Use an object like sample.json')
        report=run(data)
        if args.preview:
            if args.output:
                cli.error('Render separately from the shot report')
            render(args,report)
        elif args.images or args.voice:
            cli.error('Supply --preview to render')
        result = json.dumps(report, indent=2, ensure_ascii=False, allow_nan=False)
        if args.output:
            with args.output.open('x', encoding='utf-8') as output:
                print(result, file=output)
        else:
            print(result)
    except (ValueError, OSError, OverflowError, subprocess.SubprocessError, TypeError, KeyError) as exc:
        cli.error(str(exc))
