(() => {
  const field = document.querySelector('#kc-search');
  const panel = document.querySelector('.kc-controls');
  const filters = [...panel.querySelectorAll('[data-filter]')];
  const cards = [...document.querySelectorAll('#kc-results .kc-card')];
  const count = document.querySelector('#kc-count');
  const normalize = value => value.normalize('NFD').replace(/\p{M}/gu, '').toLocaleLowerCase('pt-BR');
  const index = cards.map(card => [card, normalize(card.textContent + ' ' + card.dataset.keywords)]);
  const url = new URL(location.href);
  let topic = url.searchParams.get('tema') || '';
  if (!filters.some(button => button.dataset.filter === topic)) topic = '';

  function render() {
    const terms = normalize(field.value).trim().split(/\s+/).filter(Boolean);
    let visible = 0;
    for (const [card, text] of index) {
      card.hidden = Boolean(topic && topic !== card.dataset.topic) || !terms.every(term => text.includes(term));
      if (!card.hidden) visible++;
    }
    for (const button of filters) button.setAttribute('aria-pressed', String(button.dataset.filter === topic));
    count.textContent = visible === 0 ? 'Nenhum artigo encontrado.' : visible === 1 ? '1 artigo encontrado' : visible + ' artigos encontrados';
  }

  for (const button of filters) {
    button.addEventListener('click', () => {
      topic = button.dataset.filter;
      if (topic) url.searchParams.set('tema', topic);
      else url.searchParams.delete('tema');
      history.replaceState(null, '', url);
      render();
    });
  }
  field.addEventListener('input', render);
  panel.hidden = false;
  render();
})();
