from kit_check import kit

with kit('channel-review') as run:
    sample = run()
    assert sample['secondMinusFirstPoints']==10 and sample['excluded']==['C']
    assert [v['percent'] for v in sample['videos']]==[40,50]
    a=['Demo','Long',28,15,'organic',300,240]
    b=['Test','Long',28,15,'organic',120,90]
    case=dict(compare=['Test','Demo'],rows=[a,b])
    report=run(case)
    assert report['secondMinusFirstPoints']==5
    assert report['videos'][0]['starts']==120
    for index,value in [(0,'Demo'),(1,'Short'),(2,7),(3,20),(4,'paid'),(5,0),(6,121),(6,-1),(6,None),(6,False)]:
        changed=b.copy()
        changed[index]=value
        run(dict(compare=case['compare'],rows=[a,changed]),fail=True)
    run(dict(compare=['Demo','Test'],rows=[a,a,b]),fail=True)
print('Channel matching, selected order, missing and invalid counts passed')
