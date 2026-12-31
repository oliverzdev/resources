"""Run with Python 3.9+ and FFmpeg/ffprobe on PATH from the repository root."""
import json
import subprocess
import sys
import tempfile
from pathlib import Path
from zipfile import ZipFile

root = Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as temp:
    with ZipFile(root/'downloads/caption-cues.zip') as z:
        assert sorted(z.namelist()) == ['caption-cues/'+name for name in ('SKILL.md','sample.json','scripts/run.py')]
        for f in z.namelist():
            assert z.read(f) == (root/'skills'/f).read_bytes()
        z.extractall(temp)
    folder = Path(temp)/'caption-cues'

    def call(*args, fail=False):
        p = subprocess.run(args, cwd=folder, capture_output=True, text=True, timeout=25)
        assert (p.returncode != 0) == fail, (args,p.stderr)
        return p

    run = [sys.executable,'scripts/run.py']
    call(*run,'sample.json','-o','out.srt')
    call(*run,'sample.json','-o','out.srt',fail=True)
    target = (folder/'out.srt').read_text()
    assert '00:00:02,590 --> 00:00:03,800' in target
    path = folder/'custom.json'
    for rows in [[],[[1,0,'A']],[[0,1,'A'],[.9,2,'B']],[[0,.0001,'X']],[[0,1,'one '*25]],[[False,1,'x']],[[0,1,' ']]]:
        path.write_text(json.dumps({'lines':rows}))
        call(*run,path,'-o','fail.srt',fail=True)
        assert not (folder/'fail.srt').exists()
    path.write_text(json.dumps({'segments':[dict(start=3599.9999,end=3600.5,text='Check the café. 今天见。')]}))
    p = call(*run,path,'--width','12')
    assert '01:00:00,000' in p.stdout and 'café.' in p.stdout and '今天见。' in p.stdout
    assert 'characters/sec' in p.stderr and len(p.stdout.strip().splitlines()) == 4
    call('ffmpeg','-v','error','-f','lavfi','-i','testsrc2=d=4:size=320x180:rate=30','-i','out.srt',
         '-c:v','mpeg4','-c:s','mov_text','test.mp4')
    decoded = call('ffmpeg','-v','error','-i','test.mp4','-map','0:s:0','-f','srt','-').stdout
    assert decoded.strip() == target.strip(), decoded
print('Caption Cues ZIP, invalid inputs, multilingual text and MP4 round trip passed')
