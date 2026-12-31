"""Check the downloadable archive against source and exercise the offline commands."""
from pathlib import Path
import json
import subprocess
import sys
import tempfile
from zipfile import ZipFile

repo = Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as temp:
    folder = Path(temp) / 'silence-cuts'
    with ZipFile(repo / 'downloads/silence-cuts.zip') as z:
        assert set(z.namelist()) == {'silence-cuts/'+f for f in
            ['SKILL.md', 'sample.json', 'scripts/run.py', 'scripts/media.py']}
        for member in z.namelist():
            assert z.read(member) == (repo / 'skills' / member).read_bytes()
        z.extractall(temp)

    def cmd(*args, fail=False):
        p = subprocess.run(args, cwd=folder, text=True, capture_output=True, timeout=30)
        assert (p.returncode != 0) == fail, p.stderr
        return p.stdout

    run = (sys.executable, '-B', 'scripts/run.py')
    media = (sys.executable, '-B', 'scripts/media.py')
    assert json.loads(cmd(*run))['remove'] == [[4.15,5.05]]
    case = folder/'test.json'
    case.write_text(json.dumps(dict(threshold=.6, handle=.1, pauses=[[1,2,'keep'],[4,5]])))
    assert json.loads(cmd(*run,case))['remove'] == [[4.1,4.9]]
    case.write_text(json.dumps(dict(threshold=.6, handle=.1, pauses=[[1,3],[2,5]])))
    cmd(*run,case,fail=True)
    source = ('ffmpeg','-v','error','-f','lavfi','-i','testsrc2=d=4:size=320x180:rate=30')
    cmd(*source,'-c:v','mpeg4','mute.mp4')
    cmd(*media,'mute.mp4',fail=True)
    for name, sound in [('gap',"anoisesrc=d=4:r=48000:seed=42,volume=enable='between(t,1,2.5)':volume=0"),
                        ('steady','anoisesrc=d=4:r=48000:seed=42'),('quiet','anullsrc=d=4:r=48000')]:
        cmd(*source,'-f','lavfi','-i',sound,'-c:v','mpeg4','-c:a','aac',name+'.mp4')
    cmd(*media,'quiet.mp4',fail=True)
    assert not json.loads(cmd(*media,'steady.mp4'))['remove']
    original = (folder/'gap.mp4').read_bytes()
    cut = json.loads(cmd(*media,'gap.mp4','--preview','out.mp4'))
    assert len(cut['remove']) == 1 and abs(cut['seconds']-2.8)<.06
    cmd(*media,'gap.mp4','--preview','out.mp4',fail=True)
    assert original == (folder/'gap.mp4').read_bytes()
    info = json.loads(cmd('ffprobe','-v','error','-show_entries','stream=codec_type,duration','-of','json','out.mp4'))
    assert {s['codec_type'] for s in info['streams']} == {'video','audio'}
    assert all(abs(float(s['duration'])-2.8)<.08 for s in info['streams'])
print('Silence Cuts archive and media tests passed')
