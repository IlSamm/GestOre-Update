// Browser E2E (Playwright/Chromium). Run via: python scripts/run_e2e.py [outdir]
const { chromium } = require('playwright');
const OUT = process.argv[2], URL = process.argv[3];
(async () => {
  const browser = await chromium.launch(); const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });
  const errors = []; page.on('pageerror', e => errors.push('pageerror ' + e.message)); page.on('console', m => { if (m.type() === 'error') errors.push('console ' + m.text()); });
  const log = (k, v) => console.log(k.padEnd(28), v);
  await page.goto(URL); await page.waitForSelector('[data-recipe="gear.spur"]');
  log('generators in rail', await page.locator('[data-recipe]').count());
  await page.click('[data-recipe="gear.spur"]');
  log('panel title', await page.textContent('#panelTitle'));
  log('param fields', await page.locator('#parameters label').count());
  await page.fill('#parameters input[aria-label="Denti"]', '24'); await page.locator('#parameters input[aria-label="Denti"]').dispatchEvent('change');
  await page.click('#generate');
  await page.waitForFunction(() => document.querySelector('#checks .check.ok, #checks .check.ko') && !document.querySelector('#generate').disabled, null, { timeout: 60000 });
  log('status', await page.textContent('#status'));
  log('checks', (await page.locator('#checks .check').allTextContents()).join(' | ').slice(0, 300));
  log('metrics', await page.textContent('#metrics'));
  log('stl enabled', !(await page.isDisabled('#stl')));
  const [dl] = await Promise.all([page.waitForEvent('download'), page.click('#three')]);
  log('download', dl.suggestedFilename());
  await page.selectOption('#printer', 'bambu-a1-mini');
  const [pl] = await Promise.all([page.waitForEvent('download'), page.click('#plateBtn')]);
  log('plate download', pl.suggestedFilename()); log('plate status', await page.textContent('#status'));
  await page.screenshot({ path: OUT + '/gear.png' });
  // save -> open roundtrip
  await page.fill('#name', 'Collaudo UI'); await page.locator('#name').dispatchEvent('change');
  await page.click('#save'); await page.waitForFunction(() => /Salvato · rev 1/.test(document.querySelector('#state').textContent), null, { timeout: 10000 });
  log('after save', await page.textContent('#state'));
  await page.click('[data-recipe="hinge.pip"]'); await page.click('#generate');
  await page.waitForFunction(() => /Controlli/.test(document.querySelector('#status').textContent) && !document.querySelector('#generate').disabled, null, { timeout: 60000 });
  log('hinge status', await page.textContent('#status'));
  log('hinge checks', (await page.locator('#checks .check').allTextContents()).slice(0, 4).join(' | '));
  await page.click('#explode'); await page.screenshot({ path: OUT + '/hinge.png' });
  await page.waitForTimeout(2600); log('autosave state', await page.textContent('#state'));
  page.on('dialog', d => d.dismiss());
  await page.click('#open'); await page.waitForSelector('.pitem'); log('projects listed', await page.locator('.pitem').count());
  await page.screenshot({ path: OUT + '/dialog.png' });
  await page.click('.pitem'); await page.waitForFunction(() => /rev 1/.test(document.querySelector('#state').textContent), null, { timeout: 10000 });
  log('reopened title', await page.textContent('#panelTitle'));
  log('reopened teeth', await page.inputValue('#parameters input[aria-label="Denti"]'));
  // cancel a slow job
  await page.click('[data-recipe="lattice.gyroid"]'); await page.selectOption('#parameters select', 'fine');
  await page.click('#generate'); await page.waitForSelector('#cancelJob:not([hidden])'); await page.keyboard.press('Escape');
  await page.waitForFunction(() => /annullat/i.test(document.querySelector('#status').textContent), null, { timeout: 120000 });
  log('cancel status', await page.textContent('#status'));
  // tablet layout
  await page.setViewportSize({ width: 1024, height: 768 }); await page.screenshot({ path: OUT + '/tablet.png' });
  const overflow = await page.evaluate(() => document.documentElement.scrollWidth > innerWidth);
  log('horizontal overflow 1024', overflow);
  log('errors', errors.length ? errors.join(' ; ') : 'none');
  await browser.close();
})().catch(e => { console.error('E2E FAIL', e.message); process.exit(1); });
