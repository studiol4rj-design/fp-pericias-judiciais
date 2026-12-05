/* FP Perícias Judiciais — integração planejada da Gabi 2.0.
 * INATIVO até hospedagem HTTPS do novo motor e homologação.
 * Inserir no HTML: <script src="/assets/js/gabi2-popup.js"
 *   data-gabi-url="https://ORIGEM-REAL-VALIDADA/" defer></script>
 * Remover o widget antigo na mesma publicação; nunca executar ambos.
 */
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
    popup = window.open(destination.href, 'fp_gabi_2_atendimento', features);
    if (!popup) return false;
    try { popup.opener = null; } catch { /* controle do navegador */ }
    popup.focus();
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
