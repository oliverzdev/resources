"""Time an editable title plan and optionally composite an aligned foreground mask."""
from fractions import Fraction
from math import ceil
import shutil
import subprocess
import tempfile


def run(data):
    title,fps=data['title'],data['fps']
    if not isinstance(title,str) or not title.strip() or not title.isprintable() or len(title)>24:
        raise ValueError('Use 1 to 24 printable characters on one line')
    if type(fps)!=int or not 1<=fps<=120:
        raise ValueError('Use a whole frame rate from 1 through 120')
    a,b,y=data['start'],data['end'],data['position']
    if not all(type(n) in (int,float) for n in (a,b,y)) or not (0<=a<b<=86400 and .12<=y<=.88):
        raise ValueError('Check seconds and set position between 0.12 and 0.88')
    start,end=[ceil(Fraction(str(t))*fps) for t in (a,b)]
    if start>=end:
        raise ValueError('No visible frame in this range')
    return dict(startFrame=start,endExclusive=end,fps=fps,position=y,
                layers=['Original video',title.strip(),'Synchronized original through white foreground mask'])


def probe(path):
    if not path.is_file() or path.suffix.lower()!='.mp4':
        raise ValueError('Choose a local MP4')
    info=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0',
        '-show_streams','-of','json',path]))['streams']
    if not info:
        raise ValueError('Missing video track')
    stream=info[0]
    if float(stream.get('start_time',0))!=0 or any(x.get('rotation',0) for x in stream.get('side_data_list',[])):
        raise ValueError('Normalize rotation and start time first')
    rate=Fraction(stream['avg_frame_rate'])
    if rate!=Fraction(stream['r_frame_rate']):
        raise ValueError('Use a constant frame rate')
    return stream['width'],stream['height'],rate,int(stream['nb_frames'])


def render(args,report):
    if not all((args.plate,args.mask,args.font)):
        raise ValueError('Supply --plate, --mask and --font together')
    plate,mask,font=[p.resolve(strict=True) for p in (args.plate,args.mask,args.font)]
    dest=args.preview.absolute()
    if dest.suffix.lower()!='.mp4' or dest.exists() or dest.is_symlink():
        raise ValueError('Choose a new MP4 destination')
    if not font.is_file() or font.suffix.lower() not in ('.ttf','.otf'):
        raise ValueError('Supply a local TTF or OTF file')
    w,h,rate,frames=probe(plate)
    if plate==mask or (w,h,rate,frames)!=probe(mask) or rate!=report['fps'] or frames<report['endExclusive']:
        raise ValueError('Check mask dimensions, rate, length and title range')
    title=report['layers'][1]
    size=int(min(h*.18,w*.86/len(title)))
    if size<10:
        raise ValueError('Use a shorter title or higher resolution')
    first,last=report['startFrame'],report['endExclusive']-1
    draw=(f'drawtext=fontfile=font.ttf:textfile=title.txt:expansion=none:fontsize={size}:'
          f"fontcolor=white:x=(w-text_w)/2:y=h*{report['position']}-text_h/2:enable='between(n,{first},{last})'")
    filters=('[0:v:0]split[base][front];[base]'+draw+'[titled];[1:v:0]format=gray[matte];'
             '[front][matte]alphamerge[fg];[titled][fg]overlay=format=auto,format=yuv420p[out]')
    with tempfile.TemporaryDirectory() as tmp:
        shutil.copyfile(font,Path(tmp)/'font.ttf')
        (Path(tmp)/'title.txt').write_text(title,encoding='utf8')
        subprocess.run(['ffmpeg','-nostdin','-n','-v','error','-i',plate,'-i',mask,
                        '-filter_complex',filters,'-map','[out]','-map','0:a:0?',
                        '-c:v','mpeg4','-q:v','2','-c:a','aac',dest],cwd=tmp,check=True,timeout=600)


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
    for key in ('plate','mask','font','preview'):
        cli.add_argument('--'+key,type=Path)
    args = cli.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding='utf-8-sig'), object_pairs_hook=unique)
        if not isinstance(data, dict) or not data:
            raise ValueError('Use an object like sample.json')
        report=run(data)
        if args.preview:
            if args.output:
                cli.error('Export the plan separately')
            render(args,report)
        elif args.plate or args.mask or args.font:
            cli.error('Use --preview with the media files')
        result = json.dumps(report, indent=2, ensure_ascii=False, allow_nan=False)
        if args.output:
            with args.output.open('x', encoding='utf-8') as output:
                print(result, file=output)
        else:
            print(result)
    except (ValueError, OSError, OverflowError, ZeroDivisionError, subprocess.SubprocessError, TypeError, KeyError) as exc:
        cli.error(str(exc))
