from kit_check import kit
from tempfile import TemporaryDirectory
from pathlib import Path
from xml.etree import ElementTree as ET

with kit('poster-variants') as run, TemporaryDirectory() as temp:
    folder=Path(temp)/'posters'
    sample=run()
    assert len(sample)==6
    run(None,'--export',folder)
    run(None,'--export',folder,fail=True)
    assert len(list(folder.glob('*.svg')))==6
    for row in sample:
        doc=ET.parse(folder/row['file']).getroot()
        assert int(doc.attrib['width'])==row['width']
        assert [t.text for t in doc.iterfind('.//{*}text')]==[row['brand'],*row['lines'],row['action']]
    data=dict(brand='A & B',sizes=['portrait'],copy={'en':dict(lines=['<script>'],action='Start')})
    run(data,'--export',folder/'safe')
    text=(folder/'safe/poster-en-portrait.svg').read_text()
    assert '<script>' not in text and 'A &amp; B' in text
    for update in [dict(sizes=['portrait']*2),dict(copy={'../bad':{}}),dict(brand='A'*100)]:
        run({**data,**update},fail=True)
print('Poster sizes, exact text, escaping and duplicate prevention passed')
