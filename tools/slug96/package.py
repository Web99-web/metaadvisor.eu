import argparse, hashlib, json, re, subprocess, tarfile
from pathlib import Path, PurePosixPath

BASE = '30fceec100a23b308f62c269f116e0591c047326'
TRANSITION = '3d40920554a4256de4115d7ca97cee46211e3000f80bc78d874fc612b26684fd'
SCRIPT = Path(__file__).parent

def require(ok, message):
    if not ok:
        raise ValueError(message)

def digest(data):
    return hashlib.sha256(data).hexdigest()

def file_digest(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()

INSTALL_FILES = {'.github/workflows/hugo.yml', '.github/workflows/slug96-pages.yml',
                 'tools/slug96/artifact-lock.json', 'tools/slug96/package.py'}

def source_fingerprint(raw):
    rows = [row for row in raw.split(b'\0')
            if row and row.split(b'\t', 1)[1].decode('utf8') not in INSTALL_FILES]
    return digest(b'\0'.join(rows) + b'\0')

def check_source(mode, raw, accepted):
    present = {row.split(b'\t', 1)[1].decode('utf8') for row in raw.split(b'\0') if row}
    require(INSTALL_FILES <= present, 'Missing temporary release files')
    current = source_fingerprint(raw)
    if current == accepted['baseline']:
        return 'baseline'
    if mode == 'rollback' and current == accepted['synchronized']:
        return 'synchronized'
    raise ValueError('Unapproved main source tree; rollback must preserve subsequent publications')

def members(tar_path):
    seen = set()
    with tarfile.open(tar_path, 'r|gz') as archive:
        for member in archive:
            name = member.name.removeprefix('./')
            parts = PurePosixPath(name)
            require(member.isfile() and parts.as_posix() == name and not parts.is_absolute()
                    and '..' not in parts.parts and '\\' not in name and name not in seen,
                    f'Unsafe or duplicate archive member: {name}')
            seen.add(name)
            yield name, archive.extractfile(member).read()

def fallback(data):
    text = data.decode('utf8')
    text, count = re.subn(r'<meta\s+name=(?:["\x27])?robots(?:["\x27])?\s+[^>]*>',
                         '<meta name="robots" content="noindex, follow">', text, count=1, flags=re.I)
    require(count == 1, 'Original robots rule not found')
    return re.sub(r'<link\b[^>]+\bhreflang\s*=[^>]*>', '', text, flags=re.I).encode('utf8')

def prepare(mode, inputs, output=None):
    lock = json.loads((SCRIPT/'artifact-lock.json').read_text(encoding='utf8'))
    tar = inputs/('qa-transition-site.tar.gz' if mode == 'transition' else 'qa-site.tar.gz')
    require(file_digest(tar) == (TRANSITION if mode == 'transition' else lock['production_tar']), 'Unexpected archive SHA-256')
    if mode == 'rollback':
        raw = (inputs/'verified-file-manifest.json').read_bytes()
        require(digest(raw) == lock['production_manifest'], 'Unexpected production manifest')
        receipt = (inputs/'release-receipt.json').read_bytes()
        require(digest(receipt) == lock['production_receipt'] and json.loads(receipt)['commit'] == BASE,
                'Unexpected production receipt')
        expected = {row['path']:row['sha256'] for row in json.loads(raw)}
        overlays = {row['old_path']:row for row in lock['rollback_fallbacks']}
        require(len(expected) == 41422 and len(overlays) == 96, 'Unexpected rollback scope')
    else:
        expected, overlays = None, {}
    if output:
        output.mkdir(parents=True, exist_ok=False)

    seen = set()
    def emit(name, data):
        require(name not in seen, f'Output collision: {name}')
        seen.add(name)
        if output:
            path = output/name
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open('xb') as f:
                f.write(data)
    for name, data in members(tar):
        if expected is not None:
            require(digest(data) == expected.get(name), f'Unexpected production file: {name}')
        emit(name, data)
        if name in overlays:
            row = overlays[name]
            derived = fallback(data)
            require(digest(derived) == row['sha256'], f'Unexpected fallback content: {name}')
            emit(row['new_path'], derived)
    if expected is not None:
        require(seen == set(expected) | {row['new_path'] for row in overlays.values()}, 'Incomplete rollback package')
    require(len(seen) == 41518, 'Incomplete output package')
    print(json.dumps({'status':'PASS','mode':mode,'files':len(seen),'builds':0,'archive_sha256':file_digest(tar)}))

if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('mode', choices=('transition','rollback'))
    p.add_argument('input', type=Path)
    p.add_argument('--output', type=Path)
    p.add_argument('--check-main', action='store_true')
    args = p.parse_args()
    if args.check_main:
        lock = json.loads((SCRIPT/'artifact-lock.json').read_text(encoding='utf8'))
        tree = subprocess.check_output(['git', 'ls-tree', '-rz', 'HEAD'])
        print(check_source(args.mode, tree, lock['source_trees']))
    prepare(args.mode, args.input, args.output)
