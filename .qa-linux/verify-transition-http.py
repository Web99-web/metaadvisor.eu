import os
from pathlib import Path
import csv,json,hashlib,threading
from urllib.parse import urlsplit, urlunsplit
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
import http.client
r=Path(os.environ['MA_QA_OUTPUT']).resolve()
m=json.loads((r/'transition-manifest.json').read_text())
with (r/'cloudflare-bulk-301.csv').open(newline='',encoding='utf8') as f: rows={urlsplit(x[0]).path:x for x in csv.reader(f)}
with (r/'legacy-301-retarget-plan.csv').open(newline='',encoding='utf8') as f:
 predecessor={urlsplit(x['source']).path:x for x in csv.DictReader(f)}
assert len(rows)==96 and len(predecessor)==46 and not rows.keys() & predecessor.keys()
s={'dir':r/'transition-pages','edge':False,'retargeted':False}
class Handler(BaseHTTPRequestHandler):
 def log_message(self,*x):pass
 def do_GET(self):
  req=urlsplit(self.path)
  row=rows.get(req.path)
  if s['edge'] and row:
   u=urlsplit(row[1])
   dest=urlunsplit((u.scheme,u.netloc,u.path,req.query if row[3]=='TRUE' else '',u.fragment))
   self.send_response(int(row[2]));self.send_header('Location',dest);self.end_headers();return
  if req.path in predecessor:
   item=predecessor[req.path]
   dest=item['replacement_target' if s['retargeted'] else 'current_target']
   self.send_response(301);self.send_header('Location',dest);self.end_headers();return
  f=s['dir']/req.path.lstrip('/')/'index.html'
  if not f.is_file():self.send_error(404);return
  self.send_response(200);self.send_header('Content-Type','text/html');self.end_headers();self.wfile.write(f.read_bytes())
srv=ThreadingHTTPServer(('127.0.0.1',0),Handler);threading.Thread(target=srv.serve_forever,daemon=True).start()
def call(path):
 c=http.client.HTTPConnection('127.0.0.1',srv.server_port,timeout=12)
 try:
  c.request('GET',path);resp=c.getresponse();return resp.status,resp.getheader('Location'),resp.read()
 finally:c.close()
results={}
try:
 for label,folder,active,retargeted in [
  ('transition-with-original-legacy','transition-pages',False,False),
  ('transition-with-retargeted-legacy','transition-pages',False,True),
  ('transition-with-all-rules','transition-pages',True,True),
  ('final-with-all-rules','public',True,True),
  ('rollback-fallback-restored','transition-pages',False,True),
  ('rollback-legacy-restored','transition-pages',False,False),
 ]:
  s.update(dir=r/folder,edge=active,retargeted=retargeted)
  for x in m['pairs']:
   old,new=x['old'],x['new']
   status,loc,body=call(urlsplit(new).path)
   assert status==200 and hashlib.sha256(body).hexdigest()==x['new_sha256']
   status,loc,body=call(urlsplit(old).path)
   if active:
    assert status==301 and loc==new
    assert call(urlsplit(old).path+'?ref=qa')[:2]==(301,new+'?ref=qa')
   else:
    assert status==200 and hashlib.sha256(body).hexdigest()==x['old_fallback_sha256']
  for source,item in predecessor.items():
   target=item['replacement_target' if retargeted else 'current_target']
   assert call(source)[:2]==(301,target)
   assert call(urlsplit(target).path)[0]==200
  results[label]={'old':301 if active else 200,'new':200,'pairs':96,'legacy_direct_pairs':46,'http_404':0}
finally:srv.shutdown();srv.server_close()
(r/'transition-http-verification.json').write_text(json.dumps(results,indent=2)+'\n',encoding='utf8')
print(json.dumps(results))
