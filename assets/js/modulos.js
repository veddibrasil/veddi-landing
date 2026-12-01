// Ampliar telas do sistema nas páginas de módulos (lightbox com <dialog>).
(() => {
  const triggers = document.querySelectorAll('[data-zoom]');
  if (!triggers.length || typeof HTMLDialogElement === 'undefined') return;

  const dialog = document.createElement('dialog');
  dialog.className = 'lightbox';
  dialog.setAttribute('aria-label', 'Imagem ampliada');
  dialog.innerHTML = '<button class="lightbox__close" type="button" aria-label="Fechar imagem">&times;</button>';
  document.body.appendChild(dialog);

  const image = document.createElement('img');
  image.alt = '';
  triggers.forEach((button) => {
    button.addEventListener('click', () => {
      const thumb = button.querySelector('img');
      if (!image.isConnected) dialog.appendChild(image);
      image.src = button.dataset.zoom;
      image.alt = thumb ? thumb.alt : '';
      dialog.showModal();
    });
  });

  dialog.addEventListener('click', (event) => {
    if (event.target !== image) dialog.close();
  });
})();
