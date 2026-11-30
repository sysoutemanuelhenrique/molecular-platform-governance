# Recebimento da entrega residual do CP2 — Incremento 021

Codex arquiteto · 29/11/2026 · America/Sao_Paulo.

## 1. Snapshot e entrega verificados

| Entrada | Identidade remota confirmada |
|---|---|
| Coordenação | `09d9356eae784f1960db181501fbe4d835cdab93` |
| Código entregue | `3390550c2c8c3b7b9d7921f9e4acc47266ffefb7` |
| Parent único do código | `2410e1220febd79cfc81f348720429bb1ac28cfe` |
| Relatório | `claude/021-cp2-focal-residual-corrections-20261129` @ `8a689a58145eebf4834408d834a4e64df2d28696` |
| Parent único do relatório | `09d9356eae784f1960db181501fbe4d835cdab93` |
| Parecer independente anterior | `2be191ef39460ec860cf35ef878e05ed7b7d6e66` |
| Main código / governance | `08b797e0985e123ffd4d7ca7e5a5e8f040e63851` / `a47183dfec8213c765ed43ae482c8c227760a3d5` |

Manifesto e árvores Git conferidos por conta própria: 23 blobs de código/fixtures e sete saídas próprias do relatório em tamanho, LF, SHA-256 e SHA-1 Git. O delta de código modifica somente os quatro caminhos autorizados; as 19 fixtures/manifests anteriores estão byte-idênticas. Sete arquivos novos no relatório, todos em `35-checkpoint2-implementation/evidence/claude-*`; sem alteração central ou histórica. Normativos e autorização preservados com suas identidades. Nenhum SHA divergente.

Principal entregue: `claude-cp2-focal-residual-corrections-report-20261129.md`, 257 linhas, 19.781 bytes, SHA-256 `aab0d42ccecf81150f230e42e46b38be246ed6b6f9f8c6e8d2622fa5841b73c3`. O manifesto inclui 23 fontes/fixtures, seis outras saídas e exclui a si mesmo, cuja identidade foi conferida pela árvore remota.

## 2. Recebimento dos seis grupos

| Grupo | Entrega concreta observada em código/testes | Estado |
|---|---|---|
| FR-01 | Mapeamento de átomos branched por scheme/lista e namespaces fonte; testes nativos permanentes | Recebido, fechamento independente pendente |
| FR-02 | Guarda da ocorrência sem label/auth seq e teste de erro tipado com causa | Recebido; R-EMPTY adicional qualificado abaixo |
| FR-03 | Casos numéricos permanentes e errata factual preservando o relatório anterior | Recebido, fechamento independente pendente |
| FR-04 | Sete pares pela função pública, RAW/quatro documentos reais, seeds e inversão de visita | Recebido, fechamento independente pendente |
| FR-05 | Modelo realmente existente/contexto/altloc e testes permanentes | Recebido, fechamento independente pendente |
| FR-06 | Categoria canônica `_struct_conn` e oráculos CP2 deliberadamente atualizados | Recebido, fechamento independente pendente |

Os oito fechamentos independentes anteriores, quatro NOTES e qualificações O-1/N-B são preservados. Não reimplementar ou reauditar esses grupos por preferência. A errata foi publicada e a limitação residual das anotações do derivado NCS foi registrada, sem reescrever os arquivos científicos. O carry `source_entry_id` continua reservado ao CP3, sem autorização de implementação.

AST própria: 30 funções novas (29 parsing, uma materialization), nenhuma removida ou duplicada. Duas funções de teste puras existentes foram enriquecidas com o localizador `pdb_seq_num`; demais funções antigas mantêm sua AST. Os sete oráculos puros CP2 foram atualizados fora dos corpos dessas funções, com derivação fornecida para confronto pelo revisor. Não apresento essas verificações como execução nativa ou fechamento de goldens.

## 3. Execução fornecida e execução própria

Implementador: Linux, Python 3.13.18, Gemmi 0.7.5 nativo, RDKit 2026.3.6 presente, Pydantic 2.14.4. Foco **345 passed**, regressão 020 **121 passed**, suíte **1700 passed / 91 failed / 4 skipped**, **1795 coletados**. Parent no mesmo ambiente: **1603 passed / 91 failed / 4 skipped**, **1698 coletados**; relatório/log declaram zero mudanças nos 1698 desfechos comuns. As 91 falhas declaradas são 65 atomic, 25 promotion_service, uma CLI, todas ligadas à Route B indisponível fora do Windows. Não chamar isso de suíte verde, nem transformar falha ambiental em regressão do CP2.

