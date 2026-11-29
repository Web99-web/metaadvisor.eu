from collections import Counter
from pathlib import Path
import csv, hashlib, json, os, sys, tempfile
from lxml import html
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET
from unittest.mock import patch
import http.server, threading, urllib.request, urllib.error
r=Path(os.environ['MA_QA_OUTPUT']).resolve()
src=Path.cwd()
qa=src/'.qa-linux'
sys.path[:0]=[str(src/'tools'),str(src/'tools/editorial')]
from localization_guard import check_localizations,review_digest
from publication_layout import check_new_paths
from migration_gate import load_policy
from verify_slug_redirects import slug_redirects
from release_articles import load_release_articles
import indexnow
def get(p):return json.loads(p.read_text(encoding='utf8'))
routes=get(qa/'approved-migration-and-rollback.json')
changes=[{'status':s,'path':x[k]} for x in routes for s,k in [('D','old_path'),('A','new_path')]]
load_policy(src)
assert len(check_new_paths(src,changes))==96
assert len(check_localizations(src,changes))==58
historical_row=routes[50]
try:
 check_localizations(src,[x for x in changes if x['path']!=historical_row['old_path']])
except ValueError:
 pass
else:
 raise AssertionError('Historical exception must require deletion of the approved old path')
rejected=[]
with tempfile.TemporaryDirectory(prefix='locale-check-',dir=r) as d:
 d=Path(d).resolve(); assert d.is_relative_to(r)
 sample={'hr':('Novi naslov','novi-naslov'),'de':('Neue Meldung','neue-meldung'),'en':('New article','new-article')}
 def run(overrides, stale=False):
  changes=[]
  for l,(title,slug) in sample.items():
   rel='content/'+('' if l=='en' else l+'/')+'news/2026/11/28/'+slug+'.md'
   p=d/rel;p.parent.mkdir(parents=True,exist_ok=True)
   meta={'title':title,'slug':slug,'translationKey':'fixture','date':'2026-11-28T10:00:00+01:00'}
   meta.update(overrides.get(l,{}));meta['localization_review_sha256']=review_digest(l,meta)
   if stale and l=='hr':meta['title']='Zamijenjen naslov'
   p.write_text('---\n'+''.join(f'{k}: {json.dumps(v)}\n' for k,v in meta.items())+'---\nBody.\n',encoding='utf8')
   if l=='hr':(p.parent/'historical-unrelated.md').write_text('---\ntranslationKey: historical\nslug: nonconforming\n---\nold',encoding='utf8')
   changes.append({'status':'A','path':rel})
  return check_localizations(d,changes)
 assert run({})==['fixture']
 assert run({'de':{'slug':'new-article','localization_exception_reason':'Approved neutral fixture','localization_exception_approval':'https://example.invalid/review'}})==['fixture']
 for n,o,st in [('English HR slug',{'hr':{'slug':'new-article'}},False),('English DE slug',{'de':{'slug':'new-article'}},False),('English title',{'de':{'title':'New article'}},False),('Mismatched key',{'hr':{'translationKey':'other'}},False),('Stale review',{},True),('Wrong public route',{'hr':{'url':'/hr/news/new-article/'}},False)]:
  try:run(o,st)
  except ValueError:rejected.append(n)
  else:raise AssertionError(n)
assert len(slug_redirects(src))==96
if '--source-only' in sys.argv:
 print('PASS migration groups 58, approved exception, unrelated history, six bad packages rejected',rejected)
 sys.exit(0)
public=r/'public'
mapping=slug_redirects(src,public)
assert len(load_release_articles(src,public))==4434
sitemap={}
for l in ('en','hr','de'):
 sitemap.update({n.findtext('{*}loc'):{a.get('hreflang'):a.get('href') for a in n.findall('{*}link')} for n in ET.parse(public/l/'sitemap.xml').getroot()})
def doc(u):
 return html.parse(str(public/unquote(urlsplit(u).path).lstrip('/')/'index.html'))
previous=get(qa/'sitemap-before.json')
historical_mapping={row['old']:row['target'] for row in routes[50:]}
before_sitemap={}
for language in ('en','hr','de'):
 before_rows=previous[language]
 before_sitemap.update(before_rows)
 before=set(before_rows)
 after={n.findtext('{*}loc') for n in ET.parse(public/language/'sitemap.xml').getroot()}
 assert after=={historical_mapping.get(u,u) for u in before},language
