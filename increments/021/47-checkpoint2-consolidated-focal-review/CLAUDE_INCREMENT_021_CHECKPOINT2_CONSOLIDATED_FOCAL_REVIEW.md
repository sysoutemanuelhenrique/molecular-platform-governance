# Fechamento focal independente consolidado do CP2 — Incremento 021

Claude, revisor independente (sessão separada do implementador) · 08/12/2026 · America/Sao_Paulo
Tarefa: `tasks/021-CHECKPOINT2-CONSOLIDATED-FOCAL-REVIEW.json` · Veredito: **APPROVE WITH NOTES** (fechamento focal; não é aprovação do checkpoint)

## 1. Snapshots e identidades

| Referência | Esperado | Observado (`git ls-remote`) |
|---|---|---|
| Despacho governance `docs/020-a-candidate1-review-20261020` | `0c640eba1eeae5920d29ec96ed2f5901d2cebfb7` | igual (descendente de `60b00b7`) |
| Código `feature/increment-021-receptor-materialization` | `856bcc5ac377f619febf7fc58643b50506303ef1` (parent `3390550`) | igual |
| Relatório R-EMPTY | `a4dd9e55c97dc26f30e96b00a75c119a21c62517` | igual |
| Relatório FR-01..06 | `8a689a58145eebf4834408d834a4e64df2d28696` | igual |
| Parecer independente anterior | `2be191ef39460ec860cf35ef878e05ed7b7d6e66` | igual |
| Main código / governance | `08b797e…` / `a47183d…` | iguais, preservadas |

Conferi tamanho, SHA-256 e blob Git de 22 inputs da tarefa e dos 59 do manifesto `CONSOLIDATED_FOCAL_REVIEW_INPUT_IDENTITIES.json`: **0 divergências**. Não houve motivo de interrupção.

## 2. Escopo verificado (git próprio)

- **Deltas.**
  - `2410e122..856bcc5`: exatamente os 4 caminhos permitidos (2 fontes, 2 testes; 1209+/26−).
  - `3390550..856bcc5`: apenas `receptor_parsing.py` e `test_receptor_parsing.py`.
  - `08b797e..856bcc5`: os 4 caminhos mais os 19 de fixtures, ou seja, os 23 caminhos cumulativos.
- **Fixtures.** As 19 fixtures estão byte-idênticas a `2410e122`/`3390550`. Não há mudança em storage, service, registry, CLI, dependências ou escopo científico.
- **Whitespace.** `git diff --check 2410e122..856bcc5 -- src tests/*.py`: 0 linhas. O whitespace depositado (NOTE-1) está intocado.
- **Produção.**
  - Há um único `except` novo, `pydantic.ValidationError`, em volta do construtor `rm.AtomObservation`.
  - 0 `assert`.
  - O import tardio está preservado: sem gemmi/rdkit em `sys.modules`, em modo normal e com `-O`.
  - O import novo de `pydantic.ValidationError` em `receptor_parsing` é dependência já declarada.
- **AST dos testes (2410e122→856bcc5).**
  - `test_receptor_parsing.py`: 0 removidas, 0 alteradas, 67 novas.
  - `test_receptor_materialization.py`: 0 removidas, 1 nova e 3 alteradas, qualificadas no §4.

## 3. Execução própria e resultados fornecidos

**Ambiente próprio:** Linux x86_64, Python 3.13.18, pytest 9.1.1, pydantic 2.13.5, sem RDKit e sem Windows. O Gemmi 0.7.5 é nativo, no mesmo build isolado do pin `5cc1c23` + nanobind v2.9.2 usado em 29/11, sem instalação global nem stub. Rodei a partir de cópias `git archive` de `856bcc5`, `3390550` e `2410e122`. O log completo está em `evidence/claude-cp2-consolidated-commands-and-environment.txt`.

| Medida | Própria (Linux, Gemmi nativo, sem RDKit) | Fornecida pelo implementador (Linux, com RDKit) |
|---|---|---|
| Coleta 2410e122 → 3390550 → 856bcc5 | 1603 → 1700 (+97) → 1710 (+10), 0 removidos | 1698 → 1795 → 1805 |
| Foco parsing+materialization | **355 passed** (parent 345) | 355 |
| Regressão 020 | **121 passed** | 121 |
| Suíte total HEAD | 1638 passed / 67 failed / 7 skipped | 1710 / 91 / 4 |
| Suíte total parent 3390550 | 1628 / 67 / 7 | 1700 / 91 / 4 |
| Desfechos comuns alterados | **0 em 1702**; 10 novos todos PASSED | 0 em 1795 |