O aumento de 67 para 91 falhas em relação ao ambiente do revisor anterior tem contexto declarado: agora há RDKit, portanto os dois módulos antes ausentes são coletados e outros caminhos alcançam a Route B. A comparação relevante fornecida é HEAD contra seu parent **no mesmo ambiente**, não contagens cruzadas sem controle. Os quatro skips exigem ambiente sem RDKit. Windows não foi executado nesta entrega; as contagens antigas Windows continuam históricas/fornecidas.

Contei os 97 node IDs adicionados no arquivo publicado: FR-01=22, FR-02=5, FR-03=39, FR-04=8, FR-05=20, FR-06=3; total 97. A aritmética 1698+97=1795 e 248+97=345 confere. Isso é verificação estática dos registros fornecidos, não coleta ou pytest próprios.

Execução própria: Python 3.12.14, sem Gemmi/pytest/RDKit, sondas puras normal e `-O` sobre os módulos exatos em cópia externa. Os contraexemplos de branch e modelo inexistente agora recusam INVALID_CIF/plan; o ponto de chamada da conexão usa `_struct_conn`. A rejeição de identificador vazio pelo DTO continua sendo ValidationError. Não executei o pipeline público nativo nem a suíte. Não executei git diff --check em checkout; a varredura própria das linhas Python acrescentadas/modificadas está limpa. Nenhum repositório de código foi modificado.

## 4. Qualificação R-EMPTY — residual de MAJOR-7

O próprio relatório entregue informa uma observação pendente: `_atom_site.label_comp_id ''` é recusado por `AtomObservation`, mas deixa escapar `pydantic.ValidationError` sem código/fase. O escape público nativo é evidência explícita do implementador; minha sonda reproduz o erro no construtor real e a leitura do caminho confirma que a construção não tem tradução estreita. Não alego reprodução pública nativa própria.

**Disposição: corrigir dentro da autorização CP2 existente, antes de despachar o fechamento independente.** O tipo NativeId não vazio já está no SCHEMAS §1; a taxonomia de execução está no §16 e no escopo aceito de MAJOR-7. Não se pede novo validador científico: a entrada já é recusada, falta comunicar essa recusa pelo erro tipado. A restrição anterior de FR-02 evitou o implementador ampliar o catch sem decisão; esta qualificação fornece a decisão arquitetural concreta.

Solução preferida: capturar **somente `pydantic.ValidationError` em torno da construção individual de `rm.AtomObservation` dentro de `_build_atom_observations`**. Repropagar `MaterializationAdapterError('INVALID_CIF', template limitado com índice fonte) from error`. A fronteira pública já traduz esse erro de adaptador para `MaterializationExecutionError(INVALID_CIF, phase='plan') from error`. Não capturar ValidationError em volta de todo o parser/planner/service, nem Exception/BaseException. Não concatenar o dump do ValidationError ou valores CIF livres em nova mensagem pública; preservar a causa privadamente.

Prova exigida: reprodução nativa antes da correção, teste permanente do caso original e pequeno conjunto representativo de outro NativeId já inválido, controles válidos e cadeia de causas. Não mudar o conjunto de RAWs aceitos, schemas, enum, catálogo, precedência ou lógica química. Preservar KI/SystemExit, os 345 controles de foco e todos os testes/fixtures/goldens anteriores. Allowlist desta correção fica ainda menor: somente `src/molecular/receptor_parsing.py` e `tests/test_receptor_parsing.py`.

## 5. Próximo gate

Tarefa ativa: `tasks/021-CHECKPOINT2-ADAPTER-VALIDATION-ERROR-CORRECTION.json`. É uma correção curta de taxonomia, com testes e relatório próprios, dentro do CP2 previamente autorizado. Não exige nova aprovação do mesmo checkpoint. Não repetir FR-01..FR-06 nem editar a entrega atual para fingir que o item não existia.

Após o commit exato corrigido e suas evidências estarem publicados, o arquiteto identifica esse novo snapshot e prepara **um único fechamento focal independente** dos residuais recebidos mais R-EMPTY. Não criar tarefa de revisão executável com HEAD futuro/desconhecido. O recebimento atual não declara fechamento independente de nenhum residual, não aprova CP2 e não autoriza CP3/CP4. Nenhum agente foi acionado automaticamente.

RESIDUAL DELIVERY RECEIVED: YES
ADAPTER ERROR CORRECTION PREPARED: YES
READY FOR INDEPENDENT FINAL FOCAL DISPATCH: NO (R-EMPTY)
READY FOR OWNER CP2 DECISION: NO
CHECKPOINT2 APPROVED: NO
CHECKPOINT3 IMPLEMENTATION AUTHORIZED: NO
FINAL SPECIFICATION FROZEN: YES
INCREMENT 020-A: STAND-BY
CODE REPOSITORY MODIFIED BY ARCHITECT: NO
AUTOMATED DISPATCH: NO
