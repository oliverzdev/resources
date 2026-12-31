from kit_check import kit

with kit('launch-plan') as run:
    sample = run()
    assert sample['selected']['role']=='backup'
    assert [t['date'] for t in sample['checklist']]==['2026-12-30','2026-12-31','2027-01-01','2027-01-02']
    case = dict(launch='2028-03-01',owner='Sam',approver='Tess',
                primary=dict(name='Trailer',approved=True,ready=True),backup=None)
    assert run(case)['checklist'][1]['date']=='2028-02-29'
    assert run(case)['selected']['name']=='Trailer'
    for key in ('owner','approver'):
        assert run({**case,key:'TBD'})['status']=='hold'
    for field in ('ready','approved'):
        for value in ('false',1,None):
            run({**case,'primary':{**case['primary'],field:value}},fail=True)
        assert run({**case,'primary':{**case['primary'],field:False}})['selected'] is None
    run({**case,'launch':'2027-02-29'},fail=True)
    run({**case,'backup':case['primary']},fail=True)
    case['backup']=dict(name='Screenshots',ready=True,approved=True)
    assert run(case)['selected']['role']=='primary'
    case['backup']['ready']=False
    case['primary']['approved']=False
    assert run(case)['status']=='hold'
print('Launch date rollover, approval, fallback and hold checks passed')
