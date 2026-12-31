from kit_check import kit
from pathlib import Path
from tempfile import TemporaryDirectory
with kit('cutout-story') as run, TemporaryDirectory() as tmp:
    assert [x['start'] for x in run()['timeline']]==[0,3,6]
    data=dict(title='A & B',seconds=6,tickets=['A','B'],beats=['Enter','Leave','Advance'])
    out=Path(tmp)/'queue.html'
    run(data,'--preview',out)
    html=out.read_text()
    assert html.count('class="ticket"')==2 and 'A &amp; B' in html and 'max="6"' in html
    run(data,'--preview',out,fail=True)
    for patch in [dict(seconds=0),dict(tickets=['1','1']),dict(tickets=['A']),dict(beats=['Enter','Leave'])]:
        run({**data,**patch},fail=True)
print('Storyboard timing, unique tickets, safe output and captions passed')
