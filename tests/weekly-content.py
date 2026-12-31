from kit_check import kit

with kit('weekly-content') as run:
    sample = run()
    assert not sample['deferred']
    assert [b['spareMinutes'] for b in sample['schedule']]==[0,0]
    assert sample['schedule'][1]['tasks'][-1]['task']=='Review captions'
    tasks = [['Review',10,['Record']],['Record',30,[]],['Cover',15,[]]]
    for a in range(0,46,15):
        for b in (10,20,40):
            result = run(dict(blocks=[['Tue',a],['Thu',b]],tasks=tasks))
            done = []
            for block,capacity in zip(result['schedule'],[a,b]):
                used = 0
                for task in block['tasks']:
                    assert task['offsetMinutes']==used
                    used += task['minutes']
                    if task['task']=='Review':
                        assert 'Record' in done
                    done.append(task['task'])
                assert used<=capacity and block['spareMinutes']==capacity-used
            assert sorted(done+[t['task'] for t in result['deferred']])==['Cover','Record','Review']
    limited=run(dict(blocks=[['Tue',20],['Thu',20]],tasks=tasks))
    assert limited['schedule'][0]['tasks'][0]['task']=='Cover'
    assert limited['deferred'][0]['waitingFor']==['Record']
    for bad in [[['A',1,['B']],['B',1,['A']]],[['A',1,['Missing']]],[['A',True,[]]],[['A',0,[]]],[['A',1,[]],['A',3,[]]]]:
        run(dict(blocks=[['Tue',20]],tasks=bad),fail=True)
print('Weekly content archive, scheduling, deferral and dependency checks passed')
