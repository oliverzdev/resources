from kit_check import kit
with kit('b-roll-match') as run:
    result=run()
    assert [item['clip'] for item in result['inserts']]==['B','A']
    assert result['inserts'][1]['sourceOut']==6.5
    assert result['shotRequests'][0]['action']=='dispatch'
    data=dict(windows=[[0,.3,'CUT'],[1,1.6,'cut']],clips=[['X','cut',.2,.8,True],['Y','cut',0,2,False]])
    report=run(data)
    assert len(report['inserts'])==1 and report['inserts'][0]['timelineIn']==1
    assert report['shotRequests'][0]['neededSeconds']==.3
    assert len(run(dict(data,clips=[]))['shotRequests'])==2
    for clips in [[['A','cut',0,1,'false']],data['clips']*2,[['C','cut',1,0,True]]]:
        run(dict(data,clips=clips),fail=True)
    for windows in [[[0,3,'a'],[2,4,'b']],[[0,0,'cut']],[[0,.0001,'cut']]]:
        run(dict(data,windows=windows),fail=True)
print('B-roll clearance, duration, timing, no reuse and missing shots passed')
