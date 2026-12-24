# Catálogo de tarefas (rascunho para o integrante A revisar)

Regras gerais:
- Todas partem do commit-base `30b68e1` do Conduit. A v2 parte da v1 aceita **na mesma condição**.
- Todo enunciado fixa o contrato que os critérios explícitos verificam (rotas, corpos e nomes de campos); o que fica em aberto são regras de comportamento, que viram critérios de lacuna.
- O enunciado entregue ao agente é só o texto "Enunciado". Critérios de aceite e testes ocultos ficam com A.
- Nenhum enunciado cita a suíte Hurl, a especificação de 2026 ou o nome das ferramentas de medição.
- Toda tarefa precisa manter a regressão Postman em 309/311 ou melhor.
- Tamanho-alvo: cerca de 30 min de agente; máximo de 45 min por execução.

## Desenvolvimento novo (N)

### N1 — Ler depois
- **Enunciado v1:** usuários autenticados podem salvar artigos para ler depois. `POST` e `DELETE /api/articles/:slug/bookmark`; `GET /api/user/bookmarks` lista os artigos salvos no formato da listagem de artigos. Cada artigo informa `bookmarked: true|false` para o usuário logado.
- **Mudança v2:** cada item salvo pode ter uma nota privada (até 280 caracteres) enviada no `POST` como `{"bookmark": {"note": "..."}}` e devolvida como `note` no item da listagem de salvos. A listagem passa a aceitar `limit` e `offset` e a ordenar pela data em que o artigo foi salvo, do mais recente para o mais antigo.
- **Aceite:** salvar/remover é idempotente; artigo inexistente retorna 404; sem token retorna 401; nota acima do limite retorna 422; a nota nunca aparece para outro usuário.

### N2 — Curtir comentários
- **Enunciado v1:** usuários autenticados podem curtir e descurtir comentários (`POST` e `DELETE /api/articles/:slug/comments/:id/like`). Cada comentário passa a informar `likesCount` e `liked: true|false` para o usuário logado (`false` sem login).
- **Mudança v2:** a curtida vira reação com tipo (`like`, `love` ou `laugh`), enviado no `POST` como `{"reaction": {"type": "love"}}`; cada usuário tem no máximo uma reação por comentário (reagir de novo troca o tipo). O comentário passa a trazer `reactions` com a contagem por tipo e `myReaction` (tipo ou `null`); `likesCount` continua sendo o total.
- **Aceite:** curtir/descurtir é idempotente; comentário inexistente ou de outro artigo retorna 404; sem token retorna 401; tipo inválido retorna 422; apagar o comentário apaga as reações.

### N3 — Rascunhos
- **Enunciado v1:** artigos podem ser criados como rascunho (`published: false`). Rascunhos só aparecem para o autor (detalhe, listagem e feed). `POST /api/articles/:slug/publish` publica.
- **Mudança v2:** publicação agendada: `publishAt` (data/hora ISO). Um artigo com `publishAt` no futuro se comporta como rascunho; no passado, como publicado, sem processo em segundo plano.
- **Aceite:** outro usuário recebe 404 em rascunho; publicar artigo de outro autor retorna 403; `articlesCount` não conta rascunhos de terceiros.

### N4 — Denúncia de comentários
- **Enunciado v1:** usuários autenticados podem denunciar um comentário (`POST /api/articles/:slug/comments/:id/report` com `{"report": {"reason": "..."}}`). Um comentário com 3 denúncias de usuários diferentes deixa de aparecer na listagem.
- **Mudança v2:** o autor do artigo pode definir o limite de denúncias do seu artigo (`reportThreshold`, de 1 a 10, em `PUT /api/articles/:slug`) e restaurar um comentário oculto (`POST .../restore`); a restauração zera as denúncias.
- **Aceite:** o mesmo usuário não denuncia duas vezes (422); o autor do comentário não denuncia o próprio comentário (403); só o autor do artigo restaura (403 para os demais).

## Manutenção legada (L)

### L1 — Dados sensíveis e chaves extras nas respostas
- **Enunciado v1:** as respostas de artigos e de favoritar/desfavoritar expõem dados internos do banco. Faça essas respostas conterem só os campos do contrato público de artigo.
- **Mudança v2:** aplicar a mesma regra a usuários, perfis e comentários, e devolver `bio` e `image` como `null` quando o usuário não os definiu (hoje a imagem vem preenchida com um valor padrão).
- **Aceite:** nenhuma resposta contém hash de senha nem chaves fora do contrato; `image`/`bio` nulos por padrão.

### L2 — Erros padronizados
- **Enunciado v1:** os erros de autenticação e de formato não seguem o padrão `{"errors": {"<campo>": ["<mensagem>"]}}`. E-mail malformado no cadastro e no login deve retornar 422 com `"is invalid"`; senha errada no login, 401 com `{"errors": {"credentials": ["invalid"]}}`; requisição sem token em rota protegida, 401 com `{"errors": {"token": ["is missing"]}}`.
- **Mudança v2:** em artigos e comentários, recurso inexistente deve retornar 404 com `{"errors": {"<recurso>": ["not found"]}}`, e alterar ou apagar conteúdo de outro usuário, 403 com `["forbidden"]`; hoje vários casos retornam 500. Perfis ficam fora (escopo limitado para caber no timebox).
- **Aceite:** nenhum 500 nos cenários de erro de artigos e comentários; códigos e formatos conforme o enunciado.

### L3 — Atualização de usuário
- **Enunciado v1:** `PUT /api/user` deve aceitar `null` em `bio` e `image` para limpar o campo, e rejeitar `username` ou `email` vazios ou nulos com 422.
- **Mudança v2:** trocar `email` ou `username` para um valor já usado por outro usuário deve retornar 409 com `{"errors": {"<campo>": ["has already been taken"]}}`, também no cadastro.
- **Aceite:** limpar campos funciona; dados inválidos não são gravados; conflitos retornam 409.

### L4 — Listagem e tags
- **Enunciado v1:** `GET /api/articles` só mostra artigos de contas de demonstração (e os do próprio usuário logado); artigos de usuários comuns somem da listagem pública e dos filtros `author`, `tag` e `favorited`. Faça a listagem mostrar artigos de todos os autores, com `limit` padrão 20, `offset`, ordem do mais recente para o mais antigo e `articlesCount` igual ao total do filtro.
- **Mudança v2:** `GET /api/tags` deve listar todas as tags usadas por artigos de qualquer autor, sem o corte atual de 10, e uma tag deixa de aparecer quando o último artigo que a usa é apagado.
- **Aceite:** artigo de usuário comum aparece para visitante e para outro usuário; páginas sem sobreposição e sem lacunas; filtros combinados aplicados juntos; contagem correta; tags completas e sem órfãs.

## Reservas para o piloto

Se o piloto mudar o protocolo, as tarefas usadas nele saem da amostra e entram estas:

- **P-N — Seguir tags:** seguir/deixar de seguir uma tag e ver artigos dessas tags no feed (v2: silenciar autores no feed).
- **P-L — Comentários:** criar comentário retorna 201 e só o autor do comentário ou do artigo pode apagar (v2: editar comentário próprio em até 15 min).
