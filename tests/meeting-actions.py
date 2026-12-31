from kit_check import kit

with kit('meeting-actions') as run:
    demo=run()
    assert [item['owner'] for item in demo['candidates']]==['Jo','Alex Chen']
    assert demo['candidates'][0]['due']=='Friday'
    assert demo['decisions'][0]['line']==1 and demo['questions'][0]['line']==5
    assert demo['review'][0]['line']==3
    lines=['Kai will prepare slides by tomorrow.', 'Kai will not send them by Friday.',
           'Kai will prepare slides if approved by Friday.', 'Sam will approve by Monday.',
           'Kai will check by 2026-02-29.', 'Kai will send slides by Tuesday?',
           'Kai will send slides.', 'Kai will try to finish by Wednesday.',
           'Kai will prepare slides by 2027-03-01.', 'Kai will prepare slides by tomorrow.']
    result=run(dict(owners=['Kai'],lines=lines))
    assert [x['line'] for x in result['candidates']]==[1,9,10]
    assert len(result['questions'])==1 and len(result['review'])==6
    assert sorted((x['line'],x['source']) for group in result.values() for x in group)==list(enumerate(lines,1))
    for owners in [['We'],['Kai','Kai'],[],[None]]:
        run(dict(owners=owners,lines=lines),fail=True)
print('Meeting actions: attribution, uncertainty, invalid dates and complete source coverage passed')
