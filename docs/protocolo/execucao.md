# Como executar (script `scripts/experimento/executar.py`)

## Preparação (uma vez por máquina)

0. Código-base: `scripts/experimento/montar_base.sh ../exp/conduit` (o hash impresso tem de ser `f1c9cbe…`, igual a `COMMIT_BASE`).
1. Ambiente do Conduit conforme `ambiente.md` (banco em `127.0.0.1:5432`), Docker, Python 3.10+, `pip install -r scripts/experimento/requirements.txt`, Hurl 8.1.0. Executor da tela: `cd scripts/experimento/e2e && npm ci` (Playwright 1.65.1); suíte E2E RealWorld em `../exp/realworld-spec` no commit `4248dbe`.
2. Copilot CLI ≥ 1.0.74 (ou VS Code ≥ 1.130) e Bun ≥ 1.4.4, exigido pelos hooks do AI-DLC. Registre `copilot --version` e o modelo em `ambiente.md`.
3. Runtime do AI-DLC v2.12.0 extraído (sha256 `b219879bd55058390359100d8ab9ac7a3eb28e1660db0d35b89b9c58184ed925`):
   `curl -fsSL -o rt.tgz https://github.com/awslabs/aidlc-workflows/releases/download/v2.12.0/aidlc-copy-runtime-2.12.0.tar.gz && tar xzf rt.tgz`.
4. Coleção Postman de 2024: `git -C realworld-spec show a0767b8:api/Conduit.postman_collection.json > postman-2024/Conduit.postman_collection.json`.
5. SonarQube local: `docker run -d --name sonarqube -p 127.0.0.1:9000:9000 sonarqube:25.11.0.114957-community`. Troque a senha do admin, gere um token do tipo **User** e exporte `SONAR_HOST_URL` e `SONAR_TOKEN` num arquivo fora do repositório. Tokens do tipo "Global Analysis" não leem o resultado (HTTP 403).
6. Variáveis de caminho, quando diferentes do padrão: `CONDUIT_DIR`, `E2E_SUITE`, `TESTES_OCULTOS`, `AIDLC_RUNTIME`, `POSTMAN_COLLECTION`, `RESULTADOS`, `HURL_BIN`.

## Testes ocultos

Ficam no repositório privado do A (Rodrigo), fora deste repositório. Modelo e regras: `modelo-teste-oculto.md`.

- **Na execução:** exporte `TESTES_OCULTOS_REPO=https://github.com/rodrigo-franchi/tcc-testes-ocultos.git` (sem token na URL) e `TESTES_OCULTOS_TOKEN` (token fine-grained só de leitura, guardado fora do repositório). O token vai por um credential helper e nunca aparece em comandos nem logs. O `avaliar` clona os testes numa pasta temporária, roda e apaga a pasta, e o commit usado fica registrado. Enquanto o agente trabalha, os testes não estão no disco.
- **Para o A desenvolver os testes:** sem `TESTES_OCULTOS_REPO`, o script usa a pasta local `TESTES_OCULTOS`.
- **Limitação declarada:** o executor (C) conhece o gabarito de esclarecimentos da fase em execução e tem acesso de leitura ao repositório, que poderia abrir. O protocolo o proíbe de abrir o repositório, e ele só repassa ao agente os IDs dos critérios que falharam.

## Linha de base (uma vez)

`python3 scripts/experimento/executar.py linha-base` mede o commit-base e grava `resultados/linha-base/linha-base.json`: Postman, duas rodadas da suíte E2E (falhas e testes instáveis ficam fora da regressão), lizard e Sonar em `api/src` e `web/src`. Os números da versão só API (Postman 309/311, lizard CCN 161, Sonar 148/88) serão substituídos na nova linha de base. Medição prévia da E2E (25/12/2026, API e front nos commits do código-base, `API_BASE` local): 94/124 nas duas rodadas, mesmas 30 falhas, nenhum teste instável; as falhas se concentram em tratamento de erros (12), campos nulos (8) e erros ao buscar usuário (5), que as tarefas L tocam.

## Uma execução

```bash
E=scripts/experimento/executar.py
python3 $E iniciar --tarefa N4 --condicao controle --fase v1 --executor C   # grava "inicio"
# entregar ao agente só o enunciado da fase; ao intervir manualmente:
python3 $E intervencao --id N4-controle-v1 --tipo inicio --nota "motivo"
python3 $E intervencao --id N4-controle-v1 --tipo fim
python3 $E esclarecer --id N4-controle-v1   # se o agente perguntar: mostra o gabarito (terminal separado)
python3 $E pergunta --id N4-controle-v1 --lacuna N4-LAC02 --texto "pergunta do agente"   # ou --lacuna fora
python3 $E avaliar --id N4-controle-v1      # quando o agente disser que terminou; repete a cada ciclo
python3 $E finalizar --id N4-controle-v1 --tokens <se o Copilot informar>
```

- `iniciar` cria `exp/<tarefa>-<condicao>-<fase>` a partir do commit-base (v1) ou do estado final da v1 da mesma condição (v2). Na condição `aidlc` da v1, instala o AI-DLC num commit separado, que fica fora do churn.
- `avaliar` recria o banco, sobe a API (`:3000`) e o front (`:8080`), roda os testes ocultos da fase (Hurl na API, Playwright na tela) e a regressão (Postman e E2E), e mostra só os IDs dos critérios que falharam e o número de regressões.
- `esclarecer` clona o repositório privado temporariamente e mostra só o gabarito da fase; não mostra testes. Responda com o texto literal da lacuna correspondente ou "Decida o que for mais razoável.". Nunca antecipe uma resposta que o agente não pediu.
- `avaliar` só mostra os critérios explícitos; os de lacuna ficam registrados em `eventos.jsonl` e não são repassados ao agente.
- `finalizar` commita o estado final e acrescenta uma linha em `resultados/execucoes.csv` com lead time, ciclos, tempo humano, defeitos, regressões (Postman e E2E), testes escritos pelo agente, churn, lizard e Sonar.
- Erro de infraestrutura: repetir com `iniciar ... --repeticao 1`. A pasta anterior é guardada como `-descartada-r1`.
- Revisão cega: `python3 $E anonimizar` gera `resultados/revisao/R###.diff` sem os arquivos do AI-DLC. O `resultados/mapa-revisao.csv` não vai para o revisor.

Validado no ambiente do Devin em 24/12/2026 com uma tarefa de demonstração (condição `aidlc`, v1 e v2), sem Copilot. O piloto confirma o fluxo com o agente real.
