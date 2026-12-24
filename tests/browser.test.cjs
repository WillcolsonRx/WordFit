const {test}=require('node:test');
const assert=require('node:assert/strict');
const {chromium}=require('playwright');
const path=require('node:path');
const {pathToFileURL}=require('node:url');
const fs=require('node:fs/promises');
const os=require('node:os');
const html=pathToFileURL(path.join(__dirname,'..','WordFit_Offline.html')).href;

test('sample conversion, download, native content controls, no network',async()=>{
  const browser=await chromium.launch({headless:true});
  const tmp=await fs.mkdtemp(path.join(os.tmpdir(),'wordfit-'));
  try {
    const page=await browser.newPage({acceptDownloads:true});
    const requests=[];
    page.on('request',r=>{if(/^https?:/.test(r.url()))requests.push(r.url())});
    await page.goto(html);
    await page.getByRole('button',{name:'Try a sample form'}).click();
    const btn=page.getByRole('button',{name:'Download .docx'});
    await btn.waitFor();
    const [download]=await Promise.all([page.waitForEvent('download'),btn.click()]);
    assert.equal(download.suggestedFilename(),'sample_form_WordFit.docx');
    const out=path.join(tmp,download.suggestedFilename());
    await download.saveAs(out);
    const data=Array.from(await fs.readFile(out));
    const result=await page.evaluate(async bytes=>{
      const entries=zipRead(new Uint8Array(bytes));
      const doc=parse(td.decode(await readEntry(entries.find(e=>e.name==='word/document.xml'))));
      return {expand:list(doc,'trHeight').every(e=>attr(e,'hRule')==='atLeast'),
        nrows:list(doc,'trHeight').length,controls:list(doc,'sdt').length,
        nowrap:list(doc,'noWrap').length,layout:attr(list(doc,'tblLayout')[0],'type')};
    },data);
    assert.equal(result.nrows,4);assert.equal(result.expand,true);
    assert.ok(result.controls>=5);assert.equal(result.nowrap,0);assert.equal(result.layout,'fixed');
    assert.deepEqual(requests,[]);
    console.log('Sample result:',await page.locator('.stats').innerText());
    // A converted document with the defaults should not acquire duplicate controls.
    await page.locator('#clear').click();await page.locator('#file').setInputFiles(out);
    await page.getByRole('button',{name:'Download .docx'}).waitFor();
    assert.match(await page.locator('.file-meta').innerText(),/Already compatible/);
    // Batch processing preserves an error for malformed input while converting a valid one.
    await page.locator('#clear').click();
    await page.locator('#file').setInputFiles([{name:'legacy.doc',mimeType:'application/msword',buffer:Buffer.from('{\\rtf1 text}')},{name:'good.docx',mimeType:'application/vnd.openxmlformats-officedocument.wordprocessingml.document',buffer:Buffer.from(data)}]);
    await page.getByRole('button',{name:'Download .docx'}).waitFor();
    assert.match(await page.locator('.warning.error').innerText(),/Legacy/);
    assert.deepEqual(requests,[]);
  } finally {await browser.close();await fs.rm(tmp,{recursive:true,force:true});}
});
