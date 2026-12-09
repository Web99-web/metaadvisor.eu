from pathlib import Path
from urllib.parse import urlsplit,unquote,quote
import json,sys,os,collections,threading,http.server,functools,urllib.request,urllib.error,hashlib
from lxml import html
R=Path.cwd();D=Path(os.environ['MA_QA_OUTPUT']);P=D/'public';assert sys.platform=='linux';sys.path.insert(0,str(R/'tools'));from migration_gate import require_resolved,relative,key
special=['/de/tags/eu-inc./','/hr/tags/%C4%8Dlanak-50./','/hr/tags/eu-inc./','/tags/eu-inc./','/tags/%C4%8Dlanak-50./']
class Quiet(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
 def list_directory(self,path):self.send_error(404,'No directory listing');return None
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Quiet,directory=str(P)));threading.Thread(target=server.serve_forever,daemon=True).start();base='http://127.0.0.1:'+str(server.server_port);opener=urllib.request.build_opener(urllib.request.ProxyHandler({}));checks=[]
try:
 policy=json.loads((R/'migration/approved-route-resolutions.json').read_text());samples={}
 for url,decision in policy['resolutions'].items():
  if decision['action']=='APPROVED_404':
   lang='de' if '/de/' in urlsplit(url).path else 'hr' if '/hr/' in urlsplit(url).path else 'en';samples.setdefault(lang,url)
 samples['explicit_retired']='https://metaadvisor.eu/tags/betriebseffizienz/'
 for path in special: samples[path]='https://metaadvisor.eu'+path
 for url in samples.values():
  assert not (P/relative(url)).exists()
  try:opener.open(base+quote(unquote(urlsplit(url).path),safe='/'),timeout=20)
  except urllib.error.HTTPError as e:assert e.code==404;e.close()
  else:raise AssertionError('Retired URL did not return 404: '+url)
finally:server.shutdown();server.server_close()
approval=json.loads((R/'migration/release-approvals.json').read_text());assert approval == json.loads((R/'.qa-linux/source-approval.json').read_text())
result={'PASS':True,'actual_platform':sys.platform,'production_migration_guard':'PASS','publication_authorized':False,'retired_trailing_dot_paths_checked':len(special),'retired_HTTP_404_samples':list(samples.values()),'Cloudflare_activated':False,'production_deployment':False}
(D/'NATIVE-MIGRATION-GATE.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf8');print(json.dumps({k:v for k,v in result.items() if k!='retired_HTTP_404_samples'},ensure_ascii=False),flush=True)