**Coleta.** A diferença de 95 itens é constante nas três versões: são os dois módulos que fazem `importorskip("rdkit")`. Os +97 se dividem em 96 itens de parsing e 1 de materialization. Os +10 de R-EMPTY são 4 negativos, 3 positivos e 3 de estreiteza.

**Falhas.** As 67 falhas próprias são 65 de `test_atomic.py` (Route B falha fechada fora do Windows/NTFS) e 2 de `test_cli.py` (rdkit ausente). São os mesmos node IDs no parent. Isso não é suíte verde, mas também não há falha nova não ambiental. As 91 falhas fornecidas, com RDKit presente, são classificadas pelo implementador pela mesma causa; não as reexecutei.

**Windows.** Não foi executado nesta rodada por ninguém. Os números 1693/5 são históricos. É um limite declarado e não dispensa os gates Windows existentes.

**Discriminação (execução própria).**
- Testes do HEAD contra o código de `3390550`, filtrando R-EMPTY: 4 failed / 6 passed. Isso reproduz o resultado fornecido, agora com execução minha.
- Testes do HEAD contra o código de `2410e122`: 35 failed / 320 passed. Por grupo: FR-01 11, FR-02 1, FR-04 7, FR-05 2, FR-06 3 mais os 7 goldens re-pinados, R-EMPTY 4. Os testes novos de fato detectam os defeitos que corrigem.

**Sondas próprias pela função pública real `materialize_receptor_cif021`, no SHA final imutável.**
- **Reexecução das 108 sondas de 29/11:** só mudaram os desfechos pretendidos. Os dois contraexemplos de branch, a água sem seq e o modelo 2 inexistente passaram a INVALID_CIF/plan. Os row_keys K=0 mudaram de namespace. As outras 104 têm desfecho idêntico.
- **Sondas novas:** 33 casos de FR-01, FR-02, R-EMPTY e FR-06.
- **FR-04:** 42 execuções.
- **FR-06:** recomputação independente dos 7 goldens puros.

Scripts e saídas brutas: `evidence/claude-probe-*.py` e `evidence/claude-cp2-consolidated-native-probes.json`.

## 4. Disposição individual

| Item | Achado histórico | Disposição |
|---|---|---|
| FR-01 | MAJOR-5 / T021-072 | **CLOSED** |
| FR-02 | MAJOR-7 (ocorrência) | **CLOSED** |
| FR-03 | MAJOR-2 / A42-02 | **CLOSED** |
| FR-04 | MINOR-4 / A42-01 | **CLOSED** |
| FR-05 | MINOR-5 / O-2 / A42-02 | **CLOSED** |
| FR-06 | N-A | **CLOSED** |
| R-EMPTY | MAJOR-7 (validação do adaptador) | **CLOSED** |

Com isso, os cinco achados historicamente parciais (MAJOR-2, MAJOR-5, MAJOR-7, MINOR-4 e MINOR-5) e o N-A ficam **CLOSED** por evidência independente.

**FR-01 — CLOSED.** `_validate_retained_branched_atoms_against_scheme` mapeia cada átomo branched retido usando os namespaces documentados:
- `pdb_seq_num`→`auth_seq_id` (obrigatório);
- `pdb_asym_id`→`auth_asym_id`, quando informado;
- `pdb_ins_code`→`pdbx_PDB_ins_code`;
- `mon_id`→`label_comp_id`;
- `pdb_mon_id`→`auth_comp_id`, lido por ordinal e só quando as duas colunas existem.

`num` e `auth_seq_num` nunca são usados como alias. A comparação é literal, sem first-match nem reparo de grafo, e cada átomo tem de resolver para exatamente uma chave `(entity,num,mon_id)` declarada na lista.

Sondas próprias:
- Lista+scheme trocados contra os átomos: recusa INVALID_CIF/plan.
- Componente do átomo contradizendo o scheme: recusa.
- Scheme só de outro asym: recusa.
- Scheme ausente com ramo retido: recusa pela regra condicional preexistente (a lacuna que suspeitei na leitura do código não existe).
- `pdb_seq_num` diferente de `auth_seq_num`: aceito.
- Ramo válido, MAN não observado e link ausente: aceitos, com o ramo inteiro mantido.

22 testes permanentes nativos cobrem os dois contraexemplos, aliases de componente, inserção, numeração negativa/alfanumérica, microheterogeneidade, ambiguidade e a ausência de locador.

