// Menu "Módulos" da top bar (desktop). No celular o mesmo conteúdo é um <details> nativo.
(() => {
  const trigger = document.querySelector('.navmenu__trigger');
  const panel = document.getElementById('navmenu-panel');
  if (!trigger || !panel) return;

  const open = () => {
    panel.hidden = false;
    trigger.setAttribute('aria-expanded', 'true');
  };
  const close = (returnFocus = false) => {
    panel.hidden = true;
    trigger.setAttribute('aria-expanded', 'false');
    if (returnFocus) trigger.focus();
  };

  trigger.addEventListener('click', () => (panel.hidden ? open() : close()));

  document.addEventListener('click', (event) => {
    if (!panel.hidden && !event.target.closest('.navmenu')) close();
  });
  document.addEventListener('keydown', (event) => {
    if (event.key === 'Escape' && !panel.hidden) close(true);
  });
  // Tab para fora do menu fecha o painel.
  panel.addEventListener('focusout', (event) => {
    if (event.relatedTarget && !event.relatedTarget.closest('.navmenu')) close();
  });
  // Se a janela virar "celular", o painel desktop não deve ficar aberto.
  window.matchMedia('(max-width: 768px)').addEventListener('change', (query) => {
    if (query.matches) close();
  });
})();
