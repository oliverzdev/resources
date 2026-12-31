from kit_check import kit

with kit('competitor-notes') as run:
    sample=run()
    assert [r['monthlyEquivalent'] for r in sample['offers']]==['9.00',None,'8.00']
    assert sample['offers'][1]['verify']==['extras'] and sample['mixedTerms']
    one=dict(name='One',months=2,currency='EUR',base='10.01',extras='0',captured='2026-09-01',source='Catalog 1')
    two=dict(one,name='Two',base='0',currency='USD',source='Catalog 2')
    def compare(**patch):
        return dict(task='one seat',offers=[one,{**two,**patch}])
    result=run(compare())
    assert result['mixedCurrencies'] and not result['mixedTerms']
    assert [r['monthlyEquivalent'] for r in result['offers']]==['5.01','0.00']
    assert run(compare(base=None))['offers'][1]['termTotal'] is None
    for patch in [dict(name='one'),dict(months=0),dict(months=True),dict(extras='-1'),dict(base='NaN'),
                  dict(base=0),dict(currency='$'),dict(captured='2026-02-30'),dict(source='')]:
        run(compare(**patch),fail=True)
print('Unknown charges, distinct plans, decimals, sources and mixed currencies passed')
