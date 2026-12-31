from kit_check import kit
from pathlib import Path
from tempfile import TemporaryDirectory
with kit('title-thumbnail') as run, TemporaryDirectory() as temp:
    sample=run()
    assert [x['row'] for x in sample['accepted']]==[1,2]
    assert [x['reasons'] for x in sample['rejected']]==[['repeats title'],['duplicate overlay']]
    data={'pairs':[['Automate invoicing','Automate invoicing!','Invoice'],['How I bill','Paid yet?','Invoice'],
                   ['Getting paid','PAID YET','Date'],['Billing','Where has my money gone?','Invoice']]}
    report=run(data)
    assert len(report['accepted'])==1 and report['accepted'][0]['row']==2
    assert report['rejected'][-1]['reasons']==['over four words']
    run({'pairs':[['Title',5,'Note']]},fail=True)
    html=Path(temp)/'cards.html'
    run({'pairs':[['<script>test</script>','No markup','A & B']]},'--preview',html)
    text=html.read_text()
    assert '&lt;script&gt;' in text and 'A &amp; B' in text and '<script>test' not in text
    run(data,'--preview',html,fail=True)
print('Title repetition, overlay duplicates, word limit and escaped HTML passed')
