#!/usr/bin/env python3
"""Reproducible, stdlib-only release packaging. Run from any working directory."""
from __future__ import annotations
import gzip, hashlib, io, json, os, shutil, stat, tarfile, zipfile
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "build"
REL = OUT / "release"
SITE = OUT / "site"
APP = ROOT / "WordFit_Offline.html"
VERSION = (ROOT / "VERSION").read_text().strip()
BASE = f"WordFit-{VERSION}"
EPOCH = 1767225600
LICENSE = (ROOT / "LICENSE").read_bytes()
NOTICE = (ROOT / "NOTICE").read_bytes()
HTML = APP.read_bytes()
COMMON = {"WordFit_Offline.html": (HTML, 0o644), "LICENSE": (LICENSE, 0o644), "NOTICE": (NOTICE, 0o644)}
def zip_file(path: Path, files: dict) -> None:
    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for name, (data, mode) in sorted(files.items()):
            zi = zipfile.ZipInfo(name, (2026, 1, 1, 0, 0, 0))
            zi.create_system = 3
            zi.external_attr = (stat.S_IFREG | mode) << 16
            zi.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(zi, data, compresslevel=9)
def tar_bytes(files: dict) -> bytes:
    raw = io.BytesIO()
    with tarfile.open(fileobj=raw,mode="w",format=tarfile.USTAR_FORMAT) as t:
        for name, (data, mode) in sorted(files.items()):
            ti = tarfile.TarInfo(name)
            ti.size, ti.mode, ti.mtime = len(data), mode, EPOCH
            ti.uid = ti.gid = 0
            ti.uname = ti.gname = "root"
            t.addfile(ti, io.BytesIO(data))
    return gzip.compress(raw.getvalue(),compresslevel=9,mtime=0)
def ar_member(name: str,data: bytes) -> bytes:
    h=(f"{name+'/':<16}{0:<12}{0:<6}{0:<6}{'100644':<8}{len(data):<10}`\n").encode("ascii")
    assert len(h)==60
    return h+data+(b"\n" if len(data)%2 else b"")
def deb(path: Path) -> None:
    ctl=(f"Package: wordfit\nVersion: {VERSION}\nSection: utils\nPriority: optional\nArchitecture: all\n"
         "Maintainer: WillcolsonRx <170193733+WillcolsonRx@users.noreply.github.com>\nDepends: xdg-utils\n"
         "Description: Local-first Word form layout optimizer\n Open a self-contained browser utility for editable Word forms.\n").encode()
    files={"./usr/share/wordfit/WordFit_Offline.html":(HTML,0o644),
           "./usr/bin/wordfit":(b'#!/bin/sh\nexec xdg-open /usr/share/wordfit/WordFit_Offline.html\n',0o755),
           "./usr/share/applications/wordfit.desktop":(b"[Desktop Entry]\nName=WordFit\nComment=Adjust Word forms locally\nExec=wordfit\nIcon=wordfit\nTerminal=false\nType=Application\nCategories=Office;Utility;\n",0o644),
           "./usr/share/icons/hicolor/192x192/apps/wordfit.png":((ROOT/"assets/icon-192.png").read_bytes(),0o644),
           "./usr/share/doc/wordfit/copyright":(LICENSE+b"\n"+NOTICE,0o644)}
    sums="".join(hashlib.md5(data).hexdigest()+"  "+name.removeprefix("./")+"\n" for name,(data,_) in sorted(files.items())).encode()
    path.write_bytes(b"!<arch>\n"+ar_member("debian-binary",b"2.0\n")+ar_member("control.tar.gz",tar_bytes({"./control":(ctl,0o644),"./md5sums":(sums,0o644)}))+ar_member("data.tar.gz",tar_bytes(files)))
