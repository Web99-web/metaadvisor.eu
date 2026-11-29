import os
from pathlib import Path
import hashlib,json,re
from urllib.parse import urlsplit
from lxml import html
r=Path(os.environ['MA_QA_OUTPUT']).resolve()
out=r/'transition-pages'
routes=json.loads((r/'approved-migration-and-rollback.json').read_text(encoding='utf8'))
pairs=[]
for x in routes:
    old,new=x['old'],x['target']
    old_rel,new_rel=[urlsplit(u).path.lstrip('/')+'index.html' for u in (old,new)]
    original=(r/'public'/new_rel).read_bytes()
    assert (out/new_rel).read_bytes()==original
    text=original.decode('utf8')
    text,count=re.subn(r'<meta\s+name=(?:["\x27])?robots(?:["\x27])?\s+[^>]*>', '<meta name="robots" content="noindex, follow">',text, count=1,flags=re.I)
    assert count==1
    text=re.sub(r'<link\b[^>]+\bhreflang\s*=[^>]*>','',text,flags=re.I)
    doc=html.fromstring(text)
    assert doc.xpath('//head/link[@rel="canonical"]/@href')==[new]
    assert doc.xpath('//head/meta[@name="robots"]/@content')==['noindex, follow']
    assert not doc.xpath('//head/link[@hreflang] | //head/meta[translate(@http-equiv,"REFSH","refsh")="refresh"]')
    target=out/old_rel
    fallback=text.encode('utf8')
    if target.exists():
        assert target.read_bytes()==fallback,old
    else:
        target.parent.mkdir(parents=True,exist_ok=True)
        target.write_bytes(fallback)
    pairs.append({'old':old,'new':new,'old_html':old_rel,'new_html':new_rel,
                  'old_fallback_sha256':hashlib.sha256(fallback).hexdigest(),
                  'new_sha256':hashlib.sha256(original).hexdigest()})
manifest={'fallback_files_added':len(pairs),'pairs':pairs}
(r/'transition-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print('PASS', len(pairs),'temporary old URL pages and', len(pairs),'unchanged target files')
