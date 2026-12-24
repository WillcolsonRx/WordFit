const {test} = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');
const script = fs.readFileSync(path.join(__dirname,'..','WordFit_Offline.html'),'utf8').split('<script>')[1].split('const configs=')[0];
const api = vm.runInNewContext(script+'\n({zipRead,zipWrite,fresh,readEntry,replaceEntry,crc,optimize})',{
  TextEncoder,TextDecoder,Uint8Array,Uint32Array,DataView,Blob,File,CompressionStream,DecompressionStream,performance
});
const enc = new TextEncoder(), dec = new TextDecoder();
const bytes = async arr => new Uint8Array(await api.zipWrite(arr).arrayBuffer());
test('CRC32 known standard vector', () => {
  assert.equal(api.crc(enc.encode('123456789')),0xcbf43926);
});
test('ZIP roundtrip preserves binary and Unicode entry names', async () => {
  const source = [api.fresh('word/document.xml','<root>hello</root>'),api.fresh('media/é.bin',new Uint8Array([0,255,8]))];
  const entries = api.zipRead(await bytes(source));
  assert.equal(entries[0].name,'word/document.xml');
  assert.equal(dec.decode(await api.readEntry(entries[0])),'<root>hello</root>');
  assert.equal(entries[1].name,'media/é.bin');
  assert.deepEqual(await api.readEntry(entries[1]),new Uint8Array([0,255,8]));
});
test('raw DEFLATE compression roundtrip',async()=>{
  const e=api.fresh('word/document.xml','x');
  const s='<p>'+('hello '.repeat(1000))+'</p>';
  await api.replaceEntry(e,s);
  assert.equal(e.method,8);
  assert.equal(dec.decode(await api.readEntry(api.zipRead(await bytes([e]))[0])),s);
});
test('malformed archive and duplicate names rejected',async()=>{
  assert.throws(()=>api.zipRead(enc.encode('not a ZIP')), /not a valid/i);
  const duplicate=await bytes([api.fresh('same','1'),api.fresh('same','2')]);
  assert.throws(()=>api.zipRead(duplicate),/duplicate/i);
});
test('encrypted and ZIP64-marked entries rejected',async()=>{
  const original=await bytes([api.fresh('x','abc')]);
  const central = new DataView(original.buffer).getUint32(original.length-6,true);
  const encrypted=original.slice();new DataView(encrypted.buffer).setUint16(central+8,1,true);
  assert.throws(()=>api.zipRead(encrypted),/encrypted/i);
  const zip64=original.slice();new DataView(zip64.buffer).setUint32(central+24,0xffffffff,true);
  assert.throws(()=>api.zipRead(zip64),/ZIP64/);
});
test('declared expansion limit and XML part limit enforced',async()=>{
  const e=api.fresh('huge','x');e.size=251*1024*1024;
  const bomb=await bytes([e]);
  assert.throws(()=>api.zipRead(bomb),/250 MB/);
  e.size=33*1024*1024;
  await assert.rejects(api.readEntry(e),/32 MB/);
});
test('legacy format, missing Word package, macro content rejected',async()=>{
  await assert.rejects(api.optimize(new File(['{\\rtf1 data}'],'legacy.doc'),{}),/Legacy/);
  await assert.rejects(api.optimize(new File([await bytes([api.fresh('x','a')])],'bad.docx'),{}),/not a Word/);
  const entries=['[Content_Types].xml','word/document.xml','word/vbaProject.bin'].map(k=>api.fresh(k,'x'));
  await assert.rejects(api.optimize(new File([await bytes(entries)],'macro.docx'),{}),/macro-enabled/);
});
