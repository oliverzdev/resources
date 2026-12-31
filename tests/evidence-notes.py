from kit_check import kit

with kit('evidence-notes') as run:
    sample=run()
    assert sample['traceable'][0]['line']==2
    assert sample['review'][0]['warnings']==['anecdotal','check counterevidence']
    source=dict(id='log',date='2026-01-12',kind='measurement',text='Timing\nRun 1: 5s\nRun 2: 5s')
    claim=dict(claim='First run took five seconds.',source='log',quote='Run 1: 5s')
    def test(s,c):
        return run(dict(sources=[s],claims=[c]))
    assert test(source,claim)['traceable'][0]['line']==2
    for patch,reason in [(dict(quote='5s'),'ambiguous quote'),(dict(quote='4s'),'quote not found'),
                         (dict(quote=''),'missing quotation'),(dict(source='absent'),'source unavailable')]:
        assert reason in test(source,dict(claim,**patch))['review'][0]['warnings']
    assert test(dict(source,date=None),claim)['review'][0]['warnings']==['date missing']
    assert test(dict(source,text=None),claim)['review'][0]['warnings']==['source unavailable']
    run(dict(sources=[source,source],claims=[claim]),fail=True)
    run(dict(sources=[dict(source,date='2026-02-29')],claims=[claim]),fail=True)
print('Line locations, ambiguous quotes, inaccessible material and counterevidence passed')