def main() -> None:
    for d in (REL,SITE):
        if d.exists(): shutil.rmtree(d)
        d.mkdir(parents=True)
    # Universal HTML (literally the source, without PWA registration or external assets).
    (REL/"WordFit_Offline.html").write_bytes(HTML)
    zip_file(REL/f"{BASE}-portable.zip",COMMON)
    win = {**COMMON,"Open WordFit.cmd":(b'@echo off\r\nstart "" "%~dp0WordFit_Offline.html"\r\n',0o644)}
    zip_file(REL/f"{BASE}-windows.zip",win)
    linux={**COMMON,"wordfit":(b'#!/bin/sh\nAPP_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)\nexec xdg-open "$APP_DIR/WordFit_Offline.html"\n',0o755)}
    (REL/f"{BASE}-linux.tar.gz").write_bytes(tar_bytes({f"{BASE}/{k}":v for k,v in linux.items()}))
    deb(REL/f"wordfit_{VERSION}_all.deb")
    plist=f'''<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict><key>CFBundleName</key><string>WordFit</string><key>CFBundleDisplayName</key><string>WordFit</string><key>CFBundleIdentifier</key><string>io.github.willcolsonrx.wordfit</string><key>CFBundleExecutable</key><string>WordFit</string><key>CFBundlePackageType</key><string>APPL</string><key>CFBundleShortVersionString</key><string>{VERSION}</string><key>CFBundleVersion</key><string>{VERSION}</string></dict></plist>'''.encode()
    mac={"WordFit.app/Contents/Info.plist":(plist,0o644),
         "WordFit.app/Contents/MacOS/WordFit":(b'#!/bin/sh\nHERE=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)\nexec /usr/bin/open "$HERE/../Resources/WordFit_Offline.html"\n',0o755),
         **{f"WordFit.app/Contents/Resources/{k}":v for k,v in COMMON.items()}}
    zip_file(REL/f"{BASE}-macos.zip",mac)
    # Installable PWA and self-hostable bundle. Offline download stays a pure single-file copy.
    for f in (ROOT/"assets").glob("icon-*.png"):
        shutil.copyfile(f,SITE/f.name)
    (SITE/"WordFit_Offline.html").write_bytes(HTML)
    (SITE/"LICENSE").write_bytes(LICENSE)
    (SITE/"NOTICE").write_bytes(NOTICE)
    manifest={"name":"WordFit – Word form optimizer","short_name":"WordFit","id":"./","start_url":"./","scope":"./","display":"standalone","background_color":"#f5f7fa","theme_color":"#2659d9","icons":[{"src":f"icon-{n}.png","sizes":f"{n}x{n}","type":"image/png","purpose":"any"} for n in (192,512)]}
    (SITE/"manifest.webmanifest").write_text(json.dumps(manifest,separators=(",",":"))+"\n",newline="\n")
    markup=HTML.decode()
    markup=markup.replace("</head>",'<link rel="manifest" href="./manifest.webmanifest"><link rel="icon" href="./icon-192.png"><link rel="apple-touch-icon" href="./icon-192.png"><meta name="theme-color" content="#2659d9">\n</head>',1)
    # Hosted download uses cached standalone HTML; original app retains its no-network behavior.
    markup=markup.replace('const originalHTML="<!doctype html>\\n"+document.documentElement.outerHTML;', 'const originalHTML="<!doctype html>\\n"+document.documentElement.outerHTML;\n$("offline").onclick=()=>{const a=document.createElement("a");a.href="./WordFit_Offline.html";a.download="WordFit_Offline.html";document.body.append(a);a.click();a.remove()};\nif("serviceWorker" in navigator && location.protocol!=="file:") navigator.serviceWorker.register("./sw.js").catch(()=>{});')
    assert "navigator.serviceWorker.register" in markup
    (SITE/"index.html").write_text(markup,newline="\n",encoding="utf-8")
    digest=hashlib.sha256(HTML).hexdigest()[:12]
    (SITE/"sw.js").write_text(f'''// Cache only app assets. Documents stay in browser memory.
const CACHE="wordfit-{VERSION}-{digest}";
const FILES=["./","./index.html","./WordFit_Offline.html","./manifest.webmanifest","./icon-192.png","./icon-512.png"];
self.addEventListener("install",e=>e.waitUntil(caches.open(CACHE).then(c=>c.addAll(FILES)).then(()=>self.skipWaiting())));
self.addEventListener("activate",e=>e.waitUntil(caches.keys().then(keys=>Promise.all(keys.filter(k=>k.startsWith("wordfit-")&&k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim())));
self.addEventListener("fetch",e=>{{
 const u=new URL(e.request.url),scope=new URL(self.registration.scope);
 if(e.request.method!=="GET"||u.origin!==scope.origin||!u.pathname.startsWith(scope.pathname))return;
 const known=FILES.some(p=>new URL(p,scope).pathname===u.pathname);
 if(!known)return;
 e.respondWith(caches.open(CACHE).then(async c=>{{
  const hit=await c.match(e.request,{{ignoreSearch:true}});if(hit)return hit;
  if(e.request.mode==="navigate")return (await c.match("./index.html"))||fetch(e.request);
  return fetch(e.request);
 }}));
}});
''',newline="\n",encoding="utf-8")
    zip_file(REL/f"{BASE}-web-pwa.zip",{f.name:(f.read_bytes(),0o644) for f in SITE.iterdir() if f.is_file()})
    (REL/"SHA256SUMS.txt").write_text("".join(f"{hashlib.sha256(f.read_bytes()).hexdigest()}  {f.name}\n" for f in sorted(REL.iterdir()) if f.is_file()),newline="\n")
    for p in sorted(REL.iterdir()): print(f"{p.name:48} {p.stat().st_size:8,d} bytes")
if __name__=="__main__": main()
