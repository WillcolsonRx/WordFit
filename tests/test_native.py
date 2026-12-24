#!/usr/bin/env python3
import hashlib,subprocess,zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
R=ROOT/'build/release'
v=(ROOT/'VERSION').read_text().strip()
for arch in ('x64','arm64'):
    for system,magic,ext in [('windows',b'MZ','.exe'),('linux',b'\x7fELF',''),('darwin',b'\xcf\xfa\xed\xfe','')]:
        p=R/f'WordFit-{v}-{system}-{arch}{ext}'
        assert p.read_bytes().startswith(magic),p
    with zipfile.ZipFile(R/f'WordFit-{v}-macos-{arch}.zip') as z:
        assert z.testzip() is None
        assert z.getinfo('WordFit.app/Contents/MacOS/WordFit').external_attr>>16 & 0o111
        assert z.read('WordFit.app/Contents/MacOS/WordFit')==(R/f'WordFit-{v}-darwin-{arch}').read_bytes()
for line in (R/'SHA256SUMS.txt').read_text().splitlines():
    sha,name=line.split('  ',1)
    assert hashlib.sha256((R/name).read_bytes()).hexdigest()==sha
print('All six binary headers, app bundles and release checksums verified.')
