from kit_check import kit
with kit('hook-lab') as run:
    sample=run()
    assert [row['needsShortening'] for row in sample['openings']]==[True,False,True]
    assert sample['openings'][1]['estimatedSeconds']==2
    case=dict(problem='The label overlaps',action='Move it up',result='The captions fit',
              before='Collision',after='Clear gap',wpm=120,budget=3,proof=4,duration=6)
    result=run(case)
    assert result['openings'][2]['estimatedSeconds']==3 and not result['openings'][2]['needsShortening']
    assert result['openings'][1]['firstFrame']=='Clear gap'
    assert result['proofSecond']==4
    for patch in [dict(wpm=0),dict(proof=6),dict(budget=5),dict(before=''),dict(duration=False)]:
        run({**case,**patch},fail=True)
print('Hook timing, exact budget, shot assignment and proof bounds passed')
