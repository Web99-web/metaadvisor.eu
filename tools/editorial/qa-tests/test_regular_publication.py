"""Exercise a normal 5-story publication with a genuine same-fingerprint QA FULL receipt."""
import datetime
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import parse_qs, urlsplit
from xml.etree import ElementTree as ET

from lxml import html

root = Path.cwd()
sys.path.insert(0, str(root / 'tools/editorial'))
from localization_guard import review_digest
from release_policy import mode_for_changes
from workflow_driver import build, plan, require_clean_tag_output, verify_receipt

tmp = Path(os.environ['RUNNER_TEMP'])
base_context = json.loads((tmp/'qa.json').read_text())
base_out = tmp/'qa-build'
proof = json.loads((base_out/'full-proof.json').read_text())
site = tmp/'publication-source'
def git(path, *args):
    return subprocess.check_output(['git', '-C', str(path), *args],text=True).strip()
base_sha = git(root,'rev-parse','HEAD')
git(root,'worktree','add','--detach',str(site),base_sha)
new_urls = {'en':{},'hr':{},'de':{}}
title = {'en':'QA editorial workflow story','hr':'QA provjera uredničke objave','de':'QA Prüfung der redaktionellen Veröffentlichung'}
prefixes = {'en':'','hr':'hr/','de':'de/'}
date = '2026-12-09T12:00:00+01:00'
for number in range(1,6):
    for lang,prefix in prefixes.items():
        key = f'qa-tag-retirement-release-{number}'
        slug = f'{key}-{lang}'
        metadata = {'title':f'{title[lang]} {number}','slug':slug,'translationKey':key}
        tag = f'QA fresh {lang} {number}'
        tags = ['Wall Street','23/5',tag]
        url = f'/{prefix}news/{slug}/'
        p = site/'content'/prefix/'news/2026/12/09'/f'{slug}.md'
        assert not p.exists()
        p.parent.mkdir(parents=True,exist_ok=True)
        fields = dict(metadata,date=date,description=f'{title[lang]} {number}.',draft=False,tags=tags,
                      categories=['Finance'],localization_review_sha256=review_digest(lang,metadata))
        p.write_text('---\n'+'\n'.join(f'{k}: {json.dumps(v,ensure_ascii=False)}' for k,v in fields.items())+
                     f'\n---\n\n{title[lang]}. Isolated editorial validation.\n',encoding='utf-8')
        new_urls[lang][url]=tags
git(site,'add','--','content')
git(site,'-c','user.name=MetaAdvisor QA','-c','user.email=qa@metaadvisor.eu','commit','-m','Local QA fixture: five translated stories')
def context(name):
    path=tmp/f'{name}-context.json'
    ctx=plan(site,base_sha,'push','FULL',path)
    assert len(ctx['changes'])==15 and all(row['status']=='A' for row in ctx['changes'])
    assert ctx['policy_fingerprint']==base_context['policy_fingerprint']==proof['policy_fingerprint']
    assert ctx['protected_files']==base_context['protected_files']
    verify_receipt(proof,{'commit':base_sha,'tree':base_context['production_tree'],
                         'policy_fingerprint':ctx['policy_fingerprint'],
                         'file_manifest_sha256':hashlib.sha256((base_out/'verified-file-manifest.json').read_bytes()).hexdigest()})
    assert proof['mode']=='FULL' and proof['run_id']==int(os.environ['GITHUB_RUN_ID'])
    ctx['publish']=False
    return path,ctx

def sitemap(public,lang):
    return {node.text for node in ET.parse(public/lang/'sitemap.xml').findall('./{*}url/{*}loc')}
def check(out):
    public=out/'public'
    require_clean_tag_output(site,public)
    peers={}
    for lang,prefix in prefixes.items():
        rows={r['url']:r for r in json.loads((public/prefix/'index.json').read_text(encoding='utf-8'))}
        old={r['url'] for r in json.loads((base_out/'public'/prefix/'index.json').read_text(encoding='utf-8'))}
        assert set(rows)-old==set(new_urls[lang]) and old<=set(rows)
        urls=sitemap(public,lang)
        baseline=sitemap(base_out/'public',lang)
        assert baseline<=urls
        for path,expected in new_urls[lang].items():
            url='https://metaadvisor.eu'+path
            assert rows[path]['tags']==expected and url in urls
            doc=html.parse(public/path.lstrip('/')/'index.html')
            assert doc.xpath('//head/link[@rel="canonical"]/@href')==[url]
            assert doc.xpath('//head/meta[@name="robots"]/@content')==['index, follow']
            filters={parse_qs(urlsplit(href).fragment).get('tag',[None])[0]
                     for href in doc.xpath('//a[contains(@href,"#tag=")]/@href')
                     if urlsplit(href).path=='/'+prefix}
            assert set(expected)<=filters
            peers[url]={a.get('hreflang'):a.get('href') for a in doc.xpath('//head/link[@hreflang]')}
    for url,links in peers.items():
        assert all(url in peers[links[lang]].values() for lang in prefixes)
    receipt=json.loads((out/'release-receipt.json').read_text())
    validation=json.loads((out/'validation.json').read_text())
    assert validation['sitemap_primary_urls']==4614
    assert receipt['status']=='PASS'
    print(json.dumps({'mode':receipt['mode'],'article_count':4614,'new_versions':len(peers),
                      'tag_files':0,'tag_sitemap_urls':0,'test_tag':'23/5','publish':False}),flush=True)
    return {lang:sitemap(public,lang) for lang in prefixes}

os.environ['HUGO_CACHEDIR']=str(tmp/'publication-warm-cache')
full_path,full_ctx=context('publication-full')
full_path.write_text(json.dumps(full_ctx),encoding='utf-8')
build(site,tmp/'publication-full-source',tmp/'publication-full-build',full_path)
full=check(tmp/'publication-full-build')

fast_path,fast_ctx=context('publication-fast')
# Production still looks up a matching main proof. In QA, use the receipt generated above
# in this same isolated workflow and the unchanged production mode classifier.
fast_ctx['full_baseline']={'success':True,'protected_fingerprint_matches':True,
                          'finished_at_utc':proof['finished_at_utc'],'newer_matching_full_failed':False}
assert mode_for_changes(fast_ctx['changes'],fast_ctx['full_baseline'])=='FAST'
assert mode_for_changes(fast_ctx['changes'],dict(fast_ctx['full_baseline'],protected_fingerprint_matches=False))=='FULL'
fast_ctx['selected_mode']='FAST'
fast_path.write_text(json.dumps(fast_ctx),encoding='utf-8')
build(site,tmp/'publication-fast-source',tmp/'publication-fast-build',fast_path)
assert check(tmp/'publication-fast-build')==full
print('FULL and warm-cache FAST non-tag sitemap URL sets match.',flush=True)

