from kit_check import kit
with kit('brand-position') as run:
    sample=run()
    assert len(sample['options'])==2 and len(sample['heldClaims'])==1
    assert 'three hours' not in str(sample['options'])
    case=dict(audience='Editors',task='time three labels',action='Check portrait overlays',
              artifact='preview',claims=[['Use the timeline','proof']],evidence={'proof':{'reviewed':False}})
    assert not run(case)['options']
    proof=dict(reviewed=True,label='Player',observation='Three labels shown')
    result=run(dict(case,evidence={'proof':proof}))
    assert result['options'][1]['headline']=='Editors, time three labels'
    assert 'Three labels shown' not in str(result['options'])
    for change in [dict(reviewed='false'),dict(observation='')]:
        run(dict(case,evidence={'proof':{**proof,**change}}),fail=True)
    run(dict(case,claims=case['claims']*2),fail=True)
print('Claim evidence, unreviewed holds, duplicate checks and two copy angles passed')
