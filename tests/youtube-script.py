from kit_check import kit
from pathlib import Path
from tempfile import TemporaryDirectory
with kit('youtube-script') as run, TemporaryDirectory() as tmp:
    report=run()
    assert [r['beat'] for r in report['script']]==['open','demo','failure','repair','practice']
    assert len(report['evidence'])==3 and report['evidence'][1]['source']=='B'
    case=dict(audience='Creators',question='Missing audio?',notes={'N':'Muted original. Switch failed. Restore track.'},
              demo=['N','Muted original','Listen now','Highlight waveform'],
              failure=['N','Switch failed','Still silent','Play section'],
              repair=['N','Restore track','Enable audio','Unmute'],
              exercise='Try again',wpm=120)
    assert run(case)['estimatedSeconds']==5
    out=Path(tmp)/'script.txt'
    run(case,'--text',out)
    lines=out.read_text().splitlines()
    assert len(lines)==6 and all(line.count('\t')==1 for line in lines)
    assert 'Muted original' not in out.read_text()
    for patch in [dict(notes={'N':'No match'}),dict(question='No question'),dict(wpm=0),dict(failure=[])]:
        run({**case,**patch},fail=True)
print('Evidence links, beat order, timing and two-column text passed')
