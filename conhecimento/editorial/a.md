# metadados-documentos-digitais | Metadados em documentos digitais | Metadados e evidências | Intermediário | arquivo | metadados, exif, xmp, iptc, exiftool
Metadados ajudam a testar hipóteses sobre a origem e a cronologia de um arquivo. Sua interpretação depende da camada técnica, do software que os gravou e do caminho percorrido pelo arquivo até o exame.
## Objetivos de aprendizagem
Identificar famílias de metadados, interpretar campos temporais e distinguir observações técnicas de inferências sobre a produção de um documento.
## O que existe além do conteúdo visível
Metadados descritivos identificam ou contextualizam o conteúdo, como título, descrição e autor declarado. Os estruturais descrevem a organização, como páginas, objetos e hierarquia. Os administrativos tratam de gestão, direitos e histórico. Os técnicos registram características como dimensões, codificação, dispositivo e aplicativo. Um mesmo campo pode cumprir mais de uma função.
@arquivo | O conteúdo renderizado, a estrutura interna e os atributos do sistema de arquivos são camadas distintas.
### EXIF, XMP e IPTC
EXIF é comum em fotografias e pode conter fabricante, modelo, exposição, horário de captura, orientação e campos GPS. XMP codifica propriedades extensíveis em RDF/XML. IPTC padroniza propriedades editoriais como autoria declarada, crédito, descrição e direitos, com mapeamentos que incluem XMP e, para parte do vocabulário, o formato legado IIM. Campos parecidos em famílias diferentes podem divergir. Preserve grupo e nome ao comparar.
### PDF e sistema de arquivos
Um PDF pode conter dicionário de informações, pacote XMP, objetos, imagens incorporadas e revisões incrementais. Creator tende a indicar o aplicativo de origem declarado, e Producer, o software que gerou ou converteu o PDF. Objetos incorporados podem ter metadados próprios. Datas do volume ou do arquivo recebido são uma camada externa e dependem do sistema e da forma de cópia.
## Tempo, dispositivos e localização
Criação, modificação e último acesso representam eventos diferentes. O último acesso pode estar desativado, ser atualizado por leitura ou ser tratado com granularidade diferente. Em ambientes Unix-like, ctime indica alteração de estado do inode, como permissões, e tem semântica diferente de birth time. Preserve o valor bruto, identifique o fuso e a precisão e só converta a UTC se houver fundamento. Um horário 09:42:18−03:00 equivale a 12:42:18Z. Um horário sem offset admite hipóteses, inclusive configuração inadequada do relógio.
Coordenadas EXIF podem estar em graus, minutos e segundos acompanhadas de referência Norte/Sul ou Leste/Oeste. Preserve a referência, a precisão e a origem declarada. A presença de coordenadas comprova a existência do campo no artefato examinado. A localização no mundo físico exige corroboração.
## Extração simulada com ExifTool
O comando abaixo é de leitura. A saída foi criada para fins educacionais. Os grupos indicam a proveniência técnica dos campos.
```
exiftool -G1 -a -s foto-exemplo.jpg
[ExifIFD] DateTimeOriginal : 2026:03:18 09:42:18
[ExifIFD] OffsetTimeOriginal : -03:00
[IFD0] Make : Fabricante de demonstração
[XMP-dc] Creator : Autor declarado de demonstração
[System] FileModifyDate : 2026:03:19 11:11:02-03:00
```
## Aplicação judicial e limitações
Um arquivo nato-digital nasce em meio eletrônico. Uma cópia pode preservar todos os bytes ou resultar de exportação, conversão ou recompressão. Um documento digitalizado representa um suporte anterior por meio de captura. Anote a proveniência, calcule o hash do material recebido, registre a versão da ferramenta e coteje os campos com registros externos. Diante de um PDF compilado, descreva os elementos que podem ser efetivamente examinados e os que a compilação pode ter removido.
## Equívocos comuns
Datas divergentes podem refletir campos com semântica distinta. Edição, remoção e regeneração são possíveis tanto em conversões legítimas quanto em manipulações. Um nome no campo Author é uma declaração registrada no arquivo, enquanto a atribuição de autoria exige evidências adicionais.
## Síntese
Pergunte quem gravou cada campo, em qual camada, com que semântica e em qual contexto. A ausência de metadados relevantes limita o exame; o conteúdo visível e outros vestígios continuam passíveis de análise.
!CIPA — Padrões técnicos de imagem e EXIF | https://www.cipa.jp/e/std/std-sec
!ExifTool — Tag Names | https://exiftool.org/TagNames/
!IPTC Photo Metadata Standard 2025.1 | https://www.iptc.org/std/photometadata/specification/IPTC-PhotoMetadata-2025.1.html
!Adobe — XMP specifications | https://developer.adobe.com/xmp/docs/xmp-specifications/
>hash-criptografico, cadeia-de-custodia-digital, prints-como-prova-judicial
# hash-criptografico | Hash criptográfico e integridade digital | Hash e integridade | Intermediário | hash | sha256, sha-256, md5, sha1, sha-1, sha512, sha-512, hash, checksum
Uma função hash associa uma sequência de bytes a um resumo de tamanho fixo. O resultado permite verificar a integridade em relação a uma referência identificada e documentada.
## Objetivos de aprendizagem
Comparar algoritmos, interpretar igualdade e divergência de resumos e demonstrar o efeito avalanche com SHA-256.
## Propriedades criptográficas
Uma função determinística gera o mesmo resumo para a mesma sequência de bytes. Resistência à pré-imagem é a dificuldade de encontrar uma mensagem para um resumo dado. Resistência à segunda pré-imagem é a dificuldade de encontrar outra mensagem com o mesmo resumo de uma mensagem conhecida. Resistência a colisões é a dificuldade de encontrar quaisquer duas entradas distintas com o mesmo resumo. Como o espaço de saídas é finito, colisões existem mesmo para algoritmos fortes.
### MD5, SHA-1, SHA-256 e SHA-512
MD5 produz 128 bits e SHA-1 produz 160 bits. Ataques de colisão publicados comprometem seu uso como referência única em contextos adversariais. SHA-256 e SHA-512 pertencem à família SHA-2 e produzem respectivamente 256 e 512 bits. Em hexadecimal, cada caractere representa quatro bits. Identifique o algoritmo junto ao resumo.
## Efeito avalanche na prática
Uma modificação pequena na entrada tende a espalhar diferenças pelos bits do resultado. O diagrama compara SHA-256 dos textos UTF-8 abc e abd, sem quebra de linha. A quantidade de bits alterados varia por par; teste novas entradas no laboratório.
@hash | Comparação calculada com SHA-256 para dois textos que diferem no último caractere.
## Aplicação judicial e limites
Registre algoritmo, identificador do artefato, tamanho, horário, fonte, ferramenta e etapa da cadeia de custódia. Compare o mesmo objeto lógico, do primeiro ao último byte. Uma exportação de PDF pode manter a aparência e alterar os bytes; um contêiner forense pode ainda ter um resumo próprio e um resumo da carga adquirida.
Hashes diferentes, calculados sob as mesmas condições, demonstram diferença de bytes. Investigam-se a natureza e a causa da diferença. Hashes iguais com SHA-256 sustentam correspondência dos bytes ao padrão verificado. A força da comparação depende também da confiabilidade do resumo de referência e do seu registro.
## Equívocos comuns
Igualdade de hashes, isoladamente, não comprova autoria, origem ou legitimidade de uma contratação. Um hash produzido após o recebimento estabelece uma referência a partir daquele ponto. Alterar o nome externo de um arquivo pode deixar intacto o resumo de seu conteúdo.
## Síntese
O hash responde à pergunta de integridade em relação a uma referência. Autenticidade, atribuição e temporalidade exigem evidências próprias. Acesse o [laboratório SHA-256](/artigos/laboratorio.html#hash).
!NIST FIPS 180-4 — Secure Hash Standard | https://csrc.nist.gov/pubs/fips/180-4/final
!NIST CSRC — Hash Functions | https://csrc.nist.gov/projects/hash-functions
!RFC 6151 — Considerações de segurança sobre MD5 | https://www.rfc-editor.org/rfc/rfc6151.html
!RFC 6194 — Considerações de segurança sobre SHA-1 | https://www.rfc-editor.org/rfc/rfc6194.html
>cadeia-de-custodia-digital, assinatura-digital-eletronica, metadados-documentos-digitais
# biometria-facial | Biometria facial: da captura ao resultado verificável | Biometria facial | Avançado | quadrantes | biometria, selfie, prova de vida, liveness, pad, face, facial, score, limiar, quadrante, landmarks, reconhecimento
Uma imagem, um resultado de comparação e uma decisão do sistema representam eventos diferentes. Compreender como se relacionam ajuda a formular quesitos sobre identidade, qualidade da captura e vínculo com uma operação.
## Objetivos de aprendizagem
Distinguir as tarefas do sistema, interpretar landmarks, pose e qualidade, compreender métricas de erro e identificar os registros necessários para uma verificação independente.
## Detecção, verificação e identificação
Biometria usa características físicas ou comportamentais em um processo de reconhecimento. Detecção localiza um rosto na imagem. Na verificação 1:1, o sistema compara uma amostra a uma referência vinculada à identidade alegada. Na identificação 1:N, pesquisa uma galeria e pode retornar candidatos, lista ordenada ou nenhum candidato segundo a política. Reconhecimento facial é a categoria abrangente. Captura de selfie prova a existência de uma imagem no conjunto examinado; o percurso até aquela imagem requer evidências de origem e registro.
@selfie | Captura, comparação e verificação de apresentação são controles independentes.
## Anatomia, quadrantes e pontos de referência
### Quadrantes, simetria e regiões
O eixo sagital projetado e a linha pupilar podem dividir didaticamente uma vista frontal em quatro quadrantes. As figuras usam o avatar institucional da Gabi e variações produzidas para ensino. Nas marcações, direita e esquerda são do observador. A linha ocular não divide necessariamente regiões anatômicas de forma simétrica. Compare região ocular e periocular, ponte e base nasal, região oral e contorno mandibular. Assimetrias naturais e projeção em perspectiva influenciam comparações; o desenho é um recurso analítico e didático, sem impor uma técnica universal aos algoritmos.
@quadrantes | Quadrantes à vista do observador delimitados pela linha pupilar e pelo eixo mediano projetado.
### Landmarks, distâncias e vetores
Landmarks são pontos estimados na imagem, como cantos dos olhos, base nasal, comissuras dos lábios e mento. Podem orientar alinhamento geométrico e controle de qualidade. A distância interpupilar em pixels é ilustrativa; medida física exige calibração e condições de captura. Razões entre distâncias podem reduzir o efeito de escala em uma mesma projeção, mas continuam sensíveis a pose e perspectiva. Um embedding é um vetor aprendido pelo modelo, que pode ser comparado por similaridade de cosseno ou por distância, conforme o sistema. Nenhum componente precisa corresponder a uma medida anatômica interpretável.
@landmarks | Pontos de referência marcados manualmente no retrato da Gabi, personagem virtual da FP Perícias Judiciais.
@proporcoes | A distância interpupilar A e a largura oral B usam as coordenadas da figura, sem escala física. A razão B/A pode ser calculada com as unidades mostradas.
## Pose e qualidade da captura
Yaw é a rotação lateral em torno do eixo vertical; pitch é a inclinação para cima ou para baixo em torno do eixo transversal; roll é a rotação no plano da imagem em torno do eixo de profundidade. Convenções de sinal dependem do sistema. Iluminação lateral cria sombras e prejudica detalhes. Resolução baixa e compressão forte reduzem informação. Óculos, cabelo, máscaras, expressão, envelhecimento e variações fisiológicas podem alterar a amostra e afetar a comparação.
@pose | Três variações do retrato da Gabi ilustram yaw, pitch e roll. Os ângulos das imagens são aproximados.
@qualidade | As variações mostram como iluminação lateral e enquadramento incompleto afetam os detalhes visíveis.
@comparacao | As vistas frontal e oblíqua ilustram o efeito da pose. A figura não apresenta medição de similaridade.
## Como o sistema toma uma decisão
A sequência ilustrativa compreende captura, detecção e qualidade, alinhamento, extração do vetor e comparação. Uma política combina resultado, limiar e demais requisitos. A posição exata da prova de vida depende da arquitetura. Um score pode crescer com a similaridade ou ser expresso como distância, cujo sentido se inverte. Escalas e limiares dependem de fornecedor, modelo, versão, modo e condições de uso. Um score 74 em uma escala fictícia de 0 a 100 é um valor daquela escala, não um percentual de certeza da identidade.
@biometria | Fluxo ilustrativo de processamento facial e decisão sob uma política definida.
@limiar | Em escala fictícia crescente, score 74 supera o limiar 70; o resultado depende apenas da regra didática.
### FMR, FNMR, FAR e FRR
FMR mede a proporção de comparações de pessoas diferentes que passam no limiar e FNMR, a proporção de comparações da mesma pessoa que não passam. FAR e FRR descrevem aceitações e rejeições falsas conforme o protocolo, frequentemente em nível de tentativa ou transação, podendo incluir falha de captura, tentativas múltiplas e regras operacionais. Examine denominador, população, desenho experimental e ponto de operação. Um limiar mais rigoroso costuma reduzir falsos matches e elevar falsos não matches para o mesmo conjunto de dados. Em 1:N, tamanho da galeria e métricas de identificação exigem tratamento próprio.
## Prova de vida e PAD
A detecção de apresentação indevida, PAD, avalia se a amostra apresentada ao sensor é compatível com o tipo de apresentação esperado. Prova de vida pode envolver controles ativos ou passivos e pode ser um componente do PAD. Resultado de PAD, qualidade da captura, comparação e vínculo com uma transação devem ser rastreados separadamente. O NIST SP 800-63B-4 estabelece requisitos para seu escopo de autenticação digital; o documento é referência técnica e seu enquadramento deve ser verificado antes de aplicar requisitos a outro contexto.
## Contratações eletrônicas e limites probatórios
Localize a captura e sua referência, os identificadores de sessão e transação, score bruto, limiar aplicado, sentido da decisão, versão, qualidade, resultado PAD, horários e fuso. Estabeleça se essas informações vieram do motor, da aplicação integradora ou de relatório derivado. Correlacione com a versão da proposta apresentada e com o evento de aceite. Ausência de registros pode impedir a reprodução ou verificação independente sob as condições originais.
## Equívocos comuns
Uma selfie isolada não comprova necessariamente identidade, manifestação de vontade ou autoria da contratação. Um match pode ser tecnicamente compatível com a regra do motor e ainda carecer de vínculo demonstrado com o documento questionado. Um resultado abaixo do limiar admite causas como qualidade inadequada ou mudança na aparência.
## Síntese
Examine captura, qualidade, comparação, PAD, decisão e vinculação ao fato em camadas. Use as [simulações faciais](/artigos/laboratorio.html#face) para observar os conceitos em retratos da Gabi.
!NIST FRTE — Verificação 1:1 | https://pages.nist.gov/frvt/html/frvt11.html
!NIST FRTE — Identificação 1:N | https://pages.nist.gov/frvt/html/frvt1N.html
!NIST SP 800-63B-4 — Authentication and Authenticator Management | https://pages.nist.gov/800-63-4/sp800-63b.html
!Schroff, Kalenichenko e Philbin — FaceNet (CVPR 2015) | https://openaccess.thecvf.com/content_cvpr_2015/html/Schroff_FaceNet_A_Unified_2015_CVPR_paper.html
!NIST FATE — Presentation Attack Detection | https://pages.nist.gov/frvt/html/frvt_pad.html
!NIST FRTE — Demographic Effects | https://pages.nist.gov/frvt/html/frvt_demographics.html
>ccb-digital-contestada, logs-trilhas-auditoria, metadados-documentos-digitais
