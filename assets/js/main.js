// ── Navbar: menu mobile ──
const hamburger = document.getElementById('hamburger');
const mobileMenu = document.getElementById('mobile-menu');

if (hamburger && mobileMenu) {
  hamburger.addEventListener('click', () => {
    const isOpen = mobileMenu.classList.toggle('open');
    hamburger.classList.toggle('open', isOpen);
    hamburger.setAttribute('aria-expanded', isOpen);
  });

  // Fechar ao clicar em um link
  mobileMenu.querySelectorAll('a').forEach(link => {
    link.addEventListener('click', () => {
      mobileMenu.classList.remove('open');
      hamburger.classList.remove('open');
      hamburger.setAttribute('aria-expanded', false);
    });
  });
}

// ── FAQ accordion ──
document.querySelectorAll('.faq__question').forEach(button => {
  button.addEventListener('click', () => {
    const item = button.closest('.faq__item');
    const isOpen = item.classList.contains('open');

    // Fechar todos
    document.querySelectorAll('.faq__item.open').forEach(el => {
      el.classList.remove('open');
      el.querySelector('.faq__question').setAttribute('aria-expanded', 'false');
    });

    // Abrir o clicado (se estava fechado)
    if (!isOpen) {
      item.classList.add('open');
      button.setAttribute('aria-expanded', 'true');
    }
  });
});

// ── Fade-in com IntersectionObserver ──
const observer = new IntersectionObserver(
  (entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        entry.target.classList.add('visible');
        observer.unobserve(entry.target);
      }
    });
  },
  { threshold: 0.1, rootMargin: '0px 0px -40px 0px' }
);

document.querySelectorAll('.fade-in').forEach(el => observer.observe(el));

// ── Google Analytics 4 + consentimento (LGPD) ──
// Destino GA4 publicado no contêiner GTM-TS29GMG5 da Veddi.
const GA_MEASUREMENT_ID = 'G-C48NBDSG6E';

