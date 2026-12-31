"""Verify downloadable feedback grouping against duplicate and multi-issue exports."""
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import json
import subprocess
import sys

root = Path(__file__).resolve().parents[1]
with TemporaryDirectory() as temp:
    with ZipFile(root/'downloads/feedback-themes.zip') as z:
        assert set(z.namelist()) == {'feedback-themes/'+p for p in ('SKILL.md','sample.csv','scripts/run.py')}
        for p in z.namelist():
            assert z.read(p) == (root/'skills'/p).read_bytes()
        z.extractall(temp)
    folder = Path(temp)/'feedback-themes'

    def check(*args,fail=False):
        p = subprocess.run([sys.executable,'scripts/run.py',*args],cwd=folder,
                           capture_output=True,text=True,timeout=10)
        assert (p.returncode!=0)==fail,(p.stdout,p.stderr)
        return p.stdout

    check('sample.csv','-o','report.json')
    check('sample.csv','-o','report.json',fail=True)
    text = (folder/'report.json').read_text()
    sample = json.loads(text)
    assert 'R1' not in text and 'M4' not in text
    assert (sample['reporters'],sample['messages'],sample['duplicateRows'])==(3,4,1)
    assert len(sample['themes'])==3 and sample['themes'][0]==dict(issue='download-discovery',reporters=2,mentions=3)
    header='message,reporter,issue\n'
    path=folder/'other.csv'
    rows=['M1,R8,export','M2,R8,export','M3,R8,export','M4,R9,login','M5,R8,login']
    for order in (rows,rows[::-1]):
        path.write_text(header+'\n'.join(order),encoding='utf-8-sig')
        result=json.loads(check(path))
        assert result['themes']==[dict(issue='login',reporters=2,mentions=2),dict(issue='export',reporters=1,mentions=3)]
    for line in ['M1,R1,login\nM1,R2,login','M1,,login','M1,R1,','M1,R1,login,extra','M1,name@example.org,login','']:
        path.write_text(header+line)
        check(path,fail=True)
print('Feedback duplicate, ranking, privacy and consistency checks passed')