**Enriquecimento qualificado:** duas funções puras antigas ganharam `pdb_seq_num=("1",)` no scheme. Isso é necessário, porque sem locador o perfil agora recusa. As asserções antigas foram mantidas e uma asserção de mensagem foi acrescentada. Não é enfraquecimento.

**FR-02 — CLOSED.** A guarda explícita fica em `_build_atom_observations`, antes de `OccurrenceIdentity`. Uma água com `label_seq_id .` e `auth_seq_id ?` recusa com `MaterializationExecutionError INVALID_CIF/plan`, cadeia Execution→Adapter. O `'?'` citado em label_seq e o `'.'` citado em auth_seq continuam strings reais e são aceitos. A água só com auth é aceita. O modelo puro continua estrito.

**FR-03 — CLOSED.** Há 39 casos permanentes nativos:
- `_atom_site`: occupancy/B entre aspas simples, duplas ou multilinha; nulos citados; `_`; su antes do expoente; negativo; nan/inf.
- Controles que preservam o token: nulo real, zero, sinais/expoente, su.
- `formal_charge`: válidos `? . 0 -1 +1 01 -2`; inválidos `'1' "1" 1.5 1.0 abc 1_0 '?' ١`.
- NCS e tensor citados ou não finitos no derivado 1A2P real, pelo pipeline completo.

As sondas próprias equivalentes não mudaram no HEAD. A errata ao relatório `962ba452` está publicada (§6 do relatório FR) e identifica as extensões que não existiam.

**FR-04 — CLOSED.** O teste permanente roda a função pública com RAW real e os quatro documentos reais, em subprocessos com PYTHONHASHSEED 0/1/12345. A permutação de visita é efetiva: os dicts de categoria e de coluna são invertidos sobre os mesmos bytes, e o teste verifica que a primeira categoria visitada mudou. O teste recomputa row_key, connection_decisions_key e plan_key com um H escrito à mão e compara com goldens literais. Os 2 pares impossíveis continuam recusados.

Rodei por conta própria as 42 execuções (7 pares × 3 seeds × visita normal/invertida):
- cada par dá um único plan_key e um único SHA de saída;
- há 7 plan_keys distintos entre os pares;
- `raw_sha256`, `conn3_row_key`, `connection_decisions_key`, `plan_key` e `output_sha256` são idênticos aos literais `_FR04_GOLDENS`;
- meu H independente confere em todos.

Não há mock de sucesso nem asserção tautológica.

**FR-05 — CLOSED.** Testes no 3DG1 real mutado em memória:
- O modelo informado precisa existir no RAW: modelo 2 inexistente recusa.
- O resíduo nomeado precisa existir naquele modelo: o modelo 2 presente, contendo só outra água, recusa.
- O altloc informado precisa existir no modelo declarado.
- Um contexto completo num segundo modelo real excluído dá interseção zero e é válido.
- Um componente removido dá 1/0/0 e é válido.
- As grafias `01`/`+1`/nulo valem; citado, zero e negativo recusam.

São 20 casos permanentes nativos. A regra não foi estendida a categorias de resíduos ausentes, como pedia a qualificação O-2.

**FR-06 — CLOSED.**
- O ponto de chamada de `resolve_connection_decisions` usa `_struct_conn`, sem normalização global.
- Sonda nativa própria: no MINIMAL (2 conexões) e no 1A2P real (11 conexões depositadas), o `source_rows_key` de `_struct_conn` é exatamente o H dos row_keys das ConnectionDecisions em ordem de ordinal. É uma identidade só nos dois caminhos.
- Os nulos crus e a ordem de parceiros estão preservados (teste permanente).
- **Goldens:** só os 7 oráculos puros `_IDENTITY_BASIS_HASH_SEED_ORACLES` mudaram. Recomputei-os a partir dos dumps do parent `2410e122`, trocando só o row_key por um envelope `_struct_conn` meu e re-hasheando connection_decisions_key e plan_key. Os 7 pares conferem com os literais novos, e os valores do parent conferem com os literais antigos.
- Os 13 goldens do CP1 e as demais constantes estão inalterados na AST.

