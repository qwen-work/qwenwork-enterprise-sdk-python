"""Dependency-free PEP 517 backend for this pure-Python distribution."""
from pathlib import Path
import base64, csv, hashlib, io, os, tarfile, zipfile, tomllib
ROOT = Path(__file__).parent
NAME = 'qwenwork_enterprise'
VERSION = tomllib.loads((ROOT / 'pyproject.toml').read_text())['project']['version']
DIST = f'{NAME}-{VERSION}.dist-info'
METADATA = f'Metadata-Version: 2.1\nName: qwenwork-enterprise\nVersion: {VERSION}\nSummary: QwenWork Enterprise Admin and App SDK\nRequires-Python: >=3.11\nLicense: Apache-2.0\nDescription-Content-Type: text/markdown\n\n'

def get_requires_for_build_wheel(config_settings=None):
    return []

def get_requires_for_build_sdist(config_settings=None):
    return []

def prepare_metadata_for_build_wheel(metadata_directory, config_settings=None):
    target = Path(metadata_directory) / DIST
    target.mkdir(parents=True, exist_ok=True)
    (target / 'METADATA').write_text(METADATA + (ROOT / 'README.md').read_text())
    return DIST

def build_wheel(wheel_directory, config_settings=None, metadata_directory=None):
    name = f'{NAME}-{VERSION}-py3-none-any.whl'
    out = Path(wheel_directory)
    out.mkdir(parents=True, exist_ok=True)
    files = {str(p.relative_to(ROOT / 'src')): p.read_bytes() for p in (ROOT / 'src').rglob('*') if p.is_file() and '__pycache__' not in p.parts and (p.suffix != '.pyc')}
    files[DIST + '/METADATA'] = (METADATA + (ROOT / 'README.md').read_text()).encode()
    files[DIST + '/WHEEL'] = b'Wheel-Version: 1.0\nGenerator: qwenwork-stdlib-backend\nRoot-Is-Purelib: true\nTag: py3-none-any\n'
    files[DIST + '/LICENSE'] = (ROOT / 'LICENSE').read_bytes()
    record = io.StringIO()
    writer = csv.writer(record, lineterminator='\n')
    for path, data in sorted(files.items()):
        writer.writerow((path, 'sha256=' + base64.urlsafe_b64encode(hashlib.sha256(data).digest()).rstrip(b'=').decode(), len(data)))
    writer.writerow((DIST + '/RECORD', '', ''))
    files[DIST + '/RECORD'] = record.getvalue().encode()
    with zipfile.ZipFile(out / name, 'w', zipfile.ZIP_DEFLATED) as z:
        for path, data in sorted(files.items()):
            info = zipfile.ZipInfo(path, date_time=(2020, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 420 << 16
            z.writestr(info, data)
    return name

def build_sdist(sdist_directory, config_settings=None):
    name = f'{NAME}-{VERSION}.tar.gz'
    out = Path(sdist_directory)
    out.mkdir(parents=True, exist_ok=True)
    allowed = {'src', 'scripts', 'tests', 'openapi', 'docs', 'examples'}
    with tarfile.open(out / name, 'w:gz') as tar:
        metadata = (METADATA + (ROOT / 'README.md').read_text()).encode()
        info = tarfile.TarInfo(f'{NAME}-{VERSION}/PKG-INFO')
        info.size = len(metadata)
        info.mode = 0o644
        tar.addfile(info, io.BytesIO(metadata))
        for p in sorted(ROOT.rglob('*')):
            rel = p.relative_to(ROOT)
            if not p.is_file() or '__pycache__' in p.parts or p.suffix == '.pyc':
                continue
            if rel.parts[0] not in allowed and str(rel) not in ('LICENSE', 'README.md', 'pyproject.toml', 'build_backend.py'):
                continue
            tar.add(p, arcname=f'{NAME}-{VERSION}/{rel}')
    return name
if __name__ == '__main__':
    import sys
    target = sys.argv[1] if len(sys.argv) > 1 else str(ROOT / 'dist')
    print(build_wheel(target))
    print(build_sdist(target))
