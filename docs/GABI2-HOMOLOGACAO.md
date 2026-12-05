# Gabi 2.0 — preparação de integração (branch de homologação)

Este documento registra a preparação da integração antes da ativação no site público. O script da Gabi 2.0 passa a ser incluído no HTML na publicação de produção.

## Infraestrutura confirmada em 05/12/2026

- Páginas do site: GitHub Pages, repositório `studiol4rj-design/fp-pericias-judiciais`, branch `main`.
- Entrada existente: `index.html` contém `a[data-gabi-open]` com fallback `/contato.html`; o HTML também carrega `/gabi/widget.js`.
- Backend atual: Workers `fp-gabi-publica` e `fp-gabi-consulta` no Cloudflare, com banco D1 `fp-gabi-conversas`.
- Novo motor: `C:\Infraestrutura\Gabi2.0` no Dell01; Node.js 24, SQLite persistente, cache, histórico e indexação. **Não possui ainda hospedagem HTTPS pública.**

## Decisão sobre hospedagem

**Vercel não é requisito.** Para reaproveitar a infraestrutura existente, a primeira opção a homologar é **Cloudflare Workers + banco D1 isolado**. A implantação não é cópia direta, pois o código atual depende de `node:sqlite`, servidor `node:http` e sistema local de arquivos; requer adaptação dos módulos de armazenamento, sessão, índices, cache e endpoints ao runtime Cloudflare. D1 não deve compartilhar registros com `fp-gabi-conversas` na homologação.

Alternativa técnica: hospedar Node.js em servidor persistente com HTTPS, backup e monitoramento, conservando SQLite ou migrando para Postgres. Vercel Functions por si só **não substituem um servidor Node permanente com SQLite em disco persistente**; escolher Vercel exigiria adaptar a arquitetura e utilizar armazenamento remoto.

## Integração do site — somente após backend homologado

O arquivo `assets/js/gabi2-popup.js` foi adicionado **somente a esta branch**, sem referência no HTML público. Ele exige um endpoint HTTPS explícito via `data-gabi-url`; sem configuração, não faz nada.

Após disponibilizar URL real e validar:

1. Garantir que o backend HTTPS responde, inclusive consentimento, histórico, perguntas, cache, exclusão e limites, sem usar o Dell01 como servidor público.
2. Homologar fluxo de solicitação de retorno e notificações ao perito. Não captar dados sem canal administrativo e política de retenção.
3. Em uma publicação única e reversível, remover o script antigo `/gabi/widget.js` e incluir:
   `<script src="/assets/js/gabi2-popup.js" data-gabi-url="https://ORIGEM-REAL-VALIDADA/" defer></script>`
4. Validar clique em `a[data-gabi-open]`: janela independente, sem iframe, navegador com controles nativos de fechar/minimizar/maximizar; se popup bloqueado, link original `/contato.html` permanece operacional.
5. Testar no desktop e mobile, métricas, segurança e restauração do widget anterior.

A página de origem **não pode garantir ocultar a barra de endereços**: isso depende do navegador.

## Critério de reversão

Restaurar a referência ao script anterior e retirar a inclusão do popup em um único commit. Não alterar nem excluir Workers atuais durante a homologação.

## Pendências reais

- Portar o motor Node/SQLite para a opção de hospedagem escolhida e testar paridade funcional.
- Provisionar base isolada com backups; configurar segredos fora do Git.
- Testar volume/custo, políticas e alertas; configurar um canal seguro de notificação.
- Deploy em origem HTTPS independente e teste E2E; somente então ativar na `main`.

**Não publicar esta branch no domínio principal antes das etapas acima.**
