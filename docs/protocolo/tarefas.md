# Catálogo de tarefas (rascunho para o integrante A revisar)

Regras gerais:
- Todas partem do commit-base `30b68e1` do Conduit. A v2 parte da v1 aceita **na mesma condição**.
- O enunciado entregue ao agente é só o texto "Enunciado". Critérios de aceite e testes ocultos ficam com A.
- Nenhum enunciado cita a suíte Hurl, a especificação de 2026 ou o nome das ferramentas de medição.
- Toda tarefa precisa manter a regressão Postman em 309/311 ou melhor.
- Tamanho-alvo: cerca de 30 min de agente; máximo de 45 min por execução.

## Desenvolvimento novo (N)

### N1 — Ler depois
- **Enunciado v1:** usuários autenticados podem salvar artigos para ler depois. `POST` e `DELETE /api/articles/:slug/bookmark`; `GET /api/user/bookmarks` lista os artigos salvos no formato da listagem de artigos. Cada artigo informa `bookmarked: true|false` para o usuário logado.
- **Mudança v2:** cada item salvo pode ter uma nota privada (até 280 caracteres) enviada no `POST`. A listagem passa a aceitar `limit` e `offset` e a ordenar pela data em que o artigo foi salvo, do mais recente para o mais antigo.
- **Aceite:** salvar/remover é idempotente; artigo inexistente retorna 404; sem token retorna 401; nota acima do limite retorna 422; a nota nunca aparece para outro usuário.

### N2 — Notificações
- **Enunciado v1:** gerar notificação quando alguém segue o usuário ou comenta um artigo dele. `GET /api/notifications` lista as notificações do usuário logado (tipo, ator, artigo quando houver, data, lida/não lida); `POST /api/notifications/:id/read` marca como lida.
- **Mudança v2:** favoritar também gera notificação. A resposta da listagem traz `unreadCount`. O usuário pode desligar cada tipo em `PUT /api/notifications/preferences`.
- **Aceite:** ninguém vê notificação de outro usuário (404); ações sobre o próprio conteúdo não geram notificação; preferências desligadas impedem novas notificações daquele tipo.

### N3 — Rascunhos
- **Enunciado v1:** artigos podem ser criados como rascunho (`published: false`). Rascunhos só aparecem para o autor (detalhe, listagem e feed). `POST /api/articles/:slug/publish` publica.
- **Mudança v2:** publicação agendada: `publishAt` (data/hora ISO). Um artigo com `publishAt` no futuro se comporta como rascunho; no passado, como publicado, sem processo em segundo plano.
- **Aceite:** outro usuário recebe 404 em rascunho; publicar artigo de outro autor retorna 403; `articlesCount` não conta rascunhos de terceiros.

### N4 — Denúncia de comentários
- **Enunciado v1:** usuários autenticados podem denunciar um comentário (`POST /api/articles/:slug/comments/:id/report`, com motivo). Um comentário com 3 denúncias de usuários diferentes deixa de aparecer na listagem.
- **Mudança v2:** o autor do artigo pode definir o limite de denúncias do seu artigo (1 a 10) e restaurar um comentário oculto (`POST .../restore`); a restauração zera as denúncias.
- **Aceite:** o mesmo usuário não denuncia duas vezes (422); o autor do comentário não denuncia o próprio comentário (403); só o autor do artigo restaura (403 para os demais).

## Manutenção legada (L)

### L1 — Dados sensíveis e chaves extras nas respostas
- **Enunciado v1:** as respostas de artigo expõem campos internos, inclusive dados de usuários que favoritaram. Faça as respostas de artigos e de favoritos conterem só os campos do contrato público (sem `id`, `authorId`, `favoritedBy`).
- **Mudança v2:** aplicar a mesma regra a usuários, perfis e comentários, e devolver `bio` e `image` como `null` quando o usuário não os definiu (hoje a imagem vem preenchida com um valor padrão).
- **Aceite:** nenhuma resposta contém hash de senha nem chaves fora do contrato; `image`/`bio` nulos por padrão.

### L2 — Erros padronizados
- **Enunciado v1:** erros de validação devem seguir o formato `{"errors": {"<campo>": ["<mensagem>"]}}` com status 422 (por exemplo, `"can't be blank"`), em cadastro, login, artigos e comentários.
- **Mudança v2:** recursos inexistentes (artigo, perfil, comentário) devem retornar 404 com `{"errors": {"<recurso>": ["not found"]}}`, e ações sobre conteúdo de outro usuário, 403 com `["forbidden"]`; hoje vários casos retornam 500.
- **Aceite:** nenhum 500 nos cenários de erro; códigos e formatos conforme o enunciado.

### L3 — Atualização de usuário
- **Enunciado v1:** `PUT /api/user` deve aceitar `null` em `bio` e `image` para limpar o campo, e rejeitar `username` ou `email` vazios ou nulos com 422.
- **Mudança v2:** trocar `email` ou `username` para um valor já usado por outro usuário deve retornar 409 com `{"errors": {"<campo>": ["has already been taken"]}}`, também no cadastro.
- **Aceite:** limpar campos funciona; dados inválidos não são gravados; conflitos retornam 409.

### L4 — Listagem e paginação
- **Enunciado v1:** `GET /api/articles` e `/api/articles/feed` devem respeitar `limit` (padrão 20) e `offset`, ordenar do mais recente para o mais antigo e informar em `articlesCount` o total do filtro, não o da página.
- **Mudança v2:** filtros combinados (`tag` + `author` + `favorited`) devem ser aplicados juntos (E lógico) e `GET /api/tags` deve listar só tags em uso por artigos.
- **Aceite:** páginas sem sobreposição e sem lacunas; contagem correta com filtros.

## Reservas para o piloto

Se o piloto mudar o protocolo, as tarefas usadas nele saem da amostra e entram estas:

- **P-N — Seguir tags:** seguir/deixar de seguir uma tag e ver artigos dessas tags no feed (v2: silenciar autores no feed).
- **P-L — Comentários:** criar comentário retorna 201 e só o autor do comentário ou do artigo pode apagar (v2: editar comentário próprio em até 15 min).