**R-EMPTY — CLOSED (no SHA final, execução própria).**
- `''`/`""` em label_comp_id, label_asym_id, auth_asym_id, label_atom_id, alt_id, `_atom_site.id` e auth_seq_id: `MaterializationExecutionError INVALID_CIF/plan`, cadeia exata Execution→`MaterializationAdapterError`→`pydantic_core.ValidationError`.
- A mensagem pública é fixa (98 caracteres), com o índice da linha e sem dump nem valor CIF.
- `entity_id ''` é recusado antes, pela guarda de entidade.
- `'ALA'` citado não vazio é aceito.
- KeyboardInterrupt, SystemExit(7), RuntimeError e ValueError injetados no construtor real propagam a mesma instância, com uma única chamada.
- `''` em struct_conn, `_entity`, `_struct_asym` e `_chem_comp` já sai tipado por outras guardas; não há captura nova além da autorizada.
- *Nota:* `pdbx_PDB_ins_code ''` é aceito. Isso é conforme, porque `insertion_token` é `Token|null` no SCHEMAS §1, e não NativeId.

A divulgação antes/depois feita pelo implementador numa árvore com patch sobre `3390550` não foi usada como prova. A prova acima é minha, no SHA `856bcc5`.

## 5. Preservação

- Os oito fechamentos independentes anteriores foram preservados. As 104 sondas não-alvo têm desfecho idêntico no HEAD; as interrupções e a ordem de tags estão cobertas pela suíte foco 355/355.
- **NOTE-1..4** preservadas. NOTE-4 foi reconfirmada pelo teste de 15 células, que continua passando.
- CP1, R-1, os 13 goldens, a verificação de saída, o import tardio e o NCS positivo/negativo original estão preservados.
- As qualificações do arquiteto foram respeitadas:
  - **O-1:** sem validador global de duplicatas.
  - **O-2:** atendida em FR-05.
  - **N-B:** registrada no relatório FR, sem reescrita de CIF.
  - **carry CP3:** `AuditRecord.source_entry_id` e a precedência do preflight continuam reservados, sem implementação.

## 6. Cenários

Matriz de 79 linhas: `evidence/claude-cp2-consolidated-scenario-matrix.csv`. Ela registra a classificação de `2be191ef`, a nova classificação e a base de evidência.

**Resultado: COVERED 79 · PARTIAL 0 · GAP 0.**
- O antigo parcial **T021-072** passa a COVERED por execução nativa própria mais testes permanentes.
- As obrigações de prova permanente 062, 154, 158 e 164–172 estão satisfeitas e foram executadas por mim.
- 041, 157 e 173 foram reconfirmados por sondas no HEAD.
- Os demais 65 são herdados de `2be191ef`, sem regressão. Não os declaro reexecutados um a um.

Cobertura de cenário não é o mesmo que contagem de itens do pytest.

## 7. Notas não bloqueantes

1. Windows/NTFS e RDKit não foram executados por mim. As 91 falhas fornecidas e as 67 minhas são ambientais (Route B / rdkit) e não são suíte verde. Os gates Windows existentes continuam válidos para o responsável.
2. MINOR-3: a contagem de chamadas no teste de interrupções continua sendo sugestão. A sonda própria de R-EMPTY mostra uma única chamada.
3. O-1 e N-B como qualificados. O carry de CP3 permanece.

Não encontrei nova violação concreta do contrato nem regressão.

## 8. Conclusão

FR-01..06 e R-EMPTY estão fechados no SHA imutável `856bcc5` por execução nativa própria. Os fechamentos anteriores e as NOTES estão preservados, a matriz de 79 cenários está toda coberta, e não há residual bloqueante. **O CP2 está pronto para a decisão do responsável.** Este parecer não aprova o checkpoint, não autoriza CP3/CP4 e não aciona nenhum agente.

Próximo ator: **Codex arquiteto**, que recebe o fechamento independente. Depois, a decisão do responsável sobre o CP2.

VERDICT: APPROVE WITH NOTES
READY FOR OWNER CP2 DECISION: YES
CHECKPOINT2 APPROVED: NO
CHECKPOINT3 IMPLEMENTATION AUTHORIZED: NO
CHECKPOINT4 IMPLEMENTATION AUTHORIZED: NO
INCREMENT 020-A: STAND-BY
INDEPENDENT NATIVE EXECUTION: YES (Gemmi 0.7.5 compilado do pin, Linux; não Windows, sem RDKit)
CODE REPOSITORY MODIFIED BY REVIEWER: NO
MAIN (CODE/GOVERNANCE) MODIFIED: NO
STATUS/TASKS MODIFIED BY REVIEWER: NO
PR OPENED: NO
AUTOMATED DISPATCH: NO
