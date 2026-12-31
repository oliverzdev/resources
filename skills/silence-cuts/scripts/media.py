"""Optional silence detection, preview rendering and EvolveCut timeline creation."""
import argparse
import json
import re
import shutil
import subprocess
from pathlib import Path
from run import run, number, require


def execute(*args):
    proc = subprocess.run(args, stdin=subprocess.DEVNULL, capture_output=True, text=True)
    if proc.returncode:
        raise SystemExit((proc.stderr or proc.stdout)[-1600:])
    return proc


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('video', type=Path, help='Local MP4 with audio')
    parser.add_argument('--threshold', type=float, default=0.8)
    parser.add_argument('--handle', type=float, default=0.15)
    parser.add_argument('--db', type=int, default=-35)
    parser.add_argument('--preview', type=Path, help='New MP4 preview, requires FFmpeg')
    parser.add_argument('--engine', type=Path, help='Trusted local EvolveCut engine cli.mjs')
    parser.add_argument('--project', type=Path, help='New EvolveCut project directory')
    parser.add_argument('--portrait', action='store_true')
    parser.add_argument('--export', action='store_true', help='Render the new project using EvolveCut')
    args = parser.parse_args()
    video = args.video.resolve(strict=True)
    require(video.is_file() and video.suffix.lower()=='.mp4','Choose an MP4 file')
    require(-100<=args.db<0 and number(args.threshold)>0, 'Invalid silence settings')
    require(bool(args.engine)==bool(args.project) and (not args.export or args.project), 'Supply both --engine and --project')
    probe = execute('ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',video)
    length = number(float(probe.stdout.strip()))
    require(execute('ffprobe','-v','error','-select_streams','v:0','-show_entries',
                    'stream=index','-of','csv=p=0',video).stdout.strip(), 'Missing video stream')
    scan = execute('ffmpeg','-hide_banner','-nostats','-i',video,'-map','0:a:0','-af',
                   f'silencedetect=noise={args.db}dB:d={args.threshold}','-f','null','-')
    pauses = [[max(0,float(x)),min(length,float(y))] for x,y in
              re.findall(r'silence_start: ([-+0-9.eE]+).*?silence_end: ([-+0-9.eE]+)',scan.stderr,re.S)]
    require(not (len(pauses)==1 and pauses[0][0]<0.01 and pauses[0][1]>=length-0.05), 'Entire file is quiet. Check the threshold.')
    cuts = run(dict(pauses=pauses,threshold=args.threshold,handle=args.handle))['remove']
    kept = []
    cursor = 0
    for a,b in cuts+[[length,length]]:
        if a>cursor:
            kept.append((cursor,a))
        cursor=b
    require(kept,'No footage left')
    print(json.dumps({'remove':cuts,'keep':kept,'seconds':sum(b-a for a,b in kept)},indent=2))
    if args.preview:
        require(args.preview.suffix.lower()=='.mp4' and not args.preview.exists(),'Choose a new MP4')
        filters = []
        for i,(a,b) in enumerate(kept):
            filters.extend([f'[0:v:0]trim={a}:{b},setpts=PTS-STARTPTS[v{i}]',
                            f'[0:a:0]atrim={a}:{b},asetpts=PTS-STARTPTS[a{i}]'])
        filters.append(''.join(f'[v{i}][a{i}]' for i in range(len(kept)))+
                       f'concat=n={len(kept)}:v=1:a=1[v][a]')
        execute('ffmpeg','-v','error','-n','-i',video,'-filter_complex',';'.join(filters),
                '-map','[v]','-map','[a]','-c:v','mpeg4','-q:v','3','-c:a','aac',args.preview.absolute())
    if args.project:
        project = args.project.absolute()
        require(not project.exists() and not project.is_symlink(),'Choose a new project folder')
        def engine(command,*extra):
            execute('node',args.engine.resolve(strict=True),command,project,*extra)
        engine('new','--aspect','9:16' if args.portrait else '16:9')
        target = project/'assets'/'source.mp4'
        target.parent.mkdir(exist_ok=True)
        shutil.copyfile(video,target)
        shots = [dict(file='assets/source.mp4',exact=True,fit='inside',**{'from':a,'to':b}) for a,b in kept]
        engine('assemble','--shots',json.dumps(shots))
        if args.export:
            engine('export','--to',project/'preview.mp4','--pages','1')


if __name__=='__main__':
    try:
        main()
    except (ValueError,OSError) as exc:
        raise SystemExit(str(exc))
