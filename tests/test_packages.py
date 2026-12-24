#!/usr/bin/env python3
import hashlib,io,json,tarfile,unittest,zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
REL=ROOT/'build/release'
V=(ROOT/'VERSION').read_text().strip()
APP=(ROOT/'WordFit_Offline.html').read_bytes()
class Packages(unittest.TestCase):
    def test_checksums(self):
        lines=(REL/'SHA256SUMS.txt').read_text().splitlines()
        self.assertEqual(len(lines),7)
        for line in lines:
            checksum,name=line.split('  ',1)
            self.assertEqual(hashlib.sha256((REL/name).read_bytes()).hexdigest(),checksum)
        self.assertEqual((REL/'WordFit_Offline.html').read_bytes(),APP)
    def test_zip_packages(self):
        for suffix,entry in [('portable','WordFit_Offline.html'),('windows','WordFit_Offline.html'),('macos','WordFit.app/Contents/Resources/WordFit_Offline.html'),('web-pwa','WordFit_Offline.html')]:
            with zipfile.ZipFile(REL/f'WordFit-{V}-{suffix}.zip') as z:
                self.assertIsNone(z.testzip())
                self.assertEqual(z.read(entry),APP)
                self.assertFalse(any(x.startswith('/') or '..' in Path(x).parts for x in z.namelist()))
                if suffix=='windows': self.assertIn('Open WordFit.cmd',z.namelist())
                if suffix=='macos': self.assertTrue((z.getinfo('WordFit.app/Contents/MacOS/WordFit').external_attr>>16)&0o111)
                if suffix=='web-pwa':
                    manifest=json.loads(z.read('manifest.webmanifest'))
                    self.assertEqual(manifest['display'],'standalone')
                    self.assertIn(b'serviceWorker.register',z.read('index.html'))
                    self.assertIn(b'Cache only app assets',z.read('sw.js'))
    def test_linux(self):
        with tarfile.open(REL/f'WordFit-{V}-linux.tar.gz') as t:
            self.assertEqual(t.extractfile(f'WordFit-{V}/WordFit_Offline.html').read(),APP)
            self.assertTrue(t.getmember(f'WordFit-{V}/wordfit').mode&0o111)
    def test_deb(self):
        data=(REL/f'wordfit_{V}_all.deb').read_bytes();self.assertEqual(data[:8],b'!<arch>\n')
        members={};p=8
        while p<len(data):
            header=data[p:p+60];name=header[:16].decode().strip().rstrip('/')
            size=int(header[48:58]);p+=60;members[name]=data[p:p+size];p+=size+(size%2)
        self.assertEqual(members['debian-binary'],b'2.0\n')
        with tarfile.open(fileobj=io.BytesIO(members['control.tar.gz'])) as t:
            self.assertIn(b'Architecture: all',t.extractfile('./control').read())
        with tarfile.open(fileobj=io.BytesIO(members['data.tar.gz'])) as t:
            self.assertEqual(t.extractfile('./usr/share/wordfit/WordFit_Offline.html').read(),APP)
            self.assertTrue(t.getmember('./usr/bin/wordfit').mode&0o111)
if __name__=='__main__':unittest.main()