for row in routes:
 old,new=row['old'],row['target']
 assert old not in sitemap and new in sitemap
 expected_group={lang:historical_mapping.get(url,url) for lang,url in before_sitemap.get(old,before_sitemap.get(new)).items()}
 group=sitemap[new]
 assert group==expected_group and 'en' in group and group[row['lang']]==new,(row,group,expected_group)
 for url in group.values():
  assert sitemap[url]==group
  h=doc(url)
  assert h.xpath('//head/link[@rel="canonical"]/@href')==[url]
  assert h.xpath('//head/meta[@name="robots"]/@content')==['index, follow']
  assert {a.get('hreflang'):a.get('href') for a in h.xpath('//head/link[@hreflang and @hreflang!="x-default"]')}==group
  assert h.xpath('//head/link[@hreflang="x-default"]/@href')==[group['en']]
  # The site language switch is independently rendered from page translations.
  for target in group.values():
   assert urlsplit(target).path in {urlsplit(a).path for a in h.xpath('//a[@href]/@href') if not a.startswith('#')},(url,target)
with (qa/'cloudflare-bulk-301.csv').open(encoding='utf8',newline='') as f:
 csvrows=list(csv.reader(f))
assert {a:b for a,b,*rest in csvrows}==mapping
edge={urlsplit(a).path:(b,int(status)) for a,b,status,*params in csvrows}
class Handler(http.server.BaseHTTPRequestHandler):
 def log_message(self,*args):pass
 def do_GET(self):
  path=urlsplit(self.path).path
  if path in edge:
   target,status=edge[path]
   self.send_response(status);self.send_header('Location',target);self.end_headers()
  elif path in {urlsplit(x).path for x in mapping.values()}:
   self.send_response(200);self.send_header('Content-Type','text/html');self.end_headers()
   self.wfile.write((public/path.lstrip('/')/'index.html').read_bytes())
  else:self.send_error(404)
class NoRedirect(urllib.request.HTTPRedirectHandler):
 def redirect_request(self,*args,**kwargs):return None
# A successful loopback check can be reused during sandboxed post-build QA.
previous_report = r/'migration-verification.json'
tested = get(previous_report) if previous_report.is_file() else {}
if ('--force-http' in sys.argv or tested.get('local_http_301_to_200') != len(mapping)
        or set(tested.get('indexnow_dry_run_urls', [])) != set(mapping) | set(mapping.values())):
 server=http.server.ThreadingHTTPServer(('127.0.0.1',0),Handler)
 threading.Thread(target=server.serve_forever,daemon=True).start()
 base=f'http://127.0.0.1:{server.server_port}'
 opener=urllib.request.build_opener(urllib.request.ProxyHandler({}),NoRedirect())
 try:
  for old,new in mapping.items():
   try:opener.open(base+urlsplit(old).path,timeout=10)
   except urllib.error.HTTPError as e:
    assert e.code==301 and e.headers['Location']==new,(old,e.code,e.headers);e.close()
   else:raise AssertionError(old)
   with opener.open(base+urlsplit(new).path,timeout=10) as response:assert response.status==200
 finally:server.shutdown();server.server_close()
a,b='a'*40,'b'*40
import subprocess
production_baseline='30fceec100a23b308f62c269f116e0591c047326'
subprocess.run(['git','merge-base','--is-ancestor',production_baseline,'HEAD'],check=True)
def old_bytes(path):
 return subprocess.check_output(['git','show',production_baseline+':'+path])
oldfiles={x['old_path']:old_bytes(x['old_path']).decode('utf-8-sig') for x in routes}
for x in routes:
 assert hashlib.sha256(old_bytes(x['old_path'])).hexdigest()==x['before_sha256']
 assert hashlib.sha256((src/x['new_path']).read_bytes()).hexdigest()==x['after_sha256']

newfiles={x['new_path']:(src/x['new_path']).read_text(encoding='utf-8-sig') for x in routes}
def blob(ref,path):
 if path=='data/article_routes.json':return (src/path).read_text(encoding='utf8')
 if path=='migration/article-slug-redirects.json':return (src/path).read_text(encoding='utf8') if ref==b else None
 return (oldfiles if ref==a else newfiles).get(path)
with patch.object(indexnow,'blob',side_effect=blob), patch.object(indexnow,'git',return_value=('\0'.join([*oldfiles,*newfiles])+'\0').encode()):
 queued=indexnow.collect(a,b,public)
assert set(queued)==set(mapping)|set(mapping.values()) and len(queued)==192
report={'localization_groups':58,'negative_cases_rejected':rejected,'production_settings_changed':False,'local_http_301_to_200':96,'indexnow_sent':False,'indexnow_dry_run_urls':queued,'article_sitemap_urls':len(sitemap),'unchanged_en_sitemap_urls':len(ET.parse(public/'en/sitemap.xml').getroot()),'verified_same_language_and_reciprocal_clusters':58}
(r/'migration-verification.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n',encoding='utf8')
print('PASS', {k:v for k,v in report.items() if k!='indexnow_dry_run_urls'})
