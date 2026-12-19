// Pass two local ByteNoise docs folders, then optional Playwright module and browser paths.
// PR #17 base bc1230e9cc3180f88009b1b11c015fc5b915983b
// PR #17 head e824ae2c4d17e57024855c48ad1810f7e9f75e51
const { chromium } = require(process.argv[4] || 'playwright');
const { resolve } = require('node:path');
const { pathToFileURL } = require('node:url');
const { readFile } = require('node:fs/promises');
const assert = require('node:assert/strict');

async function compare(browser, folder, version, width) {
  const page = await browser.newPage({offline: true, acceptDownloads: true,
    viewport:{width, height:920}, locale:'en-US', permissions:[]});
  page.setDefaultTimeout(7500);
  const errors = [];
  page.on('pageerror', e => errors.push(e.message));
  const get = id => page.locator('#'+id);
  await page.goto(pathToFileURL(resolve(folder, 'index.html')).href);
  const input = Buffer.from([0x41, 0x0d, 0x0a, 0x42]);
  await get('file').setInputFiles({name:'two-lines.txt',mimeType:'text/plain',buffer:input});
  await page.getByText('File loaded', {exact:true}).waitFor();
  await get('convert').click();
  assert.ok((await get('output').inputValue()).length);
  await get('swap').click();
  await page.locator('input[value="decode"]').check({force:true});
  await get('convert').click();
  assert.equal(await get('output').inputValue(), 'A\nB');
  const [file] = await Promise.all([page.waitForEvent('download'), get('download').click()]);
  const bytes = await readFile(await file.path());
  await get('input').fill('Edited');
  const stale = Boolean((await get('output').inputValue()).length);
  const expected = version === 'before' ? Buffer.from([0x41, 0x0a, 0x42]) : input;
  assert.deepEqual(bytes, expected);
  assert.equal(stale, version === 'before');
  const extra = [];
  page.on('download', d => extra.push(d));
  if (version === 'before') {
    const [old] = await Promise.all([page.waitForEvent('download'), get('download').click()]);
    assert.deepEqual(await readFile(await old.path()), bytes);
  } else {
    await get('download').click();
    await page.getByText('Nothing to download', {exact:true}).waitFor();
  }
  assert.equal(extra.length, version === 'before' ? 1 : 0);
  assert.deepEqual(errors, []);
  console.log([version,width,input.toString('hex'),bytes.toString('hex'),stale,extra.length].join(','));
  await page.close();
}

async function run() {
  assert.ok(process.argv[2] && process.argv[3], 'Supply the base and proposed docs directories');
  const browser = await chromium.launch({executablePath:process.argv[5], headless:true});
  try {
    console.log('build,width,input_hex,download_hex,old_output_visible_after_edit,downloads_after_edit');
    for (const width of [390,1440]) {
      await compare(browser,process.argv[2],'before',width);
      await compare(browser,process.argv[3],'after',width);
    }
  } finally { await browser.close(); }
}
run().catch(e=>{console.error(e);process.exitCode=1;});
