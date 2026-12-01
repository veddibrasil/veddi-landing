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

    if (!eventName) return;

    const section = link.closest('header, main section, footer');
    gtag('event', eventName, {
      ...currentPage(),
      link_url: cleanUrl(href),
      link_text: (link.textContent || link.getAttribute('aria-label') || '').trim().slice(0, 80),
      cta_location: section?.id || section?.className?.toString().split(' ')[0] || 'page',
      transport_type: 'beacon',
    });
  });

  const consent = readConsent();
  if (consent === 'granted') enableAnalytics();
  else if (consent !== 'denied') showBanner();
})();
