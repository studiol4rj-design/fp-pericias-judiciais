# FP Pericias Judiciais

Site institucional estatico de Fernando Alves Pires Neto para divulgacao de servicos de pericia judicial e assistencia tecnica.

## Estrutura

- `index.html`: pagina inicial
- `sobre.html`: perfil profissional
- `especialidades.html`: areas de atuacao
- `contato.html`: canais de contato e formulario com envio para WhatsApp
- `assets/css/`: estilos do site
- `assets/js/contact.js`: montagem da mensagem do formulario para WhatsApp
- `assets/images/`: imagens e assets visuais

## Publicacao no GitHub Pages

1. Envie os arquivos para o repositorio no GitHub.
2. No GitHub, abra `Settings`.
3. Entre em `Pages`.
4. Em `Build and deployment`, selecione `Deploy from a branch`.
5. Escolha a branch `main` e a pasta `/root`.
6. Salve e aguarde a URL de publicacao.

URL publicada: https://fppericiasjudiciais.com.br/

## Central de Conhecimento

Os HTML estáticos são gerados a partir dos textos em `conhecimento/editorial/`.
Execute `python -B conhecimento/build.py` para gerar uma prévia com `noindex`
e sirva a raiz em localhost. SHA-256 e ECDSA usam Web Crypto e requerem
HTTPS ou localhost. As imagens renderizadas nos artigos são SVGs gerados
por `conhecimento/diagramas.py`. As capas PNG são usadas no compartilhamento.

Para publicar uma revisão aprovada, atualize a data editorial no gerador se
o conteúdo for revisado em outro dia e execute
`python -B conhecimento/build.py --publication-date AAAA-MM-DD` com a data
efetiva. Isso habilita a indexação e atualiza o sitemap, que deve ser validado
contra as URLs públicas após o deploy. O catálogo de recomendações da Gabi
é gerado no mesmo passo e o atendimento segue usando a integração existente.
