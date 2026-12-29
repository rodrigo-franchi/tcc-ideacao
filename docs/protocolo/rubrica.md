# Rubrica da revisão cega (rascunho para o integrante B)

O revisor recebe o diff de cada execução sem saber a condição: o script troca o nome da branch por um código aleatório e remove pastas e arquivos do AI-DLC (`.aidlc/`, `.github/agents|skills|hooks/aidlc*`, `aidlc-docs/`) antes de gerar o diff.

Escala de 1 (muito ruim) a 5 (excelente), com exemplos de âncora:

| Critério | 1 | 3 | 5 |
|---|---|---|---|
| Legibilidade | nomes confusos, funções longas | compreensível com esforço | lê-se sem esforço |
| Aderência à arquitetura | ignora controller/service/mapper | mistura camadas em poucos pontos | segue o padrão existente |
| Aderência no front | lógica de API espalhada nos componentes | mistura store e componente em poucos pontos | segue o padrão existente (store Pinia, serviços, componentes) |
| Duplicação | blocos copiados | pouca duplicação | nenhuma duplicação evitável |
| Tratamento de erros | erros engolidos ou 500 | cobre casos principais | todos os casos com status correto |
| Testes escritos pelo agente | nenhum | cobre o caminho feliz | cobre casos de erro |

Registro: uma linha por execução em `resultados/revisao-cega.csv` (`codigo, criterio, nota, comentario`). Discordâncias acima de 1 ponto entre dois revisores, quando houver dois, são discutidas e registradas.

## Auditoria dos esclarecimentos

Para cada execução, o B confere o log da sessão do agente contra os eventos `pergunta`: toda resposta do executor deve ser o texto literal do gabarito ou "Decida o que for mais razoável.", e nenhuma resposta pode aparecer sem pergunta. Desvios vão para `desvios.md` com o ID da execução. Essa auditoria não é cega quanto à condição, porque o log mostra o AI-DLC.
