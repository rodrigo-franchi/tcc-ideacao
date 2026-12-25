# Ambiente do experimento

Registro do passo 2 e 3 do Stage 2 (24/12/2026). Tudo roda em contêineres, para que qualquer integrante reproduza o mesmo ambiente.

## Projeto experimental

| Item | Valor |
|---|---|
| Repositório | https://github.com/gothinkster/node-express-realworld-example-app (MIT) |
| Commit-base | `30b68e1e881462b2f4164ea09ab4c4f5699c7b0b` (04/01/2024) |
| Stack | TypeScript 5.2.2, Express 4.18.2, Prisma 4.16.2, Nx 17.2.6, Jest 29.7.0 |
| Banco | PostgreSQL 16.16 (`postgres:16-alpine@sha256:e7642ac3e515…`) |
| Node | v20.20.2, npm 10.8.2 (`node:20-bookworm@sha256:8f693eaa7e0a…`) |

## Como subir

```bash
docker run -d --name conduit-db -e POSTGRES_PASSWORD=conduit -e POSTGRES_DB=conduit -p 127.0.0.1:5432:5432 postgres:16-alpine
export DATABASE_URL=postgresql://postgres:conduit@localhost:5432/conduit JWT_SECRET=dev-only
docker run --rm --network host -v $PWD:/app -w /app -e DATABASE_URL -e JWT_SECRET node:20-bookworm \
  bash -c "npm ci && npx prisma generate && npx prisma migrate deploy"
docker run -d --name conduit-api --network host -v $PWD:/app -w /app -e DATABASE_URL -e JWT_SECRET \
  -e NODE_ENV=development -e PORT=3000 node:20-bookworm npx nx serve api
```

`JWT_SECRET` e a senha do banco são valores locais de teste, não credenciais reais; o banco só escuta em `127.0.0.1`, para não ficar exposto na rede.

Tempo: `npm ci` + Prisma + testes nativos em 16 s; a API responde em menos de 1 min.

## Linha de base (sem nenhuma alteração no código)

| Suíte | Resultado |
|---|---|
| Testes nativos (`npx nx test api`) | 22 aprovados, 4 reprovados, 1 pendente (27). As 4 falhas ficam em `auth.service.test.ts` (mocks do Prisma). |
| Postman/newman da época (spec `a0767b8`, jan/2024, `postman/newman:6-alpine`) | 311 asserções, 309 aprovadas. As 2 falhas são a ordem de tags em "Articles by Tag". |
| Hurl atual (spec `4248dbe`, 20/11/2026, Hurl 8.1.0) | 13 arquivos, 0 aprovados; 210 asserções falham em 153 requisições (`--continue-on-error`). |

### Notas sobre a suíte Hurl

- Exige Hurl ≥ 8 (a 7.1.0 não aceita a função `count()` do JSONPath).
- `HOST` deve ser `http://localhost:3000`, sem `/api`: os arquivos `.hurl` já incluem `/api` no caminho.
- As falhas não são de ambiente: a especificação evoluiu em 2026 e o código de 2024 não acompanhou. Principais divergências:
  - imagem padrão preenchida onde a spec exige `null`;
  - chaves extras nas respostas (`id`, `authorId`, `favoritedBy`); a resposta de favoritar expõe o hash da senha do usuário;
  - formato das mensagens de erro (`errors.<campo>: ["is missing"]`, `forbidden`, `not found`);
  - códigos de status (por exemplo, 500 para slug/perfil inexistente onde a spec exige 404, e 200 onde exige 201);
  - paginação e listagem de tags.

## Decisão: régua de testes (24/12/2026, aprovada pelo Rodrigo)

- **Regressão:** a coleção Postman da época do código (spec `a0767b8`) é a régua de "nada quebrou". A linha de base são 309/311 asserções; uma execução não pode terminar com menos asserções aprovadas do que isso.
- **Tarefas legadas:** saem das divergências entre o código de 2024 e a suíte Hurl de 2026. Os testes ocultos dessas tarefas são escritos pelo integrante A a partir dos arquivos Hurl.
- **Fallback:** a troca para o `full-stack-fastapi-template` não é necessária, porque a suíte roda; o que falha é o código.
- **Ameaça:** os arquivos Hurl são públicos. O agente roda sem busca na web e o enunciado não cita a suíte.

## Versões fixadas

| Item | Versão | Situação |
|---|---|---|
| AI-DLC (`awslabs/aidlc-workflows`) | `v2.12.0`, commit `a278ff752ef08068e491adaebd191767e4e203d9` (09/12/2026), runtime `aidlc-copy-runtime-2.12.0.tar.gz`, harness `copilot` | fixada |
| GitHub Copilot CLI | ≥ 1.0.74 (mínimo exigido pelo AI-DLC) | registrar `copilot --version` no piloto |
| VS Code (se usado) | ≥ 1.130 | registrar `code --version` no piloto |
| Modelo | o mesmo nas duas condições | escolher no piloto e registrar o identificador exato |
| Temperatura | não configurável no Copilot | registrar como "padrão do produto" |
| Hurl | 8.1.0 | fixada |
| newman | `postman/newman:6-alpine@sha256:d9b5e780ead0…` | fixada |
