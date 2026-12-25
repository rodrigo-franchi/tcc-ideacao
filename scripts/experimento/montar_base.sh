#!/usr/bin/env bash
# Monta o código-base do experimento (api/ + web/) a partir de commits fixos, num commit reproduzível.
# Uso: montar_base.sh <destino>   (o hash final deve ser igual a COMMIT_BASE em executar.py)
set -euo pipefail
DEST=${1:?destino}
API_REPO=https://github.com/gothinkster/node-express-realworld-example-app
API_COMMIT=30b68e1e881462b2f4164ea09ab4c4f5699c7b0b
WEB_REPO=https://github.com/realworld-apps/vue-realworld-example-app
WEB_COMMIT=d461064469586211b0d9c87457e47093e8e6116e
SPEC_REPO=https://github.com/realworld-apps/realworld
SPEC_COMMIT=4248dbe042138a357578c15a655a38c12abba353
TMP=$(mktemp -d); trap 'rm -rf "$TMP"' EXIT
buscar() { git init -q "$TMP/$1"; git -C "$TMP/$1" fetch -q --depth 1 "$2" "$3"; git -C "$TMP/$1" checkout -q FETCH_HEAD; }
buscar api "$API_REPO" "$API_COMMIT"
buscar web "$WEB_REPO" "$WEB_COMMIT"
buscar spec "$SPEC_REPO" "$SPEC_COMMIT"
[ ! -e "$DEST" ] || { echo "$DEST já existe" >&2; exit 1; }
mkdir -p "$DEST/api" "$DEST/web/realworld/assets"
git -C "$TMP/api" archive HEAD | tar -x -C "$DEST/api"
git -C "$TMP/web" archive HEAD | tar -x -C "$DEST/web"
# O tema visual vem do submódulo da especificação; só ele é copiado (a suíte E2E fica fora, como o Postman).
cp -r "$TMP/spec/assets/theme" "$DEST/web/realworld/assets/theme"
rm -rf "$DEST/web/.gitmodules" "$DEST/web/playwright.config.ts" "$DEST/web/.github" "$DEST/api/.github"
printf 'VITE_API_URL=http://localhost:3000/api\n' > "$DEST/web/.env.development"
cat > "$DEST/README.md" <<'MD'
# Conduit (RealWorld)

- `api/`: back-end (Node, Express, Prisma, PostgreSQL). Roda em `http://localhost:3000/api`.
- `web/`: front-end (Vue 3, Vite, Bun). Roda em `http://localhost:8080` e usa a API acima.

Subir: banco PostgreSQL em `localhost:5432`; em `api/`, `npm ci && npx prisma migrate reset --force && npx nx serve api`; em `web/`, `bun install && bun run serve`.
MD
cd "$DEST"
git init -q -b main
git add -A
export GIT_AUTHOR_NAME="tcc-experimento" GIT_AUTHOR_EMAIL="tcc@example.invalid" GIT_COMMITTER_NAME="tcc-experimento" GIT_COMMITTER_EMAIL="tcc@example.invalid"
export GIT_AUTHOR_DATE="2026-12-25T00:00:00+00:00" GIT_COMMITTER_DATE="2026-12-25T00:00:00+00:00"
git -c commit.gpgsign=false commit -q -m "código-base do experimento: api@${API_COMMIT:0:7} + web@${WEB_COMMIT:0:7} + tema@${SPEC_COMMIT:0:7}"
git rev-parse HEAD
