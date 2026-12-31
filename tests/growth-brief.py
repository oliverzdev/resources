from kit_check import kit
with kit('growth-brief') as run:
    s=run()
    assert s['impressions']==120 and s['ctrPercent']==5 and s['completions'] is None
    assert s['blockerMentions'][0]==['sample hard to find',2]
    d=dict(page='/demo',filter='web',start='2026-12-31',end='2026-12-31',
           rows=[['2026-12-31','/demo',0,0]],change='Move preview',event='Completed trials',completions=3,blockers=[])
    r=run(d)
    assert r['nextWindow']==['2027-01-01']*2 and r['ctrPercent'] is None and r['completions']==3
    for patch in [dict(rows=[]),dict(rows=d['rows']*2),dict(rows=[['2026-12-31','/demo',1,2]]),
                  dict(completions=False),dict(end='2026-12-30')]:
        run({**d,**patch},fail=True)
print('Weighted CTR, page boundaries, duplicates, missing days and independent outcomes passed')
