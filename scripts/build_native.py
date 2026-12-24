#!/usr/bin/env python3
"""Build pure-Go native desktop launchers; all packaging runs from the release root."""
import hashlib, os, shutil, subprocess, zipfile, stat
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
REL=ROOT/'build/release'
VERSION=(ROOT/'VERSION').read_text().strip()
GO=os.environ.get('GO','go')
REL.mkdir(parents=True,exist_ok=True)
def build(system,arch):
    suffix='.exe' if system=='windows' else ''
    name=f'WordFit-{VERSION}-{system}-{"x64" if arch=="amd64" else "arm64"}{suffix}'
    path=REL/name
    env={**os.environ,'GOOS':system,'GOARCH':arch,'CGO_ENABLED':'0'}
    subprocess.run([GO,'build','-trimpath','-ldflags',f'-s -w -X main.version={VERSION}','-o',str(path),'.'],cwd=ROOT,env=env,check=True)
    if system=='darwin':
        # Direct Mach-O and Finder-compatible app bundle. Not Developer ID signed/notarized.
        bundle=f'WordFit-{VERSION}-macos-{"x64" if arch=="amd64" else "arm64"}.zip'
        plist=f'''<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict><key>CFBundleName</key><string>WordFit</string><key>CFBundleExecutable</key><string>WordFit</string><key>CFBundleIdentifier</key><string>io.github.willcolsonrx.wordfit</string><key>CFBundlePackageType</key><string>APPL</string><key>CFBundleShortVersionString</key><string>{VERSION}</string><key>CFBundleVersion</key><string>{VERSION}</string></dict></plist>'''
        files={'WordFit.app/Contents/MacOS/WordFit':(path.read_bytes(),0o755),
               'WordFit.app/Contents/Info.plist':(plist.encode(),0o644),
               'WordFit.app/Contents/Resources/LICENSE':((ROOT/'LICENSE').read_bytes(),0o644),
               'WordFit.app/Contents/Resources/NOTICE':((ROOT/'NOTICE').read_bytes(),0o644)}
        with zipfile.ZipFile(REL/bundle,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
            for name,(data,mode) in sorted(files.items()):
                i=zipfile.ZipInfo(name,(2026,1,1,0,0,0));i.create_system=3;i.external_attr=(stat.S_IFREG|mode)<<16;i.compress_type=zipfile.ZIP_DEFLATED
                z.writestr(i,data,compresslevel=9)
    print(path.name,path.stat().st_size)
for system in ('linux','darwin','windows'):
    for arch in ('amd64','arm64'):build(system,arch)
files=sorted(p for p in REL.iterdir() if p.is_file() and p.name!='SHA256SUMS.txt')
(REL/'SHA256SUMS.txt').write_text(''.join(f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}\n' for p in files),newline='\n')
