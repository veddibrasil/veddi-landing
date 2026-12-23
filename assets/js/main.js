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

  const compute = () => {
    const fee = Number(revenue.value) * (Number(rate.value) / 100) * (Number(share.value) / 100);
    return { fee, save: Math.max(fee - PLAN, 0) };
  };

  const update = () => {
    const { fee, save } = compute();
    out('#calc-revenue-out').textContent = formatBRL(revenue.value);
    out('#calc-rate-out').textContent = rate.value + '%';
    out('#calc-share-out').textContent = share.value + '%';
    out('#calc-fee').textContent = formatBRL(fee) + '/mês';
    out('#calc-veddi').textContent = formatBRL(PLAN) + '/mês';
    out('#calc-save').textContent = formatBRL(save) + '/mês';
  };

  [revenue, rate, share].forEach((input) => input.addEventListener('input', update));
  update();

  // Envio: não navega. Chamado por um agente (WebMCP declarativo: toolname no <form>),
  // responde com o resultado da simulação.
  form.addEventListener('submit', (event) => {
    event.preventDefault();
    update();
    if (event.agentInvoked && typeof event.respondWith === 'function') {
      const { fee, save } = compute();
      event.respondWith(Promise.resolve({
        faturamento_marketplaces: Number(revenue.value),
        comissao_percentual: Number(rate.value),
        pedidos_no_link_percentual: Number(share.value),
        comissao_mensal: Math.round(fee),
        plano_veddi_mensal: PLAN,
        economia_mensal: Math.round(save),
        moeda: 'BRL',
        observacao: 'Estimativa. Taxas de PIX e cartão existem nos dois canais e não entram na conta.',
      }));
    }
  });
})();

