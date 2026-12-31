from kit_check import kit
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess

with kit('three-callouts') as run, TemporaryDirectory() as tmp:
    out=Path(tmp)/'demo.ass'
    run(None,'--ass',out)
    text=out.read_text()
    assert text.count('Dialogue:')==3 and '&H003AFFD7' in text and ',480,1' in text
    srt=subprocess.check_output(['ffmpeg','-v','error','-i',out,'-f','srt','-'],text=True)
    assert '00:00:02,000 --> 00:00:05,000' in srt and '00:00:08,000 --> 00:00:11,000' in srt
    assert all(word in srt for word in ['Research','Record','Review'])
    run(None,'--ass',out,fail=True)
    labels=[[0,.5,'一'],[.5,1.2,'二'],[1.2,2,'三']]
    assert run(dict(labels=labels))['cues'][1]['text']=='二'
    for bad in [[0,.501,'test'],[0,.8,'overlap'],[0,.4,'{test}'],[0,.4,'</script>']]:
        run(dict(labels=[bad]+labels[1:]),fail=True)
    run(dict(labels=labels,bottom=20),fail=True)
print('ASS round trip, cue order, Unicode and unsafe text tests passed')