(() => {
  const CONSENT_KEY = 'veddi_analytics_consent';
  const DISABLE_FLAG = `ga-disable-${GA_MEASUREMENT_ID}`;
  const consentSettings = {
    ad_storage: 'denied',
    ad_user_data: 'denied',
    ad_personalization: 'denied',
  };

  if (!/^(www\.)?veddi\.com\.br$/i.test(window.location.hostname)) return;

  let analyticsEnabled = false;
  let googleTagLoaded = false;
  let lastFocusedElement = null;

  const readConsent = () => {
    try {
      return window.localStorage.getItem(CONSENT_KEY);
    } catch (_) {
      return null;
    }
  };

  const saveConsent = (value) => {
    try {
      window.localStorage.setItem(CONSENT_KEY, value);
    } catch (_) {
      // O bloqueio de storage não deve impedir a navegação pelo site.
    }
  };

  const gtag = function () {
    window.dataLayer = window.dataLayer || [];
    window.dataLayer.push(arguments);
  };

  const cleanUrl = (rawUrl) => {
    try {
      const url = new URL(rawUrl, window.location.origin);
      if (!/^https?:$/.test(url.protocol)) return url.protocol;
      return `${url.origin}${url.pathname}`;
    } catch (_) {
      return '';
    }
  };

  const currentPage = () => ({
    page_title: document.title,
    page_location: `${window.location.origin}${window.location.pathname}`,
    page_referrer: document.referrer ? cleanUrl(document.referrer) : '',
    page_path: window.location.pathname,
  });

  const loadGoogleTag = () => {
    if (googleTagLoaded) return;

    googleTagLoaded = true;
    window.dataLayer = window.dataLayer || [];

    gtag('consent', 'default', {
      analytics_storage: 'granted',
      ...consentSettings,
    });
    gtag('js', new Date());
    gtag('config', GA_MEASUREMENT_ID, {
      ...currentPage(),
      send_page_view: false,
      allow_google_signals: false,
      allow_ad_personalization_signals: false,
    });
    gtag('event', 'page_view', currentPage());

    const script = document.createElement('script');
    script.async = true;
    script.src = `https://www.googletagmanager.com/gtag/js?id=${encodeURIComponent(GA_MEASUREMENT_ID)}`;
    script.referrerPolicy = 'strict-origin-when-cross-origin';
    document.head.appendChild(script);
  };

  const deleteAnalyticsCookies = () => {
    document.cookie.split(';').forEach((cookie) => {
      const name = cookie.split('=')[0].trim();
      if (!/^_ga(?:_|$)/.test(name)) return;

      const expires = 'expires=Thu, 01 Jan 1970 00:00:00 GMT';
      document.cookie = `${name}=; ${expires}; path=/`;
      document.cookie = `${name}=; ${expires}; path=/; domain=.veddi.com.br`;
    });
  };

  const enableAnalytics = () => {
    if (analyticsEnabled) return;

    analyticsEnabled = true;
    window[DISABLE_FLAG] = false;
    if (googleTagLoaded) {
      gtag('consent', 'update', { analytics_storage: 'granted', ...consentSettings });
    } else {
      loadGoogleTag();
    }
  };

  const disableAnalytics = () => {
    analyticsEnabled = false;
    window[DISABLE_FLAG] = true;
    if (googleTagLoaded) {
      gtag('consent', 'update', { analytics_storage: 'denied', ...consentSettings });
    }
    deleteAnalyticsCookies();
  };

  const banner = document.createElement('section');
  banner.className = 'analytics-consent';
  banner.setAttribute('role', 'dialog');
  banner.setAttribute('aria-labelledby', 'analytics-consent-title');
  banner.hidden = true;
  banner.innerHTML = `
    <div class="analytics-consent__content">
      <div class="analytics-consent__copy">
        <h2 id="analytics-consent-title">Sua privacidade importa</h2>
        <p>Usamos cookies opcionais do Google Analytics para entender visitas e melhorar o site. Nenhum dado de analytics é enviado antes da sua autorização. <a href="/politica-privacidade.html#cookies-rastreamento">Saiba mais</a>.</p>
      </div>
      <div class="analytics-consent__actions">
        <button type="button" class="btn btn-ghost" data-analytics-reject>Recusar</button>
        <button type="button" class="btn btn-primary" data-analytics-accept>Aceitar analytics</button>
      </div>
    </div>`;
  document.body.appendChild(banner);

  const acceptButton = banner.querySelector('[data-analytics-accept]');
  const rejectButton = banner.querySelector('[data-analytics-reject]');

  const showBanner = () => {
    lastFocusedElement = document.activeElement;
    banner.hidden = false;
    requestAnimationFrame(() => banner.classList.add('is-visible'));
    acceptButton.focus();
  };

  const hideBanner = () => {
    banner.classList.remove('is-visible');
    window.setTimeout(() => {
      banner.hidden = true;
      if (lastFocusedElement instanceof HTMLElement) lastFocusedElement.focus();
    }, 200);
  };

  acceptButton.addEventListener('click', () => {
    saveConsent('granted');
    enableAnalytics();
    hideBanner();
  });

  rejectButton.addEventListener('click', () => {
    saveConsent('denied');
    disableAnalytics();
    hideBanner();
  });

  const legalNav = document.querySelector('.footer__col nav[aria-label="Links legais"]');
  if (legalNav) {
    const preferencesButton = document.createElement('button');
    preferencesButton.type = 'button';
    preferencesButton.className = 'analytics-preferences';
    preferencesButton.textContent = 'Preferências de cookies';
    preferencesButton.addEventListener('click', showBanner);
    legalNav.appendChild(preferencesButton);
  }

  document.addEventListener('click', (event) => {
    if (!analyticsEnabled || !googleTagLoaded) return;

    const target = event.target instanceof Element ? event.target : null;
    const link = target?.closest('a[href]');
    if (!link) return;

    const href = link.getAttribute('href') || '';
    let eventName = '';

    if (/app\.veddi\.com\.br\/cadastro/i.test(href)) eventName = 'signup_click';
    else if (/app\.veddi\.com\.br\/admin\/login/i.test(href)) eventName = 'login_click';
    else if (/^(https?:\/\/)?(wa\.me|api\.whatsapp\.com)/i.test(href)) eventName = 'whatsapp_click';
    else if (/^mailto:/i.test(href)) eventName = 'email_click';
    else if (/^\/modulos\//i.test(href)) eventName = 'module_click';
    else if (/^\/segmentos\//i.test(href)) eventName = 'segment_click';

    if (!eventName) return;

    const section = link.closest('header, main section, footer');
    gtag('event', eventName, {
      ...currentPage(),
      link_url: cleanUrl(href),
      link_text: (link.textContent || link.getAttribute('aria-label') || '').trim().slice(0, 80),
      cta_location: link.dataset.track || section?.id || section?.className?.toString().split(' ')[0] || 'page',
      transport_type: 'beacon',
    });
  });

  const consent = readConsent();
  if (consent === 'granted') enableAnalytics();
  else if (consent !== 'denied') showBanner();
})();

// ── Formatação em reais ──
const formatBRL = (value) => 'R$ ' + Math.round(value).toLocaleString('pt-BR');

// ── Simulador de comissão ──
(() => {
  const form = document.getElementById('calc-form');
  if (!form) return;

  const PLAN = 99;
  const revenue = form.querySelector('#calc-revenue');
  const rate = form.querySelector('#calc-rate');
  const share = form.querySelector('#calc-share');
  const out = (id) => form.querySelector(id);

  const update = () => {
    const fee = Number(revenue.value) * (Number(rate.value) / 100) * (Number(share.value) / 100);
    const save = Math.max(fee - PLAN, 0);
    out('#calc-revenue-out').textContent = formatBRL(revenue.value);
    out('#calc-rate-out').textContent = rate.value + '%';
    out('#calc-share-out').textContent = share.value + '%';
    out('#calc-fee').textContent = formatBRL(fee) + '/mês';
    out('#calc-veddi').textContent = formatBRL(PLAN) + '/mês';
    out('#calc-save').textContent = formatBRL(save) + '/mês';
  };

  [revenue, rate, share].forEach((input) => input.addEventListener('input', update));
  update();
})();

// ── Monte o seu plano ──
(() => {
  const form = document.getElementById('builder-form');
  if (!form) return;

  const BASE = 99;
  const EXTRA_BRANCH = 79;
  const POS = 60;
  const LABELS = {
    pdv: 'PDV', garcom: 'Garçom', fiscal: 'Módulo Fiscal', estoque: 'Estoque Geral', financeiro: 'Módulo Financeiro', totem: 'Totem',
  };
  const branchesInput = form.querySelector('#builder-branches');
  const posInput = form.querySelector('#builder-pos');
  const checks = [...form.querySelectorAll('input[name="addon"]')];
  const totalEl = document.getElementById('builder-total');
  const linesEl = document.getElementById('builder-lines');
  const warnEl = document.getElementById('builder-warn');

  const clamp = (input) => {
    const min = Number(input.min || 0);
    const max = Number(input.max || 999);
    const value = Math.round(Number(input.value) || min);
    input.value = Math.min(Math.max(value, min), max);
    return Number(input.value);
  };

  const line = (label, value, free = false) => {
    const li = document.createElement('li');
    if (free) li.className = 'is-free';
    const span = document.createElement('span');
    span.textContent = label;
    const strong = document.createElement('strong');
    strong.textContent = free ? 'Grátis' : formatBRL(value);
    li.append(span, strong);
    return li;
  };

  const update = () => {
    const branches = clamp(branchesInput);
    const pos = clamp(posInput);
    const on = Object.fromEntries(checks.map((c) => [c.value, c.checked]));
    const warnings = [];

    // Garçom e maquininha dependem do PDV na filial.
    if (on.garcom && !on.pdv) warnings.push('O Garçom requer o PDV.');
    if (pos > 0 && !on.pdv) warnings.push('A maquininha integrada requer o PDV.');

    const lines = [];
    let total = BASE + (branches - 1) * EXTRA_BRANCH;
    lines.push(line(`Plano Veddi (${branches} ${branches === 1 ? 'filial' : 'filiais'})`, total));

    checks.forEach((check) => {
      if (!check.checked) return;
      const key = check.value;
      const free = key === 'estoque' && on.pdv && on.fiscal;
      const value = free ? 0 : Number(check.dataset.price) * branches;
      total += value;
      const suffix = branches > 1 ? ` × ${branches}` : '';
      lines.push(line(LABELS[key] + suffix, value, free));
    });

    if (pos > 0) {
      total += pos * POS;
      lines.push(line(`Maquininha${pos > 1 ? ` × ${pos}` : ''}`, pos * POS));
    }

    totalEl.textContent = Math.round(total).toLocaleString('pt-BR');
    linesEl.replaceChildren(...lines);
    warnEl.hidden = warnings.length === 0;
    warnEl.textContent = warnings.join(' ');
  };

  form.addEventListener('click', (event) => {
    const button = event.target instanceof Element ? event.target.closest('[data-step]') : null;
    if (!button) return;
    const input = document.getElementById(button.dataset.target);
    input.value = Number(input.value || 0) + Number(button.dataset.step);
    update();
  });
  form.addEventListener('input', update);
  form.addEventListener('change', update);

  // /?filiais=N#montar-plano (links da página de redes) já abre com N filiais.
  const fromUrl = Number(new URLSearchParams(window.location.search).get('filiais'));
  if (Number.isInteger(fromUrl) && fromUrl > 1) branchesInput.value = fromUrl;
  update();
})();

// ── CTA fixo no celular (aparece depois do topo, some perto do CTA final) ──
(() => {
  const bar = document.getElementById('sticky-cta');
  const hero = document.querySelector('.hero');
  if (!bar || !hero || !('IntersectionObserver' in window)) return;

  const endTargets = [...document.querySelectorAll('.cta-banner, .footer')];
  let heroVisible = true;
  const endVisible = new Set();

  const render = () => {
    const consentOpen = !!document.querySelector('.analytics-consent:not([hidden])');
    const show = !heroVisible && endVisible.size === 0 && !consentOpen;
    bar.hidden = !show;
    document.body.classList.toggle('has-sticky-cta', show);
  };

  new IntersectionObserver(([entry]) => {
    heroVisible = entry.isIntersecting;
    render();
  }).observe(hero);

  const endObserver = new IntersectionObserver((entries) => {
    entries.forEach((entry) => (entry.isIntersecting ? endVisible.add(entry.target) : endVisible.delete(entry.target)));
    render();
  });
  endTargets.forEach((el) => endObserver.observe(el));

  document.addEventListener('click', () => window.setTimeout(render, 250));
})();

// ── WebMCP: ferramenta somente leitura para agentes de IA ──
// Registra os planos e preços públicos via navigator.modelContext.
// Falha em silêncio se a API não existir. Os dados entre os marcadores
// PLANS:START/END são gerados por scripts/build_ai.py — não editar à mão.
(() => {
  /* PLANS:START */
  const VEDDI_PLANS = {
    "currency": "BRL",
    "trial": "7 dias grátis, sem cartão de crédito",
    "activationFee": 99,
    "branchPrice": 79,
    "plans": [
      {
        "name": "Plano Veddi",
        "price": 99,
        "period": "mês",
        "type": "plano",
        "note": "1 filial inclusa e R$79/mês por filial a mais, sem limite. Pedidos ilimitados, sem comissão por pedido."
      },
      {
        "name": "PDV",
        "price": 99,
        "period": "mês por filial",
        "type": "add-on",
        "note": "Mesas, comandas, caixa e divisão de pagamento.",
        "url": "https://veddi.com.br/modulos/pdv.html"
      },
      {
        "name": "Módulo Garçom",
        "price": 99,
        "period": "mês por filial",
        "type": "add-on",
        "requires": "PDV",
        "note": "O garçom lança os pedidos na mesa pelo celular.",
        "url": "https://veddi.com.br/modulos/garcom.html"
      },
      {
        "name": "Módulo Fiscal",
        "price": 149,
        "period": "mês por filial",
        "type": "add-on",
        "note": "Emissão automática de NFC-e a cada pagamento confirmado.",
        "url": "https://veddi.com.br/modulos/nota-fiscal.html"
      },
      {
        "name": "Módulo Estoque Geral",
        "price": 49,
        "period": "mês por filial",
        "type": "add-on",
        "note": "Insumos, fichas técnicas, entrada por XML NF-e, lista de compras e CMV. Grátis na filial com PDV + Módulo Fiscal.",
        "url": "https://veddi.com.br/modulos/estoque-geral.html"
      },
      {
        "name": "Módulo Financeiro",
        "price": 49,
        "period": "mês por filial",
        "type": "add-on",
        "note": "Contas a pagar e a receber, conciliação bancária, fluxo de caixa, DRE e estimativa de impostos.",
        "url": "https://veddi.com.br/modulos/financeiro.html"
      },
      {
        "name": "Módulo Totem",
        "price": 199,
        "period": "mês por filial",
        "type": "add-on",
        "note": "Totem de autoatendimento, até 3 aparelhos por filial, com painel de senhas.",
        "url": "https://veddi.com.br/modulos/totem.html"
      },
      {
        "name": "Maquininha integrada",
        "price": 60,
        "period": "mês por maquininha",
        "type": "add-on",
        "requires": "PDV",
        "note": "O valor sai do PDV ou do totem direto para a maquininha.",
        "url": "https://veddi.com.br/modulos/maquininha.html"
      }
    ],
    "source": "https://veddi.com.br/#planos"
  };
  /* PLANS:END */
  try {
    const mc = navigator && navigator.modelContext;
    if (!mc || typeof mc.registerTool !== 'function') return;

    mc.registerTool({
      name: 'veddi_get_plans',
      description:
        'Retorna os planos e preços públicos do Veddi (sistema para restaurantes e delivery). ' +
        'Somente leitura; não coleta nem envia dados.',
      inputSchema: {
        type: 'object',
        properties: {},
        additionalProperties: false,
      },
      annotations: { readOnlyHint: true },
      execute: async () => ({
        content: [{ type: 'text', text: JSON.stringify(VEDDI_PLANS) }],
        structuredContent: VEDDI_PLANS,
      }),
    });
  } catch (_) {
    // WebMCP indisponível: não afeta o carregamento da página.
  }
})();