// ── Monte o seu plano ──
(() => {
  const form = document.getElementById('builder-form');
  if (!form) return;

  const BASE = 99;
  const EXTRA_BRANCH = 79;
  const POS = 60;
  const ACTIVATION = 99;
  const MAX_PER_BRANCH_MODE = 10;
  const LABELS = {
    pdv: 'PDV', garcom: 'Garçom', fiscal: 'Módulo Fiscal', estoque: 'Estoque Geral', financeiro: 'Módulo Financeiro', totem: 'Totem',
  };
  const branchesInput = form.querySelector('#builder-branches');
  const posInput = form.querySelector('#builder-pos');
  const checks = [...form.querySelectorAll('input[name="addon"]')];
  const modeWrap = document.getElementById('builder-mode-wrap');
  const modeInput = document.getElementById('builder-per-branch');
  const uniformEl = document.getElementById('builder-uniform');
  const listEl = document.getElementById('builder-branches-list');
  const hintEl = document.getElementById('builder-hint');
  const totalEl = document.getElementById('builder-total');
  const firstEl = document.getElementById('builder-first');
  const linesEl = document.getElementById('builder-lines');
  const warnEl = document.getElementById('builder-warn');

  // Catálogo lido do próprio formulário: o preço de cada módulo tem uma única fonte (data-price).
  const catalog = checks.map((check) => ({
    key: check.value,
    price: Number(check.dataset.price),
    requires: check.dataset.requires || null,
    name: check.closest('label').querySelector('strong').textContent,
  }));
  const hintOf = (check) => check.closest('label').querySelector('small');
  const originalHints = new Map(checks.map((check) => [check, hintOf(check).textContent]));
  const checkOf = (key) => checks.find((check) => check.value === key);
  const checkIcon = '<svg fill="none" viewBox="0 0 24 24" stroke-width="2.5" stroke="currentColor" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" d="m4.5 12.75 6 6 9-13.5"/></svg>';

  let perBranch = []; // filial => Set de módulos (modo "cada filial")
  let notice = '';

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

  // O Garçom só existe com o PDV na mesma filial: sem PDV, sai da seleção.
  const dropOrphans = (set) => {
    catalog.forEach((mod) => {
      if (mod.requires && set.has(mod.key) && !set.has(mod.requires)) {
        set.delete(mod.key);
        notice = `${LABELS[mod.key]} depende do ${LABELS[mod.requires]} na mesma filial, por isso saiu da seleção.`;
      }
    });
  };

  const uniformSet = () => new Set(checks.filter((check) => check.checked).map((check) => check.value));

  const syncUniform = () => {
    const wasOn = uniformSet();
    dropOrphans(wasOn);
    checks.forEach((check) => {
      const mod = catalog.find((m) => m.key === check.value);
      if (mod.requires) {
        const blocked = !checkOf(mod.requires).checked;
        if (blocked) check.checked = false;
        check.disabled = blocked;
        hintOf(check).textContent = blocked ? 'Marque o PDV para liberar o Garçom' : originalHints.get(check);
      }
    });
  };

  const buildBranches = (n) => {
    while (perBranch.length < n) perBranch.push(new Set(uniformSet()));
    perBranch.length = n;
    listEl.replaceChildren(...perBranch.map((set, index) => {
      const box = document.createElement('fieldset');
      box.className = 'builder__branch';
      const legend = document.createElement('legend');
      legend.textContent = `Filial ${index + 1}`;
      box.append(legend);
      catalog.forEach((mod) => {
        const label = document.createElement('label');
        label.className = 'builder__opt builder__opt--compact';
        const input = document.createElement('input');
        input.type = 'checkbox';
        input.dataset.branch = String(index);
        input.dataset.module = mod.key;
        const mark = document.createElement('span');
        mark.className = 'builder__check';
        mark.innerHTML = checkIcon;
        const text = document.createElement('span');
        text.className = 'builder__opt-text';
        const strong = document.createElement('strong');
        strong.textContent = mod.name;
        const small = document.createElement('small');
        small.textContent = 'Marque o PDV desta filial para liberar';
        small.hidden = true;
        text.append(strong, small);
        const price = document.createElement('span');
        price.className = 'builder__opt-price';
        price.textContent = formatBRL(mod.price);
        label.append(input, mark, text, price);
        box.append(label);
      });
      return box;
    }));
  };

  // Atualiza marcas e bloqueios no lugar, sem recriar os campos (o foco do teclado fica onde está).
  const syncBranches = () => {
    listEl.querySelectorAll('input[data-branch]').forEach((input) => {
      const set = perBranch[Number(input.dataset.branch)];
      const mod = catalog.find((m) => m.key === input.dataset.module);
      input.checked = set.has(mod.key);
      input.disabled = !!mod.requires && !set.has(mod.requires);
      input.closest('label').querySelector('small').hidden = !input.disabled;
    });
  };

  const update = () => {
    notice = '';
    const branches = clamp(branchesInput);
    const pos = clamp(posInput);

    const canChoose = branches >= 2 && branches <= MAX_PER_BRANCH_MODE;
    modeWrap.hidden = !canChoose;
    if (!canChoose && modeInput.checked) modeInput.checked = false;
    const perBranchMode = modeInput.checked;

    let sets;
    if (perBranchMode) {
      if (listEl.children.length !== branches) buildBranches(branches);
      perBranch.forEach(dropOrphans);
      syncBranches();
      sets = perBranch;
    } else {
      syncUniform();
      sets = Array.from({ length: branches }, uniformSet);
    }
    uniformEl.hidden = perBranchMode;
    listEl.hidden = !perBranchMode;
    hintEl.textContent = perBranchMode
      ? 'Cada filial paga só os módulos que marcar. O plano e as filiais a mais seguem o valor padrão.'
      : 'Add-ons marcados valem para todas as filiais.';

    const lines = [];
    let total = BASE + (branches - 1) * EXTRA_BRANCH;
    lines.push(line(`Plano Veddi (${branches} ${branches === 1 ? 'filial' : 'filiais'})`, total));

    catalog.forEach((mod) => {
      const on = sets.filter((set) => set.has(mod.key));
      if (on.length === 0) return;
      // Estoque Geral sai grátis na filial que tem PDV e Fiscal.
      const free = mod.key === 'estoque' ? on.filter((set) => set.has('pdv') && set.has('fiscal')).length : 0;
      const paid = on.length - free;
      if (paid > 0) {
        const value = paid * mod.price;
        total += value;
        lines.push(line(LABELS[mod.key] + (paid > 1 ? ` × ${paid}` : ''), value));
      }
      if (free > 0) lines.push(line(LABELS[mod.key] + (free > 1 ? ` × ${free}` : ''), 0, true));
    });

    const warnings = notice ? [notice] : [];
    const hasPdv = sets.some((set) => set.has('pdv'));
    if (pos > 0) {
      if (hasPdv) {
        total += pos * POS;
        lines.push(line(`Maquininha${pos > 1 ? ` × ${pos}` : ''}`, pos * POS));
      } else {
        warnings.push('A maquininha integrada requer o PDV em alguma filial e não entrou na conta.');
      }
    }

    totalEl.textContent = Math.round(total).toLocaleString('pt-BR');
    firstEl.textContent = Math.round(total + ACTIVATION).toLocaleString('pt-BR');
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
  // Campos numéricos atualizam ao digitar; as caixas de marcar passam só pelo 'change' abaixo.
  form.addEventListener('input', (event) => {
    if (event.target instanceof HTMLInputElement && event.target.type === 'number') update();
  });
  form.addEventListener('change', (event) => {
    const target = event.target;
    if (target instanceof HTMLInputElement && target.dataset.branch !== undefined) {
      const set = perBranch[Number(target.dataset.branch)];
      if (set) {
        if (target.checked) set.add(target.dataset.module);
        else set.delete(target.dataset.module);
      }
    } else if (target === modeInput && modeInput.checked) {
      // Começa cada filial com o que já estava marcado.
      perBranch = [];
      listEl.replaceChildren();
    }
    update();
  });

  // /precos.html?filiais=N#montar-plano (links da página de redes) já abre com N filiais.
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
