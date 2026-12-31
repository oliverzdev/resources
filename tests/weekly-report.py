"""Run the exact public ZIP on matched, sparse, partial and malformed cohorts."""
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import subprocess
import sys

root = Path(__file__).resolve().parents[1]
with TemporaryDirectory() as temp:
    with ZipFile(root/'downloads/weekly-report.zip') as z:
        assert set(z.namelist()) == {'weekly-report/'+p for p in ('SKILL.md','sample.csv','scripts/run.py')}
        for p in z.namelist():
            assert z.read(p)==(root/'skills'/p).read_bytes()
        z.extractall(temp)
    folder = Path(temp)/'weekly-report'
    def run(rows, *args, through='2026-11-21', fail=False):
        (folder/'data.csv').write_text('\n'.join(rows),encoding='utf-8-sig')
        p = subprocess.run([sys.executable,'scripts/run.py','data.csv','--through',through,
                            '--zone','America/Los_Angeles',*args], cwd=folder,
                            timeout=10,text=True,capture_output=True)
        assert (p.returncode!=0)==fail, (p.stdout,p.stderr)
        return p.stdout

    sample = (folder/'sample.csv').read_text().splitlines()
    run(sample,'-o','report.md')
    run(sample,'-o','report.md',fail=True)
    text = (folder/'report.md').read_text()
    assert '| 20 | 4 | 20.00% |' in text and '| 30 | 6 | 20.00% |' in text
    assert 'Bookings: +2' in text and '+0.00 percentage points' in text
    days = [line.split(',')[0] for line in sample[1:]]
    sparse = [sample[0]] + [day+',0,0' for day in days]
    sparse[1] = days[0]+',1,1'
    sparse[2] = days[1]+',99,0'
    assert '| 100 | 1 | 1.00% |' in run(sparse) and 'Rate change: N/A' in run(sparse)
    sparse[8] = days[7]+',8,2'
    assert '+24.00 percentage points' in run(sparse)
    run(sample,through='2026-11-20',fail=True)
    run(sample[:-1],fail=True)
    run(sample[:-1]+[sample[-2]],fail=True)
    for counts in ['-1,0','1,2','1,','3.2,1','1,0,private','NaN,0']:
        run(sample[:-1]+[days[-1]+','+counts],fail=True)
print('Weekly report archive and cohort checks passed')
