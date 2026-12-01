const { chromium } = require('playwright');
const OUT = process.env.OUT; const B = 'http://localhost:8001';
const HIDE = '.notif-stack, button.fixed.top-3, a.fixed.bottom-4, section.fixed.top-20 { display:none !important }';
const FIXTXT = () => { const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); let n; while ((n = w.nextNode())) { if (n.nodeValue.includes('localhost:8001')) n.nodeValue = n.nodeValue.replace(/https?:\/\/localhost:8001\//g, 'veddi.com.br/'); } };
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1440, height: 900 }, locale: 'pt-BR', deviceScaleFactor: 1 }); const p = await ctx.newPage();
  await p.goto(B + '/admin/login'); await p.fill('input[type=email]', 'marina@saboradacasa.demo'); await p.fill('input[type=password]', 'demo1234');
  await Promise.all([p.waitForLoadState('networkidle'), p.click('button[type=submit]')]); await p.waitForTimeout(1200);
  const go = async (url) => { await p.goto(B + url, { waitUntil: 'networkidle' }).catch(() => null); await p.waitForTimeout(1400); await p.addStyleTag({ content: HIDE }); await p.evaluate(FIXTXT); };
  const clip = async (n, x, y, w, h) => { await p.screenshot({ path: `${OUT}/${n}.png`, clip: { x, y, width: w, height: h } }); console.log('ok', n); };
  const scrollTo = async (text, off = 24) => { await p.evaluate(([t, off]) => { const el = [...document.querySelectorAll('h1,h2,h3,h4,p,span,div')].find(e => e.children.length === 0 && e.textContent.trim().startsWith(t)); if (el) { window.scrollTo(0, window.scrollY + el.getBoundingClientRect().top - off); } return !!el; }, [text, off]); await p.waitForTimeout(700); };

  await go('/admin/users'); await clip('equipe-usuarios', 256, 0, 1184, 720);
  await go('/admin/branches/11/service-charges'); await clip('pdv-taxas', 256, 0, 1184, 640);
  await go('/admin/coupons'); await scrollTo('Cupons de Desconto', 0); await p.evaluate(() => window.scrollTo(0, 430)); await p.waitForTimeout(500); await clip('cupons', 256, 0, 1184, 380);
  await go('/admin/reports/sold-items'); await scrollTo('Vendas por dia', 60); await clip('itens-graficos', 256, 0, 1184, 900);
  await go('/admin/reports/sold-items'); await scrollTo('Ranking de produtos', 60); await clip('itens-ranking', 256, 0, 1184, 700);
  // card da marca no dashboard (link do chat)
  await go('/admin/dashboard');
  const box = await p.evaluate(() => { const el = [...document.querySelectorAll('*')].find(e => e.children.length === 0 && e.textContent.includes('Link do chat de pedidos')); if (!el) return null; let a = el; while (a && a.getBoundingClientRect().height < 260) a = a.parentElement; a.scrollIntoView({ block: 'start' }); window.scrollBy(0, -30); const r = a.getBoundingClientRect(); return { x: r.x, y: r.y, w: r.width, h: r.height }; });
  await p.waitForTimeout(600); console.log(box);
  const r = await p.evaluate(() => { const el = [...document.querySelectorAll('*')].find(e => e.children.length === 0 && e.textContent.includes('Link do chat de pedidos')); let a = el; while (a && a.getBoundingClientRect().height < 260) a = a.parentElement; const q = a.getBoundingClientRect(); return { x: q.x, y: q.y, w: q.width, h: q.height }; });
  await clip('link-card', r.x - 8, r.y - 8, r.w + 16, r.h + 16);
  // status + pagamento do pedido (sem o mapa)
  await go('/admin/orders/522');
  const pr = await p.evaluate(() => { const find = (t) => [...document.querySelectorAll('*')].find(e => e.children.length === 0 && e.textContent.trim() === t); const a = find('Atualizar status'), c = find('Pagamento'); const up = (el) => { let x = el; while (x && x.getBoundingClientRect().height < 120) x = x.parentElement; return x; }; const A = up(a), C = up(c); A.scrollIntoView({ block: 'start' }); window.scrollBy(0, -20); const ra = A.getBoundingClientRect(), rc = C.getBoundingClientRect(); return { x: Math.min(ra.x, rc.x), y: ra.y, w: Math.max(ra.right, rc.right) - Math.min(ra.x, rc.x), h: rc.bottom - ra.y }; });
  await p.waitForTimeout(500);
  const pr2 = await p.evaluate(() => { const find = (t) => [...document.querySelectorAll('*')].find(e => e.children.length === 0 && e.textContent.trim() === t); const up = (el) => { let x = el; while (x && x.getBoundingClientRect().height < 120) x = x.parentElement; return x; }; const A = up(find('Atualizar status')), C = up(find('Pagamento')); const ra = A.getBoundingClientRect(), rc = C.getBoundingClientRect(); return { x: Math.min(ra.x, rc.x), y: ra.y, w: Math.max(ra.right, rc.right) - Math.min(ra.x, rc.x), h: rc.bottom - ra.y }; });
  console.log(pr2);
  await clip('pagamentos-status', pr2.x - 10, pr2.y - 10, pr2.w + 20, pr2.h + 20);
  await b.close();
})();
