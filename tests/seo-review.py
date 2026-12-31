from kit_check import kit

with kit('seo-review') as run:
    a=run()
    assert a['review']==['Check canonical destination'] and a['indexStatus']=='unknown'
    assert a['literalMatch']=={'title':False,'h1':True}
    case=dict(url='https://example.org/en/test',query='test page',
              html="""<base href="/en/"><link rel="CANONICAL" href="test">
              <title>Test page</title><template><h1>Ignore</h1></template>
              <h1>Test <em>page</em></h1><p>Open &amp; read</p>""")
    b=run(case)
    assert b['review']==[] and b['opening']=='Open & read' and b['h1']==['Test page']
    assert b['xRobotsTag'] is None and b['status'] is None
    assert len(run(dict(case,xRobotsTag='googlebot: noindex',status=403))['review'])==2
    assert len(run(dict(case,html=case['html']+'<meta name="robots" content="none"><h1>Duplicate</h1><link rel="canonical" href="/">'))['review'])==3
    run(dict(case,url='file:///page.html'),fail=True)
    run(dict(case,status='ok'),fail=True)
print('Canonical resolution, headings, templates, crawler hints and missing evidence passed')
