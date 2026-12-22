"""Fail-closed FAST/FULL policy; cache never constitutes validation proof."""
import datetime,hashlib,json,re,html
from urllib.parse import unquote
from pathlib import Path,PurePosixPath
ARTICLE=re.compile(r'^content/(?:(?:hr|de)/)?news/(?:[^/]+/)*[^/]+\.md$')
IMAGE=re.compile(r'^static/(?:images/.*|[^/]+)\.(?:png|webp|jpg|jpeg)$',re.I)
DATED_ARTICLE=re.compile(r'^content/(?:(?:hr|de)/)?news/\d{4}/\d{2}/\d{2}/[a-z0-9-]+\.md$')
EDITORIAL_FIELDS={'title','description','summary','editorial_source','source_url',
                  'image_alt','localization_review_sha256','lastmod'}

def article_parts(data):
 """Only unambiguous single-line YAML front matter is eligible for an edit."""
 text=data.decode('utf-8-sig')
 match=re.match(r'\A---\r?\n(.*?)\r?\n---[ \t]*\r?\n(.*)\Z',text,re.S)
 if not match:raise ValueError('Missing front matter')
 fields={}
 for line in match[1].splitlines():
  key,value=re.fullmatch(r'([A-Za-z_][A-Za-z0-9_-]*):[ \t]*(.*)',line).groups()
  if key in fields:raise ValueError('Duplicate metadata')
  if not value or value.startswith(('|','>','&','*','!','{')):raise ValueError('Ambiguous metadata')
  fields[key]=value
 return fields,match[2]

def editorial_edit_allowed(path,before,after,before_mode,after_mode):
 """Compare trusted Git blobs, allowing only reviewed editorial fields and prose."""
 if not DATED_ARTICLE.fullmatch(path) or before_mode!=after_mode or after_mode!='100644':
  return False
 try:
  old,old_body=article_parts(before);new,new_body=article_parts(after)
  for field in ('slug','date','translationKey'):
   if not old.get(field) or old[field]!=new.get(field):return False
  for fields in (old,new):
   if fields.get('draft','false').lower()!='false':return False
  if {k:v for k,v in old.items() if k not in EDITORIAL_FIELDS}!={k:v for k,v in new.items() if k not in EDITORIAL_FIELDS}:return False
  # Quoted scalar or plain single-line value without YAML control syntax.
  for key in EDITORIAL_FIELDS:
   if old.get(key)==new.get(key):continue
   value=new.get(key)
   if value is None:return False
   if value.startswith('"'):
    if not isinstance(json.loads(value),str):return False
    decoded=json.loads(value)
   elif value.startswith("'"):
    if not re.fullmatch(r"'(?:[^']|'')*'",value):return False
    decoded=value[1:-1].replace("''","'")
   elif re.search(r'[:#\[\]{}&*!>|]',value):return False
   else:decoded=value
   if re.search(r'<\s*/?\s*(?:script|style|iframe|object|embed|form|svg|math|template)\b',html.unescape(decoded),re.I):return False
   if key=='source_url' and decoded and not re.fullmatch(r'https?://[^\s]+',decoded):return False
  # Changed markup, shortcode, or active URL scheme requires FULL.
  if old_body!=new_body and re.search(r'<\s*/?\s*(?:script|style|iframe|object|embed|form|svg|math|template)\b',old_body+new_body,re.I):return False
  def structural(body):
   # These elements already exist in the approved editorial template.
   body=re.sub(r'<!-- Urednički izvori \(ne prikazuju se u tekstu\):(?:(?!-->|<!--|--!>).)*-->', '',body,flags=re.S)
   body=re.sub(r'\{\{< support[12] >\}\}', '',body)
   footer='<small style="color:#757575; font-size:12px; font-weight:400; font-style:normal;">'
   body=re.sub(re.escape(footer)+r'(?:(?!<).)*</small>', '',body,flags=re.S)
   decoded=unquote(html.unescape(body))
   return re.findall(r'<[^>]*>|\{\{.*?\}\}|\b(?:javascript|vbscript|data|file):[^\s)]*',decoded,re.I|re.S)
  return structural(old_body)==structural(new_body)
 except (AttributeError,UnicodeError,ValueError,TypeError):
  return False

def mode_for_changes(changes,full):
 if not full.get('success'):return 'FULL'
 if not full.get('protected_fingerprint_matches'):return 'FULL'
 # A proof is bound to protected bytes, not to a 24-hour clock.
 if full.get('newer_matching_full_failed'):return 'FULL'
 if not changes:return 'FULL'
 if len({x['path'] for x in changes})!=len(changes):return 'FULL'
 for row in changes:
  path=row['path'];parts=PurePosixPath(path).parts
  if '..' in parts or path.startswith('/') or '\\' in path:return 'FULL'
  if row['status']=='M':
   if not DATED_ARTICLE.fullmatch(path) or row.get('editorial_edit_verified') is not True:return 'FULL'
  elif row['status']!='A':return 'FULL'
  if not (ARTICLE.fullmatch(path) or IMAGE.fullmatch(path)):return 'FULL'
  if Path(path).name=='_index.md':return 'FULL'
 return 'FAST'
def verify_receipt(receipt,expected):
 for key in ('commit','tree','policy_fingerprint','file_manifest_sha256'):
  if not isinstance(expected.get(key),str) or not expected[key]:raise ValueError('Missing expected provenance: '+key)
  if receipt.get(key)!=expected.get(key):raise ValueError('Artifact provenance mismatch: '+key)
 if receipt.get('status')!='PASS' or receipt.get('linux') is not True:raise ValueError('Successful Linux validation required')
 if not receipt.get('all_critical_checks_passed'):raise ValueError('Critical checks missing')
 if receipt.get('source_changed'):raise ValueError('Source changed during validation')
 if expected.get('newer_matching_full_failed'):raise ValueError('Newer FULL failure blocks deploy')
 return True
def verify_artifact(directory,rows):
 root=Path(directory).resolve();wanted={r['path']:r for r in rows}
 if len(wanted)!=len(rows):raise ValueError('Duplicate artifact path')
 found={}
 for p in root.rglob('*'):
  if p.is_symlink():raise ValueError('Artifact symlink forbidden')
  if not p.is_file():continue
  if p.stat().st_nlink!=1:raise ValueError('Artifact hardlink forbidden')
  rel=p.relative_to(root).as_posix()
  if rel not in wanted:raise ValueError('Unexpected artifact file: '+rel)
  row=wanted[rel]
  if p.stat().st_size!=row['bytes'] or hashlib.sha256(p.read_bytes()).hexdigest()!=row['sha256']:raise ValueError('Artifact content mismatch: '+rel)
  found[rel]=True
 if set(found)!=set(wanted):raise ValueError('Missing artifact files')
 return True
