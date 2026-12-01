const { chromium } = require('playwright');
const OUT = process.env.OUT; const B = 'http://localhost:8001';
const HIDE = '.notif-stack, button.fixed.top-3, a.fixed.bottom-4, section.fixed.top-20 { display:none !important }';
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1440, height: 900 }, locale: 'pt-BR' }); const p = await ctx.newPage();
  await p.goto(B + '/admin/login'); await p.fill('input[type=email]', 'marina@saboradacasa.demo'); await p.fill('input[type=password]', 'demo1234');
  await Promise.all([p.waitForLoadState('networkidle'), p.click('button[type=submit]')]); await p.waitForTimeout(1200);
  await p.goto(B + '/admin/coupons', { waitUntil: 'networkidle' }); await p.waitForTimeout(1400); await p.addStyleTag({ content: HIDE });
  await p.evaluate(() => window.scrollTo(0, 560));
  await p.waitForTimeout(600);
  await p.screenshot({ path: `${OUT}/cupons.png`, clip: { x: 256, y: 0, width: 1184, height: 790 } }); console.log('ok');
  await b.close();
})();
