from pathlib import Path
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tarfile
import time

root = Path.cwd()
qa = root / '.qa-linux'
out = Path(os.environ['MA_QA_OUTPUT']).resolve()
assert sys.platform == 'linux'
assert os.environ['GITHUB_REF'] == 'refs/heads/qa/metaadvisor-slugs-96-2026-11-29'
start = time.monotonic()
subprocess.run([sys.executable, '-B', str(qa/'bench/full_reference_runner.py')], check=True)
full_seconds = time.monotonic()-start

def run(name, args):
    with (out/(name+'.log')).open('w', encoding='utf8') as log:
        subprocess.run([sys.executable, '-u', '-B', *args], check=True, stdout=log, stderr=subprocess.STDOUT)
    print(name, 'PASS', flush=True)

expected = json.loads((qa/'inventory-after.json').read_text(encoding='utf8'))
def sha(p):
    with p.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()
actual = {p.relative_to(root).as_posix():sha(p) for top in ('content','static')
          for p in (root/top).rglob('*') if p.is_file()}
assert actual == expected
later = json.loads((qa/'post-baseline-preservation.json').read_text(encoding='utf8'))
assert all(actual[x['combined_candidate_path']]==x['combined_sha256'] for x in later)

run('workflow-driver-tests',['-m','unittest','discover','-s','tools/editorial','-p','test_workflow_driver.py'])
run('release-policy-tests',['-m','unittest','discover','-s','tools/editorial','-p','test_release_policy.py'])
run('slug-route-validation',[str(qa/'validate-slugs.py')])

for name in ('approved-migration-and-rollback.json','cloudflare-bulk-301.csv','legacy-301-retarget-plan.csv'):
    shutil.copyfile(qa/name,out/name)
transition = out/'transition-pages'
shutil.copytree(out/'public',transition)
run('transition-stage',[str(qa/'stage-transition.py')])
run('transition-http',[str(qa/'verify-transition-http.py')])
archive = out/'qa-transition-site.tar.gz'
with tarfile.open(archive,'w:gz',format=tarfile.GNU_FORMAT) as tar:
    files = sorted(p for p in transition.rglob('*') if p.is_file())
    for p in files:
        assert not p.is_symlink() and p.stat().st_nlink==1
        tar.add(p,arcname=p.relative_to(transition).as_posix(),recursive=False)

native = json.loads((out/'NATIVE-MIGRATION-GATE.json').read_text())
assert native['specific_literal_paths_checked']==5
assert all(s['status']==200 and s['HTTP_SHA256_matches'] for s in native['specific_paths'])
report = {
    'status':'PASS','platform':sys.platform,'sha':os.environ['GITHUB_SHA'],
    'content_and_static_files_verified':len(actual),'unchanged_static_files':sum(x.startswith('static/') for x in actual),
    'later_files_preserved':len(later),'archive_sha256':sha(archive),'files_in_transition_archive':len(files),
    'full_seconds':round(full_seconds,2),'qa_script_seconds':round(time.monotonic()-start,2),
    'http':json.loads((out/'transition-http-verification.json').read_text()),
    'five_routes':native['specific_paths'],'deployed':False,'indexnow_sent':False,
}
(out/'QA-SLUGS-96-RESULT.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n',encoding='utf8')
print(json.dumps(report,ensure_ascii=False),flush=True)
