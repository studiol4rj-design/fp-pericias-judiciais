(() => {
  if (document.querySelector('[data-gabi-widget]')) return;
  const remoteApi=document.currentScript?.dataset.gabiApi;
  const apiRoot=remoteApi||'/gabi/api/';
  const host=document.createElement('div');
  host.dataset.gabiWidget='';
  host.hidden=true;
  const whatsapp=document.querySelector('.floating-whatsapp');
  function place() {
    const bounds=whatsapp?.getBoundingClientRect();
    if(bounds?.height && getComputedStyle(whatsapp).visibility==='visible') {
      host.style.setProperty('--gabi-bottom',Math.max(18,innerHeight-bounds.top+12)+'px');
    } else {
      host.style.removeProperty('--gabi-bottom');
    }
  }
  if(whatsapp) {
    place();
    new ResizeObserver(place).observe(whatsapp);
    addEventListener('resize',place);
  }
  document.body.append(host);
  const ui=host.attachShadow({mode:'open'});
  const icons = {
    close:'<path d="m6 6 12 12M18 6 6 18"/>',
    minimize:'<path d="M5 12h14"/>',
    send:'<path d="m4 4 17 8-17 8 3-8-3-8Zm3 8h14"/>',
  };
  const icon=name=>'<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">'+icons[name]+'</svg>';
  const avatar='<img class="avatar" src="/gabi/avatar.webp" width="44" height="44" alt="">';
  ui.innerHTML=`
    <link rel="stylesheet" href="/gabi/widget.css">
    <button class="launch" aria-expanded="false" aria-controls="gabi-window" aria-label="Converse com a Gabi, Secretária Virtual Inteligente">
      <span class="launch-mark">${avatar}</span><strong>Gabi</strong>
    </button>
    <section hidden id="gabi-window" class="panel" role="region" aria-labelledby="gabi-label">
      <header class="panel-head">${avatar}<div class="identity"><strong id="gabi-label">Gabi</strong><small>Secretária Virtual Inteligente</small></div>
        <button type="button" class="icon-button minimize" aria-label="Minimizar atendimento">${icon('minimize')}</button>
        <button type="button" class="icon-button dismiss" aria-label="Fechar janela">${icon('close')}</button>
      </header>
      <div class="log" role="log" aria-label="Mensagens do atendimento" aria-live="polite" tabindex="0"></div>
      <div class="suggestions" aria-label="Sugestões de atendimento"></div>
      <div class="privacy">
        <span></span> <a href="/privacidade.html" target="_blank" rel="noopener">Política de Privacidade</a>
        <label><input type="checkbox"> Li o aviso e quero iniciar.</label>
      </div>
      <form class="return-form" hidden>
        <p>Informe um e-mail ou telefone para o perito retornar.${remoteApi?'':' Nesta prévia use dados fictícios.'}</p>
        <label>Nome (opcional)<input name="name" maxlength="80" autocomplete="name"></label>
        <label>E-mail<input name="email" type="email" maxlength="160" autocomplete="email"></label>
        <label>Telefone<input name="phone" type="tel" maxlength="24" autocomplete="tel"></label>
        <label class="honey" aria-hidden="true">Website<input name="website" tabindex="-1" autocomplete="off"></label>
        <label><input type="checkbox" name="wantsContact" required> Quero receber contato.</label>
        <button class="confirm">Registrar pedido</button><button type="button" class="cancel">Cancelar</button>
      </form>
      <p class="panel-status" role="status"></p>
      <form class="compose"><input aria-label="Sua mensagem" placeholder="Digite sua mensagem" maxlength="600" autocomplete="off" required>
        <button class="primary icon-button" aria-label="Enviar mensagem">${icon('send')}</button>
      </form>
      <div class="toolbar">
        <button type="button" class="request">Solicitar retorno</button>
        <button type="button" class="end" hidden>Encerrar</button>
        <button type="button" class="erase" hidden>Apagar conversa</button>
        <button type="button" class="restart" hidden>Novo atendimento</button>
      </div>
    </section>`;
  const $=selector=>ui.querySelector(selector);
  const launch=$('.launch'),panel=$('.panel'), log=$('.log'), status=$('.panel-status'), compose=$('.compose');
  const field=compose.querySelector('input'), privacyBlock=$('.privacy'), accepted=privacyBlock.querySelector('input');
  const returns=$('.return-form'), suggestionBar=$('.suggestions'), stored='fp-gabi-review-session';
  let config, token, closed=false, requested=false, busy=false, initialized=false;
  let opener=launch;
  let knowledge;
  const normalize = value => value.normalize('NFD').replace(/\p{M}/gu, '').toLowerCase();
  function articleCatalog() {
    if (!knowledge) {
      knowledge = fetch('/gabi/artigos.json', {signal:AbortSignal.timeout(12_000)})
        .then(response => {
          if (!response.ok) throw Error('Catálogo indisponível.');
          return response.json();
        })
        .then(data => Array.isArray(data) ? data : [])
        .catch(() => { knowledge = undefined; return []; });
    }
    return knowledge;
  }
  async function recommend(query,item,link) {
    if (!query) return;
    const words = ' ' + normalize(query).replace(/[^a-z0-9-]+/g,' ').trim() + ' ';
    const results = (await articleCatalog()).flatMap(entry => {
      const service = entry.url === '/parecer-tecnico/' || entry.url === '/parecer-tecnico-contratacao-eletronica/';
      if (entry.url === link || (link === '/parecer-tecnico/' && !service)) return [];
      if (link === '/parecer-tecnico-contratacao-eletronica/' && entry.url === '/artigos/assistente-tecnico-judicial.html') return [];
      if (typeof entry.title !== 'string' || (!service && !/^\/artigos\/[a-z0-9-]+\.html$/.test(entry.url)) || !Array.isArray(entry.keywords)) return [];
      if (Array.isArray(entry.requiresAny) && !entry.requiresAny.some(term => words.includes(' ' + normalize(term) + ' '))) return [];
      const relevance = entry.keywords.reduce((points,key) => {
        const term = normalize(key);
        return points + (words.includes(' ' + term + ' ') ? (term.includes(' ') ? 3 : 1) : 0);
      }, 0);
      return relevance ? [{entry,relevance}] : [];
    }).sort((a,b) => b.relevance-a.relevance).slice(0,2);
    if (!results.length || !item.isConnected) return;
    const group = document.createElement('div');
    group.className = 'knowledge-links';
    group.setAttribute('role','group');
    group.setAttribute('aria-label','Conteúdos relacionados');
    for (const {entry} of results) {
      if (item.querySelector('a[href="' + entry.url + '"]')) continue;
      const link = document.createElement('a');
      link.href = entry.url;
      link.textContent = entry.title;
      group.append(link);
    }
    if (!group.childElementCount) return;
    item.append(group);
    if (log.lastElementChild === item) log.scrollTop = log.scrollHeight;
  }
  try { token=sessionStorage.getItem(stored); } catch {}
  function save(value) {
    token=value;
    try { if(value) sessionStorage.setItem(stored,value); else sessionStorage.removeItem(stored); } catch {}
  }
  async function api(route,body) {
    const headers={};
    if(token) headers.Authorization='Bearer '+token;
    if(body!==undefined) headers['Content-Type']='application/json';
    const response=await fetch(apiRoot+route,{method:body===undefined?'GET':'POST',headers,body:body===undefined?undefined:JSON.stringify(body),signal:AbortSignal.timeout(route==='message'?30_000:10_000)});
    const payload=await response.json();
    if(!response.ok) throw Object.assign(Error(payload.error),{status:response.status});
    return payload;
  }
  function add(text,role,link,sources=[]) {
    const item=document.createElement('div');
    item.className='message '+role;
    const accessible=document.createElement('span');
    accessible.textContent=(role==='visitor'?'Você: ':'Gabi: ')+text;
    item.append(accessible);
    if (typeof link==='string' && /^\/(?!\/)[\w./#-]*$/.test(link)) {
      const a=document.createElement('a'); a.href=link; if(link==="/contato.html") a.addEventListener("click",()=>window.fpAnalyticsEvent?.("gabi_contact_referral")); a.textContent=link==='/contato.html'?'Falar com o perito':'Saiba mais no site'; item.append(a);
    }
    for (const source of sources) {
      const officialNorm = /^https:\/\/www\.bcb\.gov\.br\/estabilidadefinanceira\/exibenormativo\?numero=(?:4949|4893|5274)&tipo=Resolu%C3%A7%C3%A3o\+CMN$/;
      if (!officialNorm.test(source.url) && !/^https:\/\/(?:www\.planalto\.gov\.br|atos\.cnj\.jus\.br|www\.cnj\.jus\.br|doi\.org)\//.test(source.url)) continue;
      const a=document.createElement('a');
      a.href=source.url; a.target='_blank'; a.rel='noopener noreferrer';
      a.textContent=source.label;
      item.append(a);
    }
    log.append(item); log.scrollTop=log.children.length===1 ? 0 : log.scrollHeight;
    return item;
  }
  function render() {
    privacyBlock.hidden=Boolean(token)||accepted.checked;
    compose.hidden=closed;
    suggestionBar.hidden=closed || log.children.length>1;
    $('.end').hidden=!token || closed;
    $('.erase').hidden=!token;
    $('.restart').hidden=!closed;
    $('.request').hidden=closed || requested;
  }
  async function initialize() {
    if(initialized) return;
    void articleCatalog();
    config=await api('config');
    privacyBlock.querySelector('span').textContent=config.privacy.text;
    for(const query of config.suggestions) {
      const button=document.createElement('button');
      button.type='button'; button.textContent=query;
      button.onclick=()=>send(query);
      suggestionBar.append(button);
    }
    add(config.greeting,'assistant');
    if(token) {
      try {
        const history=await api('session');
        let query;
        for (const msg of history.history) {
          const item = add(msg.body,msg.role,msg.link,msg.sources);
          if (msg.role === 'visitor') query = msg.body;
          else { void recommend(query,item,msg.link); query = undefined; }
        }
        closed=history.status==='closed'; requested=history.requested;
        if(requested) status.textContent='Pedido de retorno registrado.';
      } catch(error) {
        if(error.status!==401) throw error;
        save(null);
      }
    }
    initialized=true; render();
  }
  function open(show,clear=false) {
    panel.hidden=!show;
    launch.hidden=show;
    launch.setAttribute('aria-expanded',String(show));
    if(clear) { field.value=''; returns.reset(); returns.hidden=true; }
    if(!show) { (opener.isConnected?opener:launch).focus(); return; }
    $('.minimize').focus();
    action(initialize);
  }
  async function action(fn,progress='') {
    if(busy) return;
    busy=true; panel.setAttribute('aria-busy','true');
    if(progress) status.textContent=progress;
    try { await fn(); if(progress && status.textContent===progress) status.textContent=''; }
    catch(error) { status.textContent=error.message==='Failed to fetch'?'Atendimento indisponível no momento. Use o formulário institucional.':error.message; }
    finally { busy=false; panel.removeAttribute('aria-busy'); }
  }
  async function ensureSession() {
    if(token) return;
    if(!accepted.checked) {
      accepted.focus();
      throw Error('Leia e confirme o aviso de privacidade para começar.');
    }
    const info=await api('start',{accepted:true,version:config.privacy.version});
    save(info.token); window.fpAnalyticsEvent?.("gabi_chat_start"); render();
  }
  function send(text) {
    if(!text.trim() || closed) return;
    return action(async()=>{
      await initialize();
      await ensureSession();
      const answer=await api('message',{text});
      if(!answer.blocked) add(text,'visitor');
      const item = add(answer.text,'assistant',answer.link,answer.sources);
      if (!answer.blocked && !answer.outOfScope) void recommend(text,item,answer.link);
      if(!answer.blocked || answer.offer) field.value='';
      if(answer.openReturn&&!requested) showReturnForm();
      render();
    },'Gabi está preparando a resposta.');
  }
  launch.onclick=()=>{opener=launch;open(true);};
  for(const entry of document.querySelectorAll('[data-gabi-open]')) {
    entry.addEventListener('click',event=>{
      if(host.hidden||event.ctrlKey||event.metaKey||event.shiftKey||event.altKey) return;
      event.preventDefault();
      opener=entry;
      open(true);
    });
  }
  $('.minimize').onclick=()=>open(false);
  $('.dismiss').onclick=()=>open(false,true);
  panel.onkeydown=event=>{ if(event.key==='Escape') { event.stopPropagation(); open(false); } };
  accepted.onchange=()=>{
    if(!accepted.checked) return;
    render();
    (returns.hidden?field:returns.querySelector('input')).focus();
  };
  compose.onsubmit=event=>{event.preventDefault(); send(field.value);};
  function showReturnForm() {
    returns.hidden=false;
    returns.querySelector('input').focus();
  }
  $('.request').onclick=showReturnForm;
  $('.cancel').onclick=()=>{returns.hidden=true; $('.request').focus();};
  returns.onsubmit=event=>{
    event.preventDefault();
    action(async()=>{
      await initialize(); await ensureSession();
      const values=Object.fromEntries(new FormData(returns));
      await api('callback',{...values,wantsContact:values.wantsContact==='on'});
      window.fpAnalyticsEvent?.("gabi_callback_request"); returns.reset(); returns.hidden=true; requested=true; status.textContent='Pedido de retorno registrado.'; render(); field.focus();
    },'Registrando pedido.');
  };
  $('.end').onclick=()=>action(async()=>{
    await api('end',{}); closed=true; returns.hidden=true; status.textContent='Atendimento encerrado.'; render(); $('.restart').focus();
  });
  function reset() {
    save(null); closed=false; requested=false; returns.reset(); returns.hidden=true;
    accepted.checked=false; log.replaceChildren(); add(config.greeting,'assistant'); render(); accepted.focus();
  }
  $('.restart').onclick=reset;
  $('.erase').onclick=()=>{
    if(!window.confirm('Apagar permanentemente a conversa e o pedido de retorno associado?')) return;
    action(async()=>{await api('erase',{}); reset(); status.textContent='Conversa apagada.';});
  };
  $('link').addEventListener('load',()=>{host.hidden=false;});
})();
