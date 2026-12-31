from kit_check import kit
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
import json

with kit('shorts-select') as run, TemporaryDirectory() as tmp:
    sample=run()['candidates'][0]
    assert (sample['start'],sample['end'],sample['seconds'])==(8,29,21)
    rows=[[0,0.5,'question','A?'],[0.5,1,'break','Intro'],[1,1.5,'question','B?'],
          [1.5,2.5,'answer','Yes'],[2.5,3,'qualifier','Only here']]
    data=dict(maxSeconds=2,segments=rows)
    report=run(data)
    assert report['skipped']==[{'start':0,'reason':'no answer'}]
    assert report['candidates'][0]['opening']=='B?'
    assert not run(dict(data,maxSeconds=1.9))['candidates']
    run(dict(data,segments=rows+[[2,4,'answer','Overlap']]),fail=True)
    run(dict(data,segments=[rows[-1]]),fail=True)
    src=Path(tmp)/'source.mp4'
    subprocess.run(['ffmpeg','-v','error','-f','lavfi','-i','testsrc2=d=4:size=320x180:rate=30',
                    '-f','lavfi','-i','anoisesrc=d=4:r=48000:seed=17','-c:v','mpeg4','-c:a','aac',src],check=True)
    original=src.read_bytes()
    for crop in [False,True]:
        dest=Path(tmp)/('crop.mp4' if crop else 'fit.mp4')
        args=['--video',src,'--pick','1','--preview',dest]+(['--crop'] if crop else [])
        run(data,*args)
        streams=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',dest]))['streams']
        assert {s['codec_type'] for s in streams}=={'video','audio'}
        assert all(abs(float(s['duration'])-2)<.06 for s in streams)
        assert (streams[0]['width'],streams[0]['height'])==(540,960)
        run(data,*args,fail=True)
    run(dict(data,segments=[[0,1,'question','Q'],[1,6,'answer','A']],maxSeconds=10),
        '--video',src,'--pick','1','--preview',Path(tmp)/'bad.mp4',fail=True)
    assert src.read_bytes()==original
print('Shorts Select: protected contexts, fit, crop, duration and original preserved')
