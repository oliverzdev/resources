from kit_check import kit
from pathlib import Path
from tempfile import TemporaryDirectory
with kit('social-remix') as run, TemporaryDirectory() as tmp:
    sample=run()
    assert sample['seconds']==13 and sample['shots'][-1]['voice'] in sample['post']
    case=dict(article='Store a backup. Test restores first.',point='Store a backup.',caveat='Test restores first.',
              opening='Can you recover?',shots=[['Fail',1],['Save',4],['Recover',5]],wpm=120,url='https://example.org/post')
    result=run(case)
    assert result['shots'][0]['overBudget'] and result['shots'][2]['start']==5
    out=Path(tmp)/'posts.txt'
    run(case,'--text',out)
    text=out.read_text()
    assert text.count(case['caveat'])==2 and case['url'] in text and '[check pace]' in text
    run(case,'--text',out,fail=True)
    for patch in [dict(point='Invented'),dict(caveat='Unknown'),dict(url='javascript:x'),dict(shots=[]),dict(wpm=True)]:
        run({**case,**patch},fail=True)
print('Post and shot timing, source quotes, caveat retention and link checks passed')
