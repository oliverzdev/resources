from kit_check import kit

with kit('reply-draft') as run:
    sample=run()
    assert sample['internal']['unresolved']==['refund']
    assert 'Demo product FAQ' not in sample['draft'] and sample['draft'].endswith('?')
    assert sample['humanReviewRequired'] is True
    data=dict(topics=['delivery','trial','delivery'],approved={'trial':dict(text='You can try the demo.',source='INTERNAL')})
    result=run(data)
    assert result['draft']=='You can try the demo.' and result['internal']['unresolved']==['delivery']
    assert run(dict(topics=['refund'],approved={}))['draft'] is None
    for change in [dict(approved={'trial':{'text':'Yes'}}),dict(clarify={'trial':'What version?'}),
                   dict(clarify={'delivery':'Tomorrow.'}),dict(clarify={'new':'Unrequested?'}),
                   dict(approved={'trial':{'text':'Yes','source':''}}),dict(topics=['bad key'])]:
        run({**data,**change},fail=True)
print('Draft isolation, duplicates, unsupported topics and missing sources passed')
