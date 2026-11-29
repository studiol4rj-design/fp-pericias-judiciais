<section class="page-hero kc-lab-hero" aria-labelledby="kc-lab-title"><div class="container page-hero-inner">
@BREAD@
<span class="eyebrow">Central de Conhecimento</span>
<h1 id="kc-lab-title">Laboratório de Conhecimento</h1>
<p>Demonstrações educacionais de Computação Forense e evidências digitais.</p>
</div></section>
<div class="container kc-lab">
<p>Arquivos e textos selecionados são processados na memória do navegador. O laboratório não transmite nem armazena essas entradas. Os resultados servem ao aprendizado e não constituem exame pericial ou certificação de autenticidade.</p>
<noscript><p>Ative JavaScript para executar os experimentos.</p></noscript>
<nav aria-label="Experimentos">
<a href="#hash">SHA-256</a><a href="#metadados">Metadados</a><a href="#face">Anatomia facial</a><a href="#score">Score e limiar</a>
<a href="#logs">Logs</a><a href="#assinatura">Assinatura digital</a><a href="#custodia">Cadeia de custódia</a>
</nav>
<section id="hash" aria-labelledby="hash-title">
<h2 id="hash-title">Cálculo e comparação de SHA-256</h2>
<p>Compare dois textos UTF-8 ou selecione dois arquivos de até 64 MiB cada. Espaços e quebras de linha fazem parte dos bytes.</p>
<label for="hash-mode">Modo</label><select id="hash-mode"><option value="text">Textos</option><option value="file">Arquivos</option></select>
<div class="kc-lab-pair" id="hash-text">
<div><label for="text-a">Texto A</label><textarea id="text-a" rows="2">abc</textarea></div>
<div><label for="text-b">Texto B</label><textarea id="text-b" rows="2">abd</textarea></div>
</div>
<div class="kc-lab-pair" id="hash-files" hidden>
<div><label for="file-a">Arquivo A</label><input id="file-a" type="file"></div>
<div><label for="file-b">Arquivo B</label><input id="file-b" type="file"></div>
</div>
<button type="button" class="kc-button" id="hash-run">Calcular e comparar</button>
<output id="hash-result" aria-live="polite"></output>
</section>
<section id="metadados" aria-labelledby="meta-title">
<h2 id="meta-title">Metadados de um arquivo local</h2>
<p>Mostra atributos expostos pelo navegador, cabeçalhos de PDF e dimensões JPEG/PNG. Em JPEG com EXIF, lê um subconjunto de campos técnicos. PDF, XMP, IPTC e outros campos exigem ferramentas especializadas.</p>
<label for="meta-file">Selecionar arquivo (até 64 MiB)</label><input id="meta-file" type="file">
<output id="meta-result" aria-live="polite"></output>
</section>
<section id="face" aria-labelledby="face-title">
<h2 id="face-title">Landmarks, quadrantes e proporções</h2>
<p>Explore as marcações sobre o avatar da Gabi, a assistente virtual da FP Perícias Judiciais. As variações do retrato foram produzidas para fins didáticos.</p>
<label for="face-layer">Camada</label><select id="face-layer"><option value="quadrantes">Quadrantes faciais</option><option value="landmarks">Pontos de referência</option><option value="proporcoes">Distâncias e proporções</option><option value="pose">Ângulos de pose</option><option value="qualidade">Qualidade de captura</option></select>
<img id="face-image" src="/assets/images/conhecimento/quadrantes.svg" width="600" height="285" alt="Retrato da Gabi dividido pela linha pupilar e pelo eixo mediano projetado." loading="lazy">
</section>
<section id="score" aria-labelledby="score-title">
<h2 id="score-title">Score biométrico e limiar</h2>
<p>Simulação em uma escala fictícia crescente. O valor numérico não representa uma probabilidade de identidade.</p>
<label for="score-value">Score</label><input id="score-value" type="range" min="0" max="100" value="74">
<label for="score-limit">Limiar</label><input id="score-limit" type="range" min="0" max="100" value="70">
<output id="score-result" aria-live="polite"></output>
</section>
<section id="logs" aria-labelledby="logs-title">
<h2 id="logs-title">Correlação de logs em UTC</h2>
<p>As duas transações simuladas ocorrem em horários próximos. Selecione um identificador e compare a ordem obtida.</p>
<label for="log-id">Transação</label><select id="log-id"><option value="">Todas as transações</option><option>TX9</option><option>TX8</option></select>
<button type="button" class="kc-button" id="log-run">Normalizar e ordenar</button>
<div class="kc-table-scroll" tabindex="0" aria-label="Tabela dos eventos simulados"><table>
<thead><tr><th scope="col">Evento</th><th scope="col">Horário bruto</th><th scope="col">UTC</th><th scope="col">Transação</th></tr></thead>
<tbody id="log-rows"></tbody></table></div>
</section>
<section id="assinatura" aria-labelledby="sign-title">
<h2 id="sign-title">Assinatura digital e alteração do conteúdo</h2>
<p>Uma chave efêmera ECDSA é criada no navegador para assinar um texto fixo. Experimente verificar o texto assinado e uma versão alterada. A chave não é certificada.</p>
<label for="sign-mode">Versão para verificação</label><select id="sign-mode"><option value="original">Versão assinada</option><option value="altered">Versão alterada</option></select>
<button type="button" class="kc-button" id="sign-run">Assinar e verificar</button>
<output id="sign-result" aria-live="polite"></output>
</section>
<section id="custodia" aria-labelledby="custody-title">
<h2 id="custody-title">Cadeia de custódia de um artefato</h2>
<p>Acrescente eventos a uma trilha simulada. Escolha se o valor de conferência corresponde à referência.</p>
<label><input type="checkbox" id="custody-change"> Simular divergência na conferência da cópia</label>
<button type="button" class="kc-button" id="custody-next">Receber artefato</button>
<button type="button" class="kc-button" id="custody-reset">Reiniciar</button>
<ol id="custody-log" aria-live="polite"></ol>
</section>
</div>
