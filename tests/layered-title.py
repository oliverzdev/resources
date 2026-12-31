from kit_check import kit
from pathlib import Path
from tempfile import TemporaryDirectory
import os
import subprocess
import json


def ff(*args):
    return subprocess.check_output(['ffmpeg','-v','error',*args])


with kit('layered-title') as run, TemporaryDirectory() as tmp:
    plan=run()
    assert (plan['startFrame'],plan['endExclusive'])==(30,90)
    data=dict(title='MMMMM',fps=30,start=.201,end=.8,position=.5)
    assert run(data)['startFrame']==7
    for change in [dict(end=.202),dict(fps=True),dict(title='bad\nline'),dict(position=2)]:
        run({**data,**change},fail=True)
    font=Path(os.environ.get('TEST_FONT','/System/Library/Fonts/Supplemental/Arial Bold.ttf'))
    assert font.is_file(),'Set TEST_FONT to a local bold TTF file'
    video,mask,out=[Path(tmp)/name for name in ('v.mp4','m.mp4','out.mp4')]
    color='color=black:s=320x180:r=30:d=1'
    ff('-f','lavfi','-i',color,'-f','lavfi','-i','anoisesrc=d=1:r=48000:seed=12','-c:v','mpeg4','-c:a','aac',video)
    ff('-f','lavfi','-i',color+',drawbox=x=145:y=0:w=30:h=180:color=white:t=fill','-c:v','mpeg4',mask)
    args=['--plate',video,'--mask',mask,'--font',font,'--preview',out]
    run(None,*args,fail=True)
    run(data,*args)
    run(data,*args,fail=True)
    pixels=ff('-i',out,'-pix_fmt','gray','-f','rawvideo','-')
    assert len(pixels)==30*320*180
    for i in range(30):
        frame=pixels[i*57600:(i+1)*57600]
        assert (max(frame)>200)==(7<=i<24)
        assert max(max(frame[y*320+149:y*320+171]) for y in range(180))<45
    clear=Path(tmp)/'clear.mp4'
    flat=Path(tmp)/'flat.mp4'
    ff('-f','lavfi','-i',color,'-c:v','mpeg4',clear)
    run(data,'--plate',video,'--mask',clear,'--font',font,'--preview',flat)
    plain=ff('-i',flat,'-pix_fmt','gray','-f','rawvideo','-')[10*57600:11*57600]
    assert max(max(plain[y*320+149:y*320+171]) for y in range(180))>200
    streams=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',out]))['streams']
    assert any(s['codec_type']=='audio' for s in streams)
print('Layer order, masked foreground, entry and exit frames, audio and overwrite checks passed')
