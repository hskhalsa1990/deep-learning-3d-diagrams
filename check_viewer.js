// Headless browser check for index.html. Serve this folder first: python -m http.server 8000
const { chromium } = require('playwright')  // npm install playwright && npx playwright install chromium;
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 900, height: 900 } });
  const errors = [];
  page.on('pageerror', e => errors.push('pageerror: ' + e.message));
  page.on('console', m => { if (m.type() === 'error') errors.push('console: ' + m.text()); });
  await page.goto('http://localhost:8000/index.html', { waitUntil: 'networkidle' });
  await page.waitForTimeout(1500);
  const status = await page.textContent('#status');
  const tabs = await page.$$eval('#tabs button', bs => bs.map(b => b.textContent));
  console.log('STATUS:', status);
  console.log('TABS:', tabs.length, tabs.join(', '));
  // click a second tab and confirm the description changes
  const before = await page.textContent('#desc');
  if (tabs.length > 1) {
    await page.click('#tabs button:nth-child(2)');
    await page.waitForTimeout(400);
  }
  const after = await page.textContent('#desc');
  console.log('DESC changes on tab click:', before !== after);
  // drag to rotate
  const box = await page.locator('#c').boundingBox();
  await page.mouse.move(box.x + box.width / 2, box.y + box.height / 2);
  await page.mouse.down();
  await page.mouse.move(box.x + box.width / 2 + 80, box.y + box.height / 2, { steps: 8 });
  await page.mouse.up();
  await page.screenshot({ path: '/tmp/viewer.png' });
  console.log('ERRORS:', errors.length ? errors.join(' | ') : 'none');
  await browser.close();
})().catch(e => { console.log('FAILED', e.message); process.exit(1); });
