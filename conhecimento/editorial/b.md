# assinatura-digital-eletronica | Assinaturas eletrônicas e validação digital | Assinaturas digitais | Avançado | assinatura | assinatura, certificado, icp, pades, ocsp, carimbo
A validação digital examina a assinatura sobre uma versão concreta do documento e avalia evidências de confiança e tempo. Uma imagem visível de assinatura pode existir sem assinatura criptográfica.
## Objetivos de aprendizagem
Distinguir modalidades legais, reconhecer os componentes de uma assinatura digital e interpretar revisões, certificados e carimbos do tempo.
## Assinatura eletrônica e âmbito das normas brasileiras
Assinatura eletrônica é expressão abrangente para dados eletrônicos usados para assinar. No seu âmbito, a Lei 14.063/2020 diferencia a simples, que permite identificar o signatário e associa dados a ele, a avançada, que exige vínculo unívoco, controle com elevado nível de confiança e detecção de alterações, e a qualificada, que utiliza certificado digital ICP-Brasil. Verifique o âmbito por capítulo. O capítulo de interações com entes públicos exclui processos judiciais e interações privadas ali descritas.
O art. 10 da MP 2.200-2/2001 trata de documentos eletrônicos. Seu §1º dispõe sobre presunção relativa às declarações em relação aos signatários no processo de certificação ICP-Brasil. O §2º admite outros meios de comprovação de autoria e integridade nas condições previstas. A qualificação jurídica e a força probatória dependem do regime aplicável e da apreciação do caso.
## Funcionamento criptográfico
Um esquema de assinatura assimétrica usa uma chave privada para gerar a assinatura sobre o conteúdo ou a estrutura prescrita pelo formato e uma chave pública para verificá-la. O resumo criptográfico é parte do processo. O certificado vincula a chave pública a um titular nos termos da emissão. A autoridade certificadora emite e assina certificados; a cadeia encadeia o certificado do titular, intermediárias e uma âncora aceita conforme a política.
@assinatura | O documento e a assinatura são examinados com a chave pública e com as evidências de confiança.
### Tempo e revogação
O horário declarado pelo assinante pode vir do relógio do sistema. Um carimbo do tempo verificável vincula determinado resumo a um instante atestado por autoridade de carimbo do tempo. A revogação pode ser consultada por lista de certificados revogados (LCR/CRL) ou protocolo OCSP. Diferencie validade atual, validade no instante relevante e informação histórica efetivamente disponível.
### Formatos e revisões
PAdES estrutura assinaturas em PDF, CAdES estende CMS e XAdES estende assinaturas XML. A verificação deve identificar bytes assinados, assinaturas sucessivas e alterações posteriores. Um PDF pode conter atualizações incrementais, como uma segunda assinatura; examine permissões, versão coberta e conteúdo visível de cada revisão. O estado criptográfico da revisão assinada e a integridade da versão exibida podem exigir verificações distintas.
## Exemplo de painel simulado
```
Titular: Certificado didático n.º 01
Cadeia: Titular → AC de demonstração → Raiz de demonstração
Resumo da revisão 1: íntegro na simulação
Revisão 2: atualização posterior, requer análise própria
Carimbo do tempo: presente na simulação
Revogação no instante relevante: sem evidência na amostra
```
## Aplicação judicial e limitações
Preserve o documento assinado, inclusive contêiner destacado quando houver. Registre ferramenta, política, cadeia, evidência de tempo e abrangência. Correlacione com a autorização e o evento de negócio quando o fato discutido exigir atribuição de autoria ou comprovação de aceite. Um painel isolado pode omitir qual revisão foi examinada.
## Equívocos comuns
Um selo visual de assinatura pode ser apenas uma representação gráfica. Uma assinatura criptograficamente válida sustenta a verificação com a chave associada; o contexto de uso da chave e a manifestação de vontade requerem apreciação própria.
## Síntese
Separe assinatura, identidade certificada, tempo, estado da cadeia e versão documental. Experimente a [demonstração de assinatura](/artigos/laboratorio.html#assinatura).
!MP nº 2.200-2/2001, art. 10 | https://www.planalto.gov.br/ccivil_03/mpv/antigas_2001/2200-2.htm
!Lei nº 14.063/2020 | https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2020/lei/l14063.htm
!ITI — DOC-ICP-15.01, requisitos ICP-Brasil | https://repositorio.iti.gov.br/instrucoes-normativas/IN2021_01_DOC-ICP-15.01.htm
!ITI — Guia do VALIDAR | https://validar.iti.gov.br/guia-desenvolvedor.html
!RFC 3161 — Time-Stamp Protocol | https://www.rfc-editor.org/rfc/rfc3161.html
!RFC 6960 — OCSP | https://www.rfc-editor.org/rfc/rfc6960.html
>hash-criptografico, ccb-digital-contestada, assinatura-contestada-grafotecnia
# logs-trilhas-auditoria | Logs e trilhas de auditoria: como correlacionar registros | Logs e trilhas | Avançado | logs | log, logs, trilha, ipv4, ipv6, ip, cgnat, gps, timestamp, nat, vpn
Um log registra eventos observados por um componente. A trilha de auditoria relaciona registros suficientes para reconstituir, com limites explícitos, uma operação ou mudança de estado.
## Objetivos de aprendizagem
Interpretar identificadores e horários de fontes distintas, avaliar IP e geolocalização e documentar condições de retenção e integridade.
## Como se formam os registros
Logs de acesso documentam requisições e respostas. Os de aplicação registram eventos do fluxo de negócio. Autenticação registra fatores, tentativas e resultados. Segurança pode registrar controles de acesso, bloqueios e alterações de privilégios. Identificadores de sessão, transação, requisição e dispositivo têm escopos distintos. Documente quem emite cada identificador, sua duração, a possibilidade de reutilização e se a relação entre identificadores é persistida.
Um User-Agent declarado pode sugerir navegador e plataforma, mas pode ser genérico ou modificado. Identificadores de dispositivo podem ser criados pelo aplicativo, redefinidos ou compartilhados. Um cabeçalho que declara IP original só é confiável nos limites da cadeia de proxies configurada e documentada.
## Endereçamento, intermediação e localização
IPv4 tem 32 bits e IPv6 tem 128. Faixas privadas IPv4 e endereços IPv6 de escopo local podem se repetir em redes. NAT traduz endereços e, em muitos casos, portas. CGNAT pode colocar diversos assinantes sob o mesmo IPv4 público. Para correlacionar, podem ser necessários endereço público, porta de origem, protocolo, instante preciso e registros do operador, dependendo da topologia e de sua retenção. Um IP dinâmico muda de associação no tempo.
VPNs e proxies podem fazer o servidor registrar um ponto intermediário. Geolocalização por IP é estimativa cuja granularidade e atualização dependem da base. Coordenadas de dispositivo podem vir de GPS, Wi-Fi ou outras fontes; registre precisão declarada, horário e procedência. Um endereço IP, isoladamente, não identifica inequivocamente uma pessoa.
@logs | Dispositivo, intermediário e serviço podem observar endereços, portas e horários diferentes.
## Exemplo de correlação cronológica
Exemplo simulado. As faixas que começam por 198.51.100 e 203.0.113 são reservadas à documentação.
```
Fonte      Timestamp original                UTC        Identificador          Registro
Gateway    2026-05-01T10:03:50-03:00         13:03:50   requisição R42         198.51.100.14:53124
Auth       2026-05-01T13:03:51Z              13:03:51   sessão S17 · R42       fator aprovado
Aplicação  2026-05-01T10:04:01-03:00         13:04:01   TX9 · sessão S17       proposta V3 exibida
Aplicação  2026-05-01T10:04:09-03:00         13:04:09   TX9 · requisição R51   aceite registrado
```
Preserve o horário bruto e normalize somente quando houver fuso conhecido. Distinga hora do evento de hora de ingestão. Examine sincronização, deriva, granularidade, latência e duplicidades. Correlação forte combina identificadores específicos e outras relações controladas; proximidade temporal serve como indício a confrontar. Veja o [laboratório de logs](/artigos/laboratorio.html#logs).
## Aplicação judicial e limitações
Peça a semântica dos campos, recorte de exportação, filtros, intervalo, origem e política de retenção. Diferencie registro primário de tabelas montadas para apresentação. Avalie controle de acesso, segregação, registros de alterações e preservação criptográfica quando presentes. Rotação, descarte, relógio incorreto e ausência de fonte intermediária podem restringir a reconstrução.
## Equívocos comuns
Eventos na mesma sequência de segundos podem pertencer a sessões diferentes. A indicação de uma cidade por IP pode representar ponto de saída da rede. Um valor GPS com várias casas decimais pode ter precisão física inferior à sugerida pela formatação.
## Síntese
Registre cada fonte, preserve os horários brutos e explicite como os identificadores se encadeiam. Trate identidade, localização e intenção como questões separadas.
!RFC 3339 — Timestamps para protocolos internet | https://www.rfc-editor.org/rfc/rfc3339.html
!RFC 6598 e espaço compartilhado para CGN | https://www.rfc-editor.org/rfc/rfc6598.html
!RFC 6888 — Requisitos comuns de CGN | https://www.rfc-editor.org/rfc/rfc6888.html
!RFC 8200 — IPv6 | https://www.rfc-editor.org/rfc/rfc8200.html
!RFC 5737 — Endereços IPv4 para documentação | https://www.rfc-editor.org/rfc/rfc5737.html
!NIST SP 800-92 — Computer Security Log Management | https://csrc.nist.gov/pubs/sp/800/92/final
>ccb-digital-contestada, biometria-facial, falhas-software-prova-pericial
# computacao-forense-prova-judicial | Computação Forense e prova judicial | Computação Forense | Introdutório | forense | computação forense, perícia digital, perito judicial, evidência digital, materialidade
A Computação Forense aplica procedimentos documentados à identificação, preservação, exame e interpretação de vestígios digitais relevantes a uma questão técnica.
## Objetivos de aprendizagem
Reconhecer a materialidade digital e distinguir aquisição, exame, interpretação e apresentação dos resultados.
## Materialidade e aquisição
O objeto pode ser arquivo, dispositivo, serviço, aplicação, registro ou representação documental. Identifique o objeto de cada quesito, a fonte disponível, a relação com o fato alegado e os limites da obtenção. A aquisição lógica recupera objetos através de interfaces ou estruturas acessíveis. A física busca uma cópia de baixo nível dos dados acessíveis no suporte. Criptografia, SSDs, dispositivos móveis e serviços em nuvem podem restringir a abrangência. Não equipare aquisição de baixo nível à captura de todos os estados anteriores.
@forense | Da identificação ao relato, cada etapa deixa registros para revisão e reprodução.
## Controle das alterações
Imagens forenses são representações adquiridas com documentação da ferramenta, do formato e do escopo. Em mídia compatível, bloqueadores de escrita reduzem a possibilidade de gravação no suporte. Aquisição em sistema ativo pode alterar o estado; registre a justificativa, a sequência e os efeitos esperados. Verifique resumos criptográficos, mantenha o material preservado e examine cópias de trabalho verificadas.
### Temporalidade e reprodutibilidade
Preserve horários brutos, documente fusos e fontes de relógio. A reprodutibilidade exige versão, parâmetros, critérios, transformações, vínculos com a fonte e registro de resultados. A repetição com outro método pode ser adequada quando hipóteses alternativas dependem da ferramenta ou da interpretação.
## Aplicação judicial e limitações
Examine integralmente os elementos disponibilizados pertinentes ao objeto. Em autos compostos por relatórios, exportações e imagens, identifique o conteúdo observável e os controles que dependem de arquivos ou registros da origem. Uma representação documental tem valor informativo próprio, com limites de estrutura, proveniência e cobertura. Descreva como esses limites afetam cada resposta.
## Equívocos comuns
Uma recuperação de arquivo não estabelece sua utilização por uma pessoa. Uma visualização de um PDF não revela necessariamente sua estrutura. Uma ferramenta automatizada exige interpretação de seus resultados e mensagens.
## Síntese
Materialidade define o objeto examinado. Integridade relaciona estados, rastreabilidade documenta o percurso e temporalidade situa eventos. A suficiência é avaliada em relação à proposição sob exame.
!NIST SP 800-86 — Guide to Integrating Forensic Techniques into Incident Response | https://csrc.nist.gov/pubs/sp/800/86/final
!ISO/IEC 27037:2012 — Identificação, coleta, aquisição e preservação | https://www.iso.org/standard/44381.html
!ISO/IEC 27042:2015 — Análise e interpretação | https://www.iso.org/standard/44406.html
>cadeia-de-custodia-digital, metadados-documentos-digitais, assistente-tecnico-judicial
# cadeia-de-custodia-digital | Cadeia de custódia digital e preservação da evidência | Computação Forense | Intermediário | custodia | cadeia, custódia, preservação, integridade, aquisição, forense
A cadeia de custódia registra o percurso da evidência, desde a identificação até as transferências, os exames e a guarda. Sua qualidade depende da continuidade e da precisão dos registros.
## Objetivos de aprendizagem
Distinguir preservação de análise, relacionar os eventos de custódia e aplicar criticamente as referências ISO/IEC às etapas do exame.
## Identificação, aquisição e preservação
Atribua identificador persistente, documente a fonte, o escopo e a condição do objeto no momento da coleta. Registre responsável, horário e fuso, método, versão da ferramenta, hashes e o que o artefato adquirido representa. Controle acesso à cópia preservada e verifique a cópia de trabalho antes de examinar. Um recipiente físico exige identificação e controles adequados ao seu transporte.
@custodia | O registro liga artefato, responsável, instante, ação e estado em cada transferência.
## Seleção de método e documentação
O catálogo ISO lista a ISO/IEC 27037:2012 para identificação, coleta, aquisição e preservação; 27041:2015 para adequação e suficiência dos métodos; 27042:2015 para análise e interpretação; e 27043:2015 para princípios e processos de investigação de incidentes. Use cada uma segundo o escopo. A orientação de incidentes não define automaticamente o procedimento processual de um caso judicial.
### Exemplo simulado de registro
```
E01 | 12:00Z | Recebimento do arquivo A    | Operador X | SHA-256 registrado
E01 | 12:08Z | Geração de cópia de exame   | Operador X | resumo conferido
E01 | 14:20Z | Acesso à cópia de exame     | Operador Y | finalidade: extração
E01 | 15:10Z | Guarda da cópia preservada  | Operador X | acesso restrito
```
## Aplicação judicial e limitações
Em contexto penal brasileiro, os arts. 158-A a 158-F do CPP disciplinam cadeia de custódia no seu âmbito. Em outros contextos, os procedimentos de preservação e documentação auxiliam a avaliação da confiabilidade; a repercussão processual depende do regime aplicável. Quando a origem anterior ao recebimento está parcialmente documentada, delimite o ponto inicial demonstrado.
## Equívocos comuns
Um hash calculado no recebimento não reconstrói a trajetória anterior. Uma diferença entre o hash de um contêiner e o de seu conteúdo é esperada quando os objetos são distintos. Lacunas devem ser contextualizadas na hipótese examinada.
## Síntese
Cada transferência deve indicar o que mudou de estado, quando, por quem e com qual controle. Simule as etapas no [laboratório de cadeia de custódia](/artigos/laboratorio.html#custodia).
!ISO/IEC 27037:2012 | https://www.iso.org/standard/44381.html
!ISO/IEC 27041:2015 | https://www.iso.org/standard/44405.html
!ISO/IEC 27042:2015 | https://www.iso.org/standard/44406.html
!ISO/IEC 27043:2015 | https://www.iso.org/standard/44407.html
!Código de Processo Penal, arts. 158-A a 158-F | https://www.planalto.gov.br/ccivil_03/decreto-lei/del3689.htm
>computacao-forense-prova-judicial, hash-criptografico, logs-trilhas-auditoria
