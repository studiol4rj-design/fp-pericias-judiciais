(() => {
  const field = id => document.getElementById(id);
  const encode = new TextEncoder();
  const maxBytes = 64 * 1024 * 1024;
  const hex = bytes => Array.from(bytes, byte => byte.toString(16).padStart(2, '0')).join('');

  function requireCrypto() {
    if (!globalThis.crypto?.subtle) throw Error('Este experimento requer HTTPS ou localhost.');
    return crypto.subtle;
  }

  function bindRun(name, task) {
    const button = field(name + '-run');
    const result = field(name + '-result');
    button.addEventListener('click', async () => {
      button.disabled = true;
      result.textContent = 'Processando…';
      try { result.textContent = await task(); }
      catch (error) { result.textContent = error.message; }
      finally { button.disabled = false; }
    });
  }

  field('hash-mode').addEventListener('change', event => {
    const files = event.target.value === 'file';
    field('hash-files').hidden = !files;
    field('hash-text').hidden = files;
    field('hash-result').textContent = '';
  });

  bindRun('hash', async () => {
    const engine = requireCrypto();
    const mode = field('hash-mode').value;
    const digest = async suffix => {
      if (mode === 'text') return new Uint8Array(await engine.digest('SHA-256', encode.encode(field('text-' + suffix).value)));
      const file = field('file-' + suffix).files[0];
      if (!file) throw Error('Selecione os arquivos A e B.');
      if (file.size > maxBytes) throw Error('Use arquivos de até 64 MiB.');
      return new Uint8Array(await engine.digest('SHA-256', await file.arrayBuffer()));
    };
    const a = await digest('a');
    const b = await digest('b');
    const difference = a.reduce((sum, byte, i) => sum + (byte ^ b[i]).toString(2).replaceAll('0', '').length, 0);
    return 'A  ' + hex(a) + '\nB  ' + hex(b) + '\n' +
      (difference ? difference + ' de 256 bits diferem.' : 'Os resumos coincidem.') +
      '\nA comparação se refere aos bytes submetidos.';
  });

  function exif(view) {
    if (view.byteLength < 14 || view.getUint32(0) !== 0x45786966 || view.getUint16(4) !== 0) return [];
    const origin = 6;
    const byteOrder = view.getUint16(origin);
    if (![0x4949, 0x4d4d].includes(byteOrder)) return [];
    const little = byteOrder === 0x4949;
    const u16 = offset => view.getUint16(offset, little);
    const u32 = offset => view.getUint32(offset, little);
    if (u16(origin + 2) !== 42) return [];
    const basicTags = new Map([[0x010f,'EXIF Fabricante'],[0x0110,'EXIF Modelo'],[0x0131,'EXIF Software'],[0x0132,'EXIF DateTime']]);
    const cameraTags = new Map([[0x9003,'EXIF DateTimeOriginal'],[0x9004,'EXIF DateTimeDigitized'],[0x9011,'EXIF OffsetTimeOriginal']]);
    const names = [];
    let cameraOffset;
    function readDirectory(offset, tags, base) {
      const start = origin + offset;
      if (start < origin + 8 || start + 2 > view.byteLength) return;
      const count = u16(start);
      if (start + 2 + count * 12 > view.byteLength) return;
      for (let i = 0; i < count; i++) {
        const pos = start + 2 + 12 * i;
        const tag = u16(pos), kind = u16(pos + 2), length = u32(pos + 4);
        if (base && tag === 0x8769 && kind === 4 && length === 1) cameraOffset = u32(pos + 8);
        if (!tags.has(tag) || kind !== 2 || length === 0 || length > 512) continue;
        const data = length <= 4 ? pos + 8 : origin + u32(pos + 8);
        if (data < origin || data + length > view.byteLength) continue;
        const bytes = new Uint8Array(view.buffer, view.byteOffset + data, length);
        const text = new TextDecoder().decode(bytes).split('\0', 1)[0].replace(/[\u0000-\u001f\u007f]/g, '').trim();
        if (text) names.push(tags.get(tag) + '  ' + text);
      }
    }
    readDirectory(u32(origin + 4), basicTags, true);
    if (cameraOffset !== undefined) readDirectory(cameraOffset, cameraTags, false);
    return names;
  }

  function inspectHeader(bytes) {
    const view = new DataView(bytes.buffer);
    const size = view.byteLength;
    const lines = [];
    if (size >= 24 && view.getUint32(0) === 0x89504e47 && view.getUint32(4) === 0x0d0a1a0a &&
      view.getUint32(8) === 13 && view.getUint32(12) === 0x49484452) {
      return ['Cabeçalho PNG', 'Dimensões  ' + view.getUint32(16) + ' × ' + view.getUint32(20) + ' px'];
    }
    const signature = new TextDecoder().decode(bytes.subarray(0, 8));
    if (/^%PDF-\d\.\d/.test(signature)) return ['Cabeçalho  ' + signature];
    if (size < 2 || view.getUint16(0) !== 0xffd8) return ['Cabeçalho fora dos formatos suportados.'];
    lines.push('Cabeçalho JPEG');
    let pos = 2;
    while (pos + 4 <= size && bytes[pos++] === 0xff) {
      while (pos < size && bytes[pos] === 0xff) pos++;
      if (pos + 3 > size) break;
      const marker = bytes[pos++];
      if (marker === 0xda || marker === 0xd9) break;
      if (marker === 1 || (marker >= 0xd0 && marker <= 0xd7)) continue;
      const length = view.getUint16(pos);
      if (length < 2 || pos + length > size) break;
      const end = pos + length;
      if ([0xc0,0xc1,0xc2,0xc3,0xc5,0xc6,0xc7,0xc9,0xca,0xcb,0xcd,0xce,0xcf].includes(marker) && length >= 8) {
        lines.push('Dimensões  ' + view.getUint16(pos + 5) + ' × ' + view.getUint16(pos + 3) + ' px');
      }
      if (marker === 0xe1) lines.push(...exif(new DataView(bytes.buffer, pos + 2, length - 2)));
      pos = end;
    }
    return lines;
  }

  field('meta-file').addEventListener('change', async event => {
    const input = event.target;
    const file = input.files[0];
    const result = field('meta-result');
    result.textContent = '';
    if (!file) return;
    if (file.size > maxBytes) { result.textContent = 'Use um arquivo de até 64 MiB.'; return; }
    try {
      const buffer = await file.slice(0, 4 * 1024 * 1024).arrayBuffer();
      if (file !== input.files[0]) return;
      result.textContent = ['Nome  ' + file.name, 'Tamanho  ' + file.size + ' bytes',
        'Tipo informado  ' + (file.type || 'ausente'),
        'Última modificação informada  ' + new Date(file.lastModified).toISOString(),
        ...inspectHeader(new Uint8Array(buffer)),
        'Exame didático dos primeiros 4 MiB. Campos ausentes podem estar fora da cobertura.'].join('\n');
    } catch {
      if (file === input.files[0]) result.textContent = 'Não foi possível ler o arquivo selecionado.';
    }
  });

  const descriptions = {
    quadrantes: 'Retrato da Gabi dividido pela linha pupilar e pelo eixo mediano projetado.',
    landmarks: 'Pontos nos olhos, no nariz, nas comissuras labiais e no mento.',
    proporcoes: 'Distâncias em pixels entre pupilas e entre comissuras da boca.',
    pose: 'Variações do retrato da Gabi ilustram yaw, pitch e roll.',
    qualidade: 'Vistas de iluminação uniforme, sombra lateral e recorte.'
  };
  field('face-layer').addEventListener('change', event => {
    const name = event.target.value;
    if (!Object.hasOwn(descriptions, name)) return;
    const image = field('face-image');
    image.src = '/assets/images/conhecimento/' + name + '.svg';
    image.alt = descriptions[name];
  });

  function score() {
    const value = Number(field('score-value').value);
    const limit = Number(field('score-limit').value);
    field('score-result').textContent = 'Score ' + value + ' · Limiar ' + limit + ' · ' +
      (value >= limit ? 'Atingiu o limiar da simulação.' : 'Ficou abaixo do limiar da simulação.');
  }
  for (const id of ['score-value','score-limit']) field(id).addEventListener('input', score);
  score();

  const events = [
    ['Aceite','2026-05-01T10:04:09-03:00','TX9'],
    ['Fator aprovado','2026-05-01T13:03:51Z','TX9'],
    ['Aceite','2026-05-01T13:04:06Z','TX8'],
    ['Proposta V3 exibida','2026-05-01T10:04:01-03:00','TX9']
  ];
  function showLogs() {
    const id = field('log-id').value;
    const rows = field('log-rows');
    rows.replaceChildren();
    const ordered = events.filter(row => !id || row[2] === id).sort((a,b) => Date.parse(a[1]) - Date.parse(b[1]));
    for (const [name,raw,tx] of ordered) {
      const row = rows.insertRow();
      for (const value of [name,raw,new Date(raw).toISOString().replace('.000',''),tx]) row.insertCell().textContent = value;
    }
  }
  field('log-run').addEventListener('click', showLogs);
  showLogs();

  bindRun('sign', async () => {
    const engine = requireCrypto();
    const altered = field('sign-mode').value === 'altered';
    const keys = await engine.generateKey({name:'ECDSA',namedCurve:'P-256'},false,['sign','verify']);
    const algorithm = {name:'ECDSA',hash:'SHA-256'};
    const original = encode.encode('Registro educacional: versão A');
    const signature = await engine.sign(algorithm,keys.privateKey,original);
    const verified = await engine.verify(algorithm,keys.publicKey,signature,
      altered ? encode.encode('Registro educacional: versão B') : original);
    return (verified ? 'A assinatura verificou sobre a versão A.' : 'A assinatura da versão A falhou na verificação da versão B.') +
      '\nECDSA P-256 com SHA-256 · Chave de demonstração sem certificado.';
  });

  const steps = [
    ['Receber artefato','12:00Z · E01 recebido por X. Resumo de referência registrado.'],
    ['Conferir cópia','12:08Z · X conferiu os bytes da cópia de trabalho. Resumos coincidem.'],
    ['Registrar transferência','14:20Z · X entregou a cópia verificada a Y para exame.'],
    ['Registrar guarda','15:10Z · X guardou a cópia preservada em local de acesso controlado.']
  ];
  let step = 0;
  const next = field('custody-next'), custodyLog = field('custody-log'), checkbox = field('custody-change');
  next.addEventListener('click', () => {
    const diverged = step === 1 && checkbox.checked;
    const row = document.createElement('li');
    row.textContent = diverged ? '12:08Z · Divergência na cópia. Transferência interrompida para registrar e examinar a diferença.' : steps[step][1];
    custodyLog.append(row);
    step++;
    next.disabled = diverged || step >= steps.length;
    next.textContent = next.disabled ? 'Trilha encerrada' : steps[step][0];
    if (next.disabled) field('custody-reset').focus();
  });
  field('custody-reset').addEventListener('click', () => {
    step = 0;
    checkbox.checked = false;
    next.disabled = false;
    next.textContent = steps[0][0];
    custodyLog.replaceChildren();
    next.focus();
  });
})();
