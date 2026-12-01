const { chromium } = require('playwright');
const OUT = process.env.OUT; const B = 'http://localhost:8001';
const HIDE = '.notif-stack, button.fixed.top-3, a.fixed.bottom-4 { display:none !important }';
const HIDE_POP = HIDE + ' section.fixed.top-20 { display:none !important }';
const FIXTXT = () => { const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); let n; while ((n = w.nextNode())) { if (n.nodeValue.includes('localhost:8001')) n.nodeValue = n.nodeValue.replace(/https?:\/\/localhost:8001\//g, 'veddi.com.br/'); } };
(async () => {
  const b = await chromium.launch();
  const ctxs = {};
  const sess = async (email, vp = { width: 1440, height: 900 }, dsf = 1) => {
    const key = email + vp.width + dsf;
    if (ctxs[key]) return ctxs[key];
    const ctx = await b.newContext({ viewport: vp, locale: 'pt-BR', deviceScaleFactor: dsf }); const p = await ctx.newPage();
    if (email) { await p.goto(B + '/admin/login'); await p.fill('input[type=email]', email); await p.fill('input[type=password]', 'demo1234');
      await Promise.all([p.waitForLoadState('networkidle'), p.click('button[type=submit]')]); await p.waitForTimeout(1200); }
    return (ctxs[key] = p);
  };
  const go = async (p, url, css = HIDE_POP) => { await p.goto(B + url, { waitUntil: 'networkidle' }).catch(() => null); await p.waitForTimeout(1400); await p.addStyleTag({ content: css }); await p.evaluate(FIXTXT); };
  const out = (n) => `${OUT}/${n}.png`;
  const side = { x: 256, y: 0, w: 1184, h: 900 };
  const clipShot = async (p, n, c = side) => { await p.screenshot({ path: out(n), clip: { x: c.x, y: c.y, width: c.w, height: c.h } }); console.log('ok', n); };
  const scroll = async (p, y) => { await p.evaluate((y) => window.scrollTo(0, y), y); await p.waitForTimeout(600); };

  const m = await sess('marina@saboradacasa.demo');
  await go(m, '/admin/products'); await scroll(m, 600); await clipShot(m, 'cardapio-produtos');
  await go(m, '/admin/dashboard'); await scroll(m, 800); await clipShot(m, 'dashboard-resumo');
  await go(m, '/admin/dashboard'); await scroll(m, 820);
  { const card = m.locator('div:has(> div:has-text("Link do chat de pedidos"))').first(); }
  await go(m, '/admin/orders/report'); await clipShot(m, 'relatorio-pedidos', { x: 256, y: 0, w: 1184, h: 760 });
  await go(m, '/admin/stock'); await scroll(m, 430); await clipShot(m, 'estoque');
  await go(m, '/admin/branches/11/delivery'); await clipShot(m, 'entrega-bairros', { x: 256, y: 0, w: 1184, h: 700 });
  await go(m, '/admin/branches/11/payments'); await clipShot(m, 'pagamentos-formas', { x: 256, y: 0, w: 1184, h: 900 });
  await go(m, '/admin/orders/522'); await clipShot(m, 'pagamentos-pedido', { x: 256, y: 380, w: 1184, h: 520 });
  await go(m, '/admin/wallet'); await clipShot(m, 'carteira-extrato', { x: 256, y: 0, w: 1184, h: 760 });
  await go(m, '/admin/settings'); await clipShot(m, 'link-configuracoes', { x: 256, y: 0, w: 1184, h: 760 });
  await go(m, '/admin/coupons'); await scroll(m, 360); await clipShot(m, 'cupons', { x: 256, y: 0, w: 1184, h: 560 });
  await go(m, '/admin/branches/11/pauses'); await clipShot(m, 'pausas-feriados', { x: 256, y: 0, w: 1184, h: 760 });
  await go(m, '/admin/products/pauses'); await clipShot(m, 'pausar-produtos');
  await go(m, '/admin/reports/sold-items'); await scroll(m, 1000); await clipShot(m, 'itens-graficos');
  await go(m, '/admin/reports/sold-items'); await scroll(m, 1900); await clipShot(m, 'itens-ranking');
  await go(m, '/admin/users'); await clipShot(m, 'equipe-usuarios', { x: 256, y: 0, w: 1184, h: 640 });
  await go(m, '/admin/roles'); await clipShot(m, 'equipe-tipos', { x: 256, y: 0, w: 1184, h: 900 });
  await go(m, '/admin/integrations'); await clipShot(m, 'marketplaces-integracoes', { x: 256, y: 0, w: 1184, h: 340 });
  await m.evaluate(() => { document.querySelectorAll('p').forEach(p => { if (p.textContent.includes('ainda não foi configurada na plataforma')) p.style.display = 'none'; }); });
  await go(m, '/admin/fiscal/notas'); await clipShot(m, 'fiscal-notas', { x: 256, y: 0, w: 1184, h: 900 });
  await go(m, '/admin/fiscal/configuracoes'); await clipShot(m, 'fiscal-dados', { x: 256, y: 0, w: 1184, h: 900 });
  await go(m, '/admin/fiscal/controle');
  await m.evaluate(() => { const i = document.querySelectorAll('input[type=date]'); if (i[0]) { i[0].value = '2026-11-25'; i[0].dispatchEvent(new Event('input', { bubbles: true })); i[0].dispatchEvent(new Event('change', { bubbles: true })); } });
  await m.waitForTimeout(1500);
  await clipShot(m, 'fiscal-controle', { x: 256, y: 0, w: 1184, h: 900 });
  await go(m, '/admin/pdv/report'); await clipShot(m, 'pdv-relatorio', { x: 256, y: 0, w: 1184, h: 900 });
  await go(m, '/admin/branches/11/service-charges'); await clipShot(m, 'pdv-taxas', { x: 256, y: 0, w: 1184, h: 560 });
  await go(m, '/admin/branches/11/tables'); await clipShot(m, 'pdv-mesas', { x: 256, y: 0, w: 1184, h: 460 });
  await go(m, '/admin/orders'); await m.click('button[title="Visualização em board"]'); await m.waitForTimeout(1500); await scroll(m, 560); await clipShot(m, 'aceite-kanban', { x: 256, y: 0, w: 1184, h: 560 });

  // Popover de aceite (close-up, 2x)
  const m2 = await sess('marina@saboradacasa.demo', { width: 1440, height: 900 }, 2);
  await go(m2, '/admin/dashboard', HIDE);
  await m2.locator('section.fixed.top-20').screenshot({ path: out('aceite-popover') }); console.log('ok aceite-popover');

  // PDV com caixa aberto
  const c = await sess('carlos@saboradacasa.demo');
  await go(c, '/admin/pdv'); await c.click('text=Venda Direta'); await c.waitForTimeout(2500); await c.addStyleTag({ content: HIDE_POP });
  await clipShot(c, 'pdv-terminal', { x: 256, y: 0, w: 1184, h: 900 });
  await go(c, '/admin/pdv/comandas'); await clipShot(c, 'pdv-comandas', { x: 256, y: 0, w: 1184, h: 520 });

  // Filas
  const k = await sess('bruna@saboradacasa.demo'); await go(k, '/admin/orders'); await clipShot(k, 'fila-cozinha');
  const bar = await sess('tiago@saboradacasa.demo'); await go(bar, '/admin/orders'); await clipShot(bar, 'fila-bar');
  const dl = await sess('diego@saboradacasa.demo'); await go(dl, '/admin/orders'); await clipShot(dl, 'fila-entrega');

  // Chat público
  const ch = await sess(null); await ch.goto(B + '/sabor-da-casa', { waitUntil: 'networkidle' }); await ch.waitForTimeout(1500);
  await ch.screenshot({ path: out('link-chat') }); console.log('ok link-chat');
  const mob = await sess(null, { width: 390, height: 844 }, 2); await mob.goto(B + '/sabor-da-casa', { waitUntil: 'networkidle' }); await mob.waitForTimeout(1200);
  await mob.click('text=Matriz — Centro'); await mob.waitForTimeout(2500); await mob.screenshot({ path: out('cardapio-chat') }); console.log('ok cardapio-chat');
  await b.close();
})();
