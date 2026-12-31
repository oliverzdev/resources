from kit_check import kit
with kit('landing-review') as run:
    assert run()['verifiedPosition']==2
    path=dict(label='Download',goal='try',steps=[['Get file','pass']],outcome='unknown')
    data=dict(goal='try',promise='Make a file',event='Open SRT',paths=[path])
    r=run(data)
    assert r['verifiedPosition'] is None and r['nextTest'].startswith('Verify')
    assert run(dict(data,paths=[dict(path,outcome='pass')]))['verifiedPosition']==1
    assert run(dict(data,goal='book'))['nextTest'].startswith('Provide')
    blocked=dict(path,steps=[['Open ZIP','fail'],['Try it','unknown']])
    r=run(dict(data,paths=[blocked]))
    assert r['paths'][0]['firstUnresolved']['step']=='Open ZIP' and r['nextTest'].startswith('Fix')
    for invalid in [dict(blocked,outcome='pass'),dict(path,outcome=True),dict(path,steps=[])]:
        run(dict(data,paths=[invalid]),fail=True)
print('Intent, first obstacle, uncertain outcomes and contradictory evidence passed')
