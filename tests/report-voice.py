from kit_check import kit
from tempfile import TemporaryDirectory
from pathlib import Path
with kit('report-voice') as run, TemporaryDirectory() as tmp:
    rows=run()['slides']
    assert rows[0]['delta']==10 and rows[0]['changePercent']==25
    assert rows[1]['changePercent'] is None and rows[1]['start']==rows[0]['end']
    assert 'Paid conversions are unknown.' in rows[0]['narration']
    data=dict(before=['2026-11-01','2026-11-02'],after=['2026-11-03','2026-11-04'],wpm=130,
              metrics=[['Visits',8,6,'<script>test</script>','No paid traffic.']])
    assert run(data)['slides'][0]['changePercent']==-25
    out=Path(tmp)/'report.html'
    run(data,'--preview',out)
    assert '<script>test</script>' not in out.read_text()
    for after in [['2026-11-02','2026-11-03'],['2026-11-04','2026-11-09']]:
        run(dict(data,after=after),fail=True)
    run(dict(data,metrics=data['metrics']*2),fail=True)
print('Metric deltas, dates, zero baseline, caveats and escaping passed')
