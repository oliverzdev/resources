from kit_check import kit
from tempfile import TemporaryDirectory
from pathlib import Path
import subprocess
import json

with kit('script-scenes') as run, TemporaryDirectory() as temp:
    result=run()
    assert result['frames']==180 and result['shots'][1]['startFrame']==90
    data=dict(seconds=2,assets=['one.png','two.png'],shots=[['First','one.png',.8],['Last','two.png',1.2]])
    assert run(dict(data,assets=[]))['shots'][0]['missing']
    run(dict(data,seconds=3),fail=True)
    run(dict(data,assets=['../outside.png']),fail=True)
    path=Path(temp)
    dest=path/'board.mp4'
    args=['--images',path,'--preview',dest]
    run(data,*args,fail=True)
    for f,color in [('one.png','red'),('two.png','blue')]:
        subprocess.run(['ffmpeg','-v','error','-f','lavfi','-i',f'color={color}:s=320x180','-frames:v','1',path/f],check=True)
    audio=path/'take.wav'
    subprocess.run(['ffmpeg','-v','error','-f','lavfi','-i','anoisesrc=d=2:r=48000:seed=21',audio],check=True)
    run(None,*args,'--voice',audio,fail=True)
    run(data,*args,'--voice',audio)
    streams=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',dest]))['streams']
    assert streams[0]['nb_frames']=='60' and streams[1]['codec_type']=='audio'
    pixels=subprocess.check_output(['ffmpeg','-v','error','-i',dest,'-vf','scale=1:1','-pix_fmt','rgb24','-f','rawvideo','-'])
    assert pixels[23*3]>200 and pixels[24*3+2]>200
    run(data,*args,fail=True)
print('Script Scenes: total duration, missing assets, voice and exact cut frame passed')
