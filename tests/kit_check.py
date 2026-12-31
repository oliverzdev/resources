"""Run an archived Python helper in an isolated directory with no extra packages."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile
from contextlib import contextmanager


@contextmanager
def kit(slug):
    root = Path(__file__).resolve().parents[1]
    with TemporaryDirectory() as temp:
        with ZipFile(root/'downloads'/(slug+'.zip')) as archive:
            expected = [slug+'/'+name for name in ('SKILL.md','sample.json','scripts/run.py')]
            assert sorted(archive.namelist()) == sorted(expected)
            for path in expected:
                assert archive.read(path) == (root/'skills'/path).read_bytes()
            archive.extractall(temp)
        folder = Path(temp)/slug

        def run(data=None, *args, fail=False):
            path = folder/'sample.json'
            if data is not None:
                path = folder/'custom.json'
                path.write_text(json.dumps(data), encoding='utf-8')
            original = path.read_bytes()
            proc = subprocess.run([sys.executable, '-I', 'scripts/run.py', path, *args],
                                  text=True,cwd=folder,capture_output=True,timeout=10)
            assert path.read_bytes()==original
            assert (proc.returncode!=0)==fail, (proc.stderr,proc.stdout)
            return proc.stdout

        stdout = run()
        assert stdout.strip()
        run(None, '-o','output.json')
        run(None, '-o','output.json',fail=True)
        assert (folder/'output.json').read_text(encoding='utf-8')==stdout
        run({},fail=True)
        yield lambda *a,**kw: json.loads(out) if (out:=run(*a,**kw)) else None
