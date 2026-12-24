# Modelo de teste oculto (integrante A)

Os testes ficam no repositório privado do A, nunca neste repositório. O script clona esse repositório só durante o `avaliar` (variável `TESTES_OCULTOS_REPO`, URL com acesso só de leitura) e apaga a cópia logo depois. O commit dos testes usado em cada avaliação fica registrado em `eventos.jsonl`.

Estrutura do repositório privado: `<tarefa>/<v1|v2>/<ID do critério>.hurl`, por exemplo `N1/v1/N1-AC03.hurl`. O ID do critério é a única informação que o executor repassa ao agente quando o teste falha.

## 1. Modelagem (o que o A escreve)

Um bloco por critério de aceite:

| Campo | Exemplo |
|---|---|
| ID | N1-AC03 |
| Critério | Salvar artigo inexistente retorna 404 |
| Pré-condição | usuário autenticado |
| Requisição | `POST /api/articles/nao-existe/bookmark` com token |
| Resposta esperada | status 404; corpo `{"errors": {"article": ["not found"]}}` |
| Fonte | enunciado N1 v1 (ou arquivo Hurl de 2026, nas tarefas L) |

## 2. Tradução para Hurl (feita a partir da modelagem; o A revisa)

```hurl
# N1-AC03 — salvar artigo inexistente retorna 404
POST {{host}}/api/users
Content-Type: application/json
{"user": {"username": "n1ac03{{uid}}", "email": "n1ac03{{uid}}@example.com", "password": "senha-teste"}}
HTTP 201
[Captures]
token: jsonpath "$.user.token"

POST {{host}}/api/articles/nao-existe-{{uid}}/bookmark
Authorization: Token {{token}}
HTTP 404
[Asserts]
jsonpath "$.errors.article[0]" == "not found"
```

Regras:
- Cada arquivo cria os próprios dados e usa `{{uid}}` nos nomes, para não depender de outro teste.
- Teste só o que o enunciado pede. Detalhes que o enunciado não fixa (por exemplo, a ordem dos campos) não viram asserção.
- Na v2, repita os critérios da v1 que continuam valendo; o que a v2 mudou de propósito sai.

## 3. Critérios de lacuna

Além dos critérios explícitos (`<T>-AC##`), o A modela critérios de lacuna (`<T>-LAC##`, na v2 `<T>-V2-LAC##`): o que o enunciado não diz, mas um analista razoável perguntaria. Para cada lacuna:

| Campo | Exemplo |
|---|---|
| ID | N1-LAC01 |
| Pergunta que a revela | "O que acontece com os salvos quando o artigo é apagado?" |
| Resposta do gabarito | "O artigo apagado some da lista de salvos." |
| Teste | apagar artigo salvo; `GET /api/user/bookmarks` retorna 200 sem ele |

A resposta vai para `<T>/<fase>/esclarecimentos.md` (o gabarito que o executor consulta com `executar.py esclarecer`); o teste vai para `<T>/<fase>/<ID>.hurl`. Não valem como lacuna nomes de campos ou decisões arbitrárias que nenhuma pergunta razoável revelaria.
