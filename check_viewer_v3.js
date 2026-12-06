// Headless browser check: tabs, tap, zoom, full screen. Serve this folder first: python -m http.server 8000
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 900, height: 800 } });
  const errs = [];
  p.on('pageerror', e => errs.push(e.message));
  p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await p.goto('http://localhost:8000/index.html', { waitUntil: 'networkidle' });
  await p.waitForTimeout(1200);
  const tabsCount = await p.$$eval('#tabs button', x => x.length);
  const first = await p.textContent('#desc');
  // tap canvas (no drag) -> should move to next diagram
  const box = await p.locator('#c').boundingBox();
  await p.mouse.click(box.x + box.width / 2, box.y + box.height / 2);
  await p.waitForTimeout(300);
  const afterTap = await p.textContent('#desc');
  // zoom in with the button and with the wheel
  await p.click('#zoom-in');
  await p.mouse.move(box.x + 20, box.y + 20);
  await p.mouse.wheel(0, -120);
  await p.waitForTimeout(200);
  // full screen toggle
  await p.click('#fullscreen').catch(() => {});
  await p.waitForTimeout(300);
  const fs = await p.evaluate(() => !!document.fullscreenElement);
  await p.screenshot({ path: '/tmp/viewer_v3.png' });
  console.log('tabs:', tabsCount, '| tap changed diagram:', first !== afterTap, '| fullscreen entered:', fs);
  console.log('errors:', errs.length ? errs.join('; ') : 'none');
  await b.close();
})().catch(e => { console.log('FAILED', e.message); process.exit(1); });
