/* FP Perícias Judiciais — abertura da Gabi 2.0 em janela independente. */
(() => {
  'use strict';
  const script = document.currentScript;
  const configuredUrl = script?.dataset?.gabiUrl;
  // Sem endpoint HTTPS validado, manter o site e seu link de contato intactos.
  if (!configuredUrl) return;

  let destination;
  try {
    destination = new URL(configuredUrl);
    if (destination.protocol !== 'https:' || destination.username || destination.password ||
        destination.search || destination.hash || destination.pathname !== '/') return;
  } catch { return; }

  const stylesheet = document.createElement('link');
  stylesheet.rel = 'stylesheet';
  stylesheet.href = '/assets/css/gabi2-popup.css';
  document.head.append(stylesheet);

  const launcher = document.createElement('a');
  launcher.className = 'gabi2-launcher';
  launcher.dataset.gabiOpen = '';
  launcher.href = '/contato.html';
  launcher.setAttribute('aria-label', 'Converse com a Gabi, Secretária Virtual Inteligente');
  const avatar = document.createElement('img');
  avatar.src = '/gabi/avatar.webp';
  avatar.width = 44;
  avatar.height = 44;
  avatar.alt = '';
  const label = document.createElement('strong');
  label.textContent = 'Gabi';
  launcher.append(avatar, label);
  document.body.append(launcher);

  const whatsapp = document.querySelector('.floating-whatsapp');
  if (whatsapp) {
    const positionLauncher = () => {
      const bounds = whatsapp.getBoundingClientRect();
      const visible = bounds.height && getComputedStyle(whatsapp).visibility === 'visible';
      const bottom = visible ? Math.max(18, window.innerHeight - bounds.top + 12) : 18;
      launcher.style.setProperty('--gabi2-bottom', `${bottom}px`);
    };
    positionLauncher();
    new ResizeObserver(positionLauncher).observe(whatsapp);
    window.addEventListener('resize', positionLauncher);
  }

  let popup;
  const openGabi = () => {
    try {
      if (popup && !popup.closed) {
        popup.focus();
        return true;
      }
    } catch { /* seguir com nova janela */ }

    const width = Math.max(320, Math.min(1180, window.screen.availWidth || window.innerWidth));
    const height = Math.max(480, Math.min(820, window.screen.availHeight || window.innerHeight));
    const left = Math.max(0, Math.round((window.screen.availWidth - width) / 2));
    const top = Math.max(0, Math.round((window.screen.availHeight - height) / 2));
    const features = [
      'popup=yes', 'width=' + width, 'height=' + height,
      'left=' + left, 'top=' + top, 'menubar=no',
      'toolbar=no', 'location=no', 'status=no',
      'scrollbars=yes', 'resizable=yes'
    ].join(',');
    // Abra em branco para desvincular a janela do site antes de navegar.
    popup = window.open('about:blank', 'fp_gabi_2_atendimento', features);
    if (!popup) return false;
    try {
      popup.opener = null;
      popup.location.replace(destination.href);
      popup.focus();
    } catch {
      popup.close();
      popup = null;
      return false;
    }
    return true;
  };

  document.addEventListener('click', event => {
    const link = event.target.closest?.('a[data-gabi-open]');
    if (!link || event.defaultPrevented || event.button !== 0 ||
        event.metaKey || event.ctrlKey || event.altKey || event.shiftKey) return;
    // Bloqueio de popup: deixar o href /contato.html funcionar normalmente.
    if (openGabi()) event.preventDefault();
  });
})();
