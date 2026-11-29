# Correções residuais focais do CP2 — Incremento 021

Claude implementador (sessão separada do revisor independente) · 29/11/2026 · America/Sao_Paulo
Tarefa: `tasks/021-CHECKPOINT2-FOCAL-RESIDUAL-CORRECTIONS.json` · Status da entrega: **ENTREGUE PARA RECEBIMENTO DO ARQUITETO; fechamento independente pendente**

## 1. Autorização, snapshots e identidades

Autorização: a mensagem literal do responsável que autoriza o CP2 (registrada na tarefa, `owner_message_literal`). O despacho direto de Emanuel nesta sessão, em 29/11/2026, confirmou o escopo: correções FR-01..FR-06, testes, commit e push dentro da allowlist, e relatório em branch própria do governance. Não houve PR, merge nem alteração de main. CP3/CP4 não foram implementados.

| Referência | Esperado | Observado (`git ls-remote`, antes do trabalho) |
|---|---|---|
| Despacho governance `docs/020-a-candidate1-review-20261020` | `09d9356eae784f1960db181501fbe4d835cdab93` | igual |
| Código `feature/increment-021-receptor-materialization` (entrada) | `2410e1220febd79cfc81f348720429bb1ac28cfe` | igual |
| Parecer focal `claude/021-cp2-focal-review-20261129` | `2be191ef39460ec860cf35ef878e05ed7b7d6e66` | igual |
| Relatório anterior `claude/021-cp2-review-corrections-20261125` | `962ba452c41a0529295d258339326734aaeb612b` | igual |
| Main código / governance | `08b797e0985e…` / `a47183dfec82…` | iguais, preservadas |

Conferi tamanho e SHA-256 de 14 inputs da tarefa: reconciliação, verificação do arquiteto, manifesto de inputs, fontes primárias, três sondas, especificação congelada, quatro anexos, brief e registro de autorização. Conferi também os 3 blobs do parecer listados na tarefa (principal `030cd02f…`, matriz `60fefe2c…`, manifesto `cba0f663…`). Resultado: 0 divergências.

O `CLAUDE.md` do governance ainda descreve o papel de revisor do 020-A. Esse texto está desatualizado frente a `STATUS.md` e à tarefa ativa, e prevalecem a tarefa e a instrução direta do responsável. Registro isso sem editar o arquivo.

## 2. Ambiente e natureza da execução

**Tudo o que está neste relatório foi executado em Linux, nesta sessão na nuvem.** O ambiente foi:
- Linux x86_64 (glibc 2.39) e CPython 3.13.18;
- venv descartável fora do repositório, sem instalação global;
- `gemmi==0.7.5`, wheel nativo do PyPI (cp313-manylinux_2_28), sem stub;
- `rdkit==2026.3.6`, pydantic 2.14.4, pytest 9.2.0 e PyYAML 6.0.4.

Os pins e o `pyproject.toml` não foram alterados. Comandos e saídas literais estão em `claude-focal-residual-test-logs.txt`.

**Não executei Windows/NTFS.** Os números Windows anteriores (1698 coletados, 1693 passed / 5 skipped) continuam sendo apenas evidência fornecida. A validação Windows segue como gate real do checkpoint, e esta execução Linux não a substitui.

## 3. Disposição por grupo

Commit de código: `3390550c2c8c3b7b9d7921f9e4acc47266ffefb7`, cujo parent único é `2410e122`. O commit toca apenas os 4 arquivos da allowlist e não acrescenta fixtures. Os oito fechamentos independentes (MAJOR-1/3/4/6, MINOR-1/2/3/6) e as NOTES 1–4 foram preservados sem reauditoria: nenhum teste antigo foi removido, e só três asserções/fixtures puras foram enriquecidas (FR-01, abaixo).

### FR-01 — MAJOR-5 / T021-072 (produção + testes nativos)

A função nova `_validate_retained_branched_atoms_against_scheme` (`receptor_materialization.py`) é chamada por `compute_category_decisions` depois das checagens compostas list↔link↔scheme já fechadas, que permanecem intactas e continuam recusando primeiro.

Cada átomo branched retido é mapeado à sua linha de `_pdbx_branch_scheme` pelos localizadores documentados pela wwPDB, cada um no próprio namespace:

| Campo do scheme | Campo do átomo |
|---|---|
| `asym_id` | `label_asym_id` |
| `entity_id` | `label_entity_id` |
| `pdb_seq_num` | `auth_seq_id` (obrigatório) |
| `pdb_asym_id` | `auth_asym_id` (quando informado) |
| `pdb_ins_code` | `pdbx_PDB_ins_code` (null real = null real) |
| `mon_id` | `label_comp_id` |
| `pdb_mon_id` | `auth_comp_id` (só quando os dois existem) |

Regras do mapeamento:
- `auth_comp_id` é lido por ordinal da tabela `_atom_site` fonte, sem estender o DTO congelado e sem inferi-lo do label.
- `auth_seq_num` nunca é tratado como alias de `pdb_seq_num`, e `num` nunca é tratado como numeração de autor.
- IDs de autor são comparados literalmente, sem normalização numérica (`01` ≠ `1`).
- O átomo precisa resolver para exatamente uma chave `(entity_id,num,mon_id)` declarada na lista. Na micro-heterogeneidade, a escolha é feita pela chave completa, nunca por first-match.

Recusam com INVALID_CIF/plan: localizador ausente, localizador contraditório, componente contraditório, inserção sem coluna e mapeamento ambíguo. Não há reparo de grafo. Linhas de scheme sem átomo (monômero não observado) e leaving atoms sem coordenadas continuam aceitas.

Fixtures puras enriquecidas, com justificativa no próprio código: `test_remaining_retained_categories_individually` e `test_branch_compound_references_reject_wrong_endpoint_and_swapped_scheme` ganharam `pdb_seq_num=("1",)`, o localizador do átomo `b-man`. As asserções antigas ficaram inalteradas. No caso do scheme trocado, adicionei a verificação de que a recusa vem da checagem composta original.

| Teste permanente (`tests/test_receptor_parsing.py`) | Nós | Desfecho Linux |
|---|---|---|
| `test_fr01_native_valid_branch_kept_whole` | 1 | aceito, list/link/scheme mantidos inteiros |
| `test_fr01_native_declared_unobserved_monomer_and_coordinate_free_leaving_atoms_accepted` | 1 | aceito |
| `test_fr01_native_absent_branch_link_is_unavailability_not_invention` | 1 | aceito, sem link na saída |
| `test_fr01_native_component_contradictions_refused` (os 2 contraexemplos do revisor + pdb_mon_id↔auth_comp_id) | 3 | INVALID_CIF/plan |
| `test_fr01_native_locator_namespaces_positive` (auth 401/402 ≠ num; `-3`/`7B`; alias NDG; inserção A; pdb_asym_id nulo) | 5 | aceito |
| `test_fr01_native_label_component_never_inferred_as_author_component` | 1 | aceito |
| `test_fr01_native_microheterogeneity_resolved_by_full_component_key` | 1 | aceito (BMA e MAN) |
| `test_fr01_native_missing_or_ambiguous_mapping_refused` | 8 | INVALID_CIF/plan com mensagem específica |
| `test_fr01_native_original_compound_checks_still_refuse_first` | 1 | INVALID_CIF/plan (checagem antiga) |

### FR-02 — MAJOR-7 (guarda estreita + teste nativo)

Em `_build_atom_observations` (`receptor_parsing.py`), uma linha sem `label_seq_id` e sem `auth_seq_id` reais levanta `MaterializationAdapterError("INVALID_CIF")` antes de `OccurrenceIdentity`. A captura estreita existente converte o erro em `MaterializationExecutionError(INVALID_CIF, phase="plan") from error`. Não há `except` amplo, nem captura de `ValidationError`. O modelo puro e o CP1 ficam inalterados, e KI/SystemExit continuam nos 14 controles.

| Teste | Nós | Desfecho |
|---|---|---|
| `test_fr02_occurrence_without_label_or_auth_seq_is_typed_invalid_cif_plan` | 1 | INVALID_CIF/plan, causa `MaterializationAdapterError`, não pydantic |
| `test_fr02_distinguishable_occurrences_still_accepted` (só auth; `'.'` e `'?'` citados preservados na saída) | 3 | aceito |
| `test_fr02_label_seq_only_occurrence_accepted` | 1 | aceito |

**Observação nova, não corrigida por estar fora do escopo estreito:** um `NativeId` citado vazio (ex.: `label_comp_id ''`) ainda escapa como `ValidationError` de `AtomObservation`. É preexistente, e a tarefa restringe FR-02 à guarda de seq. Fica para qualificação do arquiteto.

### FR-03 — MAJOR-2 (testes permanentes + errata)

Não houve mudança de produção: o comportamento já existia. Os testes FR-03 também passam contra o código do parent, o que prova o comportamento em caráter permanente, sem reescrita científica.

| Teste | Nós | Desfecho |
|---|---|---|
| `test_fr03_atom_site_numeric_malformed_or_quoted_refused`: occupancy/B com aspas simples, duplas e multilinha; `'?'`/`'.'` citados; `1_000`; `1.2(4)e3`; occupancy negativa; B `1_0`/`nan`; occupancy `inf` | 14 | INVALID_CIF/plan |
| `test_fr03_atom_site_numeric_valid_tokens_preserved`: nulos reais, zero, sinais, expoente e su; token idêntico na saída | 5 | aceito |
| `test_fr03_formal_charge_valid_integer_or_real_null_preserved` (`?` `.` `0` `-1` `+1` `01` `-2`) | 7 | aceito, token idêntico |
| `test_fr03_formal_charge_quoted_float_or_non_integer_refused` (`'1'` `"1"` `1.5` `1.0` `abc` `1_0` `'?'` e `١`) | 8 | INVALID_CIF/plan; o dígito árabe-índico dá INVALID_CIF/parse, recusado pelo próprio Gemmi |
| `test_fr03_real_1a2p_quoted_or_nonfinite_ncs_component_refused` (matriz/vetor citados, NaN, inf, no `1A2P_ncs_isolated.cif` real) | 4 | INVALID_CIF/plan |
| `test_fr03_real_1a2p_tensor_quoted_or_nonfinite_refused_and_valid_families_accepted`: U citado/NaN; família B renomeada aceita; B citado recusa | 1 | conforme |

Não há faixa nem cálculo químico de carga. `+1`/`01` são aceitos como grafias de inteiro. IDs nativos e operadores não são convertidos em números.

### FR-04 — MINOR-4 / A42-01 (prova nativa permanente dos 7 pares)

`test_fr04_seven_native_pairs_stable_across_seeds_and_visit_permutation[T021-164..172]` (7 nós) usa, para cada par:
- RAW real (`_MINIMAL_CIF` + átomo CE + conn3 K=0 covale; `_symmetry_equiv` real nos pares com operador);
- os quatro documentos YAML reais;
- a função pública.

Cada par roda em subprocessos com PYTHONHASHSEED 0, 1 e 12345. Em cada subprocesso há duas execuções: o DOM real tal como parseado, e o mesmo DOM com todos os dicts de categoria e de coluna visitados em ordem invertida. A inversão também vale no reparse de verificação. O teste afirma que a ordem visitada mudou de fato e que os 6 resultados por par são idênticos em bytes e chaves:

> raw, base, row_key, source_context_key, connection_decisions_key, plan_key, SHA da saída

O teste recomputa com um H escrito à mão:
- todos os row_keys, a partir de uma leitura Gemmi independente dos tokens crus, com `_struct_conn`;
- o `connection_decisions_key` e o `plan_key`, a partir dos dumps.

Ele compara ainda com goldens literais fixados após FR-06. `test_fr04_seven_native_pairs_have_distinct_plan_keys` confirma 7 RAWs e 7 plan_keys distintos entre pares. Os 2 pares impossíveis continuam em `test_identity_basis_impossible_pairs_never_construct_an_accepted_connection_decision`, inalterado. O teste puro antigo com seeds foi mantido; só os oráculos foram re-fixados (FR-06).

### FR-05 — MINOR-5 / O-2 (guarda de contexto + testes nativos)

Em `_resolve_special_position_row_atoms`, com `pdb_model_num` informado e válido, são exigidas duas coisas:
1. que algum `_atom_site` declare aquele modelo;
2. que o resíduo nomeado resolva naquele modelo.

O altloc informado também precisa existir no modelo declarado. Com modelo nulo, continua valendo qualquer modelo, como antes. A comparação numérica e os tokens literais foram preservados, e as categorias de resíduos ausentes não foram alteradas.

| Teste (3DG1 real, mutação em memória) | Nós | Desfecho |
|---|---|---|
| `…model_valid_spellings_and_null` (`1` `01` `+1` `?` `.`) | 5 | 1/1/1 |
| `…model_quoted_or_non_positive_refused` (`'1'` `"1"` `0` `-1` `1.0` `abc` `1_0`) | 7 | INVALID_CIF/plan |
| `…model_absent_from_source_refused` (modelo 2 inexistente) | 1 | INVALID_CIF/plan (antes: 1/0/0) |
| `…matching_context_in_present_excluded_model_is_zero_overlap` (modelo 2 real em memória com HOH 7) | 1 | 1/0/0; anotação no modelo 1 → 1/1/1 |
| `…present_model_without_named_residue_refused` (modelo 2 só com HOH 8) | 1 | INVALID_CIF/plan |
| `…altloc_unknown_refused_null_accepted` (`Z`, `'?'` recusam; `?`, `.` → 1/1/1) | 4 | conforme |
| `…removed_component_is_zero_overlap` (HOH B removido por disposição) | 1 | 1/0/0 |

### FR-06 — N-A (identidade canônica da linha + goldens)

Em `resolve_connection_decisions`, a categoria do envelope de `compute_row_key` passa de `"struct_conn"` para `"_struct_conn"`, como em CategoryDecision. Não houve normalização global de IDs/tokens, nem mudança de ordinal, tokens ou ordem dos parceiros. Também não há migração/armazenamento: nenhum bundle CP2 foi publicado.

Testes:
- `test_fr06_connection_and_category_audit_share_one_struct_conn_row_identity` (nativo): envelope manual = `ConnectionDecision.row_key` = linhas do `source_rows_key` de `_struct_conn`; o namespace antigo não é mais produzido.
- `test_fr06_row_identity_preserves_raw_null_markers_and_partner_order` (nativo): `.`, `?` e `'?'` e a troca de parceiros dão 4 identidades distintas, todas iguais ao H manual.
- `test_fr06_pure_connection_row_key_equals_category_audit_row_input` (puro): literal `66143f5e…7fdc6`.

**Hashes CP2 deliberadamente atualizados:** somente os 7 oráculos de `test_identity_basis_plan_key_stable_across_hash_seeds`. A derivação foi independente: dumps do parent `2410e122` com apenas o row_key substituído por um H manual (`_struct_conn`) e re-hash manual. O script e os valores estão em `claude-focal-residual-golden-derivation.json` e `claude-focal-residual-derive-pure7-oracles.py`.

| Par | plan_key antigo → novo | connection_decisions_key antigo → novo |
|---|---|---|
| T021-164 | `8b90399d…` → `0d1e4ec4…` | `cddb0277…` → `6b68da11…` |
| T021-166 | `f0f2ffe0…` → `909f3a7f…` | `336f7b93…` → `3751e072…` |
| T021-168 | `85d884ce…` → `0179a0ef…` | `96c9cd35…` → `a08fd8ce…` |
| T021-169 | `d67189a9…` → `2df4b668…` | `d6ee379d…` → `1137f12a…` |
| T021-170 | `2b16a639…` → `2db4421a…` | `3a72266e…` → `8a2a7312…` |
| T021-171 | `51136c86…` → `cbef4e31…` | `fba77384…` → `7299420f…` |
| T021-172 | `fe5c52e5…` → `1b45ca75…` | `9aea81fb…` → `1eeaf59b…` |

Nenhum teste ou literal CP1 foi editado, e os 13 goldens CP1 passam. Nenhum outro literal CP2 mudou.

### Qualificações do arquiteto

- **O-1:** nenhum validador global de duplicata física foi adicionado. MAJOR-6 foi preservado.
- **O-2:** implementado dentro de FR-05, como descrito acima.
- **N-A:** implementado em FR-06.
- **N-B (nota de proveniência).** O derivado `tests/fixtures/receptor_materialization/ncs_1a2p/1A2P_ncs_isolated.cif` removeu só a linha `metalc2` (3_675). Ele mantém anotações fonte omitidas em `_pdbx_struct_conn_angle` e `_struct_site_gen`, que ainda descrevem essa coordenação. Esses tokens fonte não foram reescritos. A inconsistência é residual ao recorte, não afeta o desfecho NCS (MINOR-6 fechado) e fica registrada aqui como adendo de proveniência. Não alterei o CIF nem o `PROVENANCE.json`.
- **Carry CP3:** a transmissão de `AuditRecord.source_entry_id` (id original da entry) continua como lembrete para o gate CP3. Nada foi implementado agora.

## 4. Resultados reais (Linux)

| Medida | Parent 2410e122 (mesmo ambiente) | HEAD 3390550 |
|---|---|---|
| Coleta | 1698 | **1795** (+97, 0 removidos) |
| Foco parsing+materialization | 248 passed | **345 passed** |
| Regressão 020 (5 módulos) | — | **121 passed** |
| Suíte completa | 1603 passed / 91 failed / 4 skipped | **1700 passed / 91 failed / 4 skipped** |

Comparação nó a nó (junit): **0 desfechos alterados** nos 1698 nós comuns. Os 97 nós novos passaram todos, e o conjunto de 91 falhas é idêntico ao do parent. Essas falhas são ambientais:
- `test_atomic` 65: Route B endurecida só em Windows/NTFS, `cmd` inexistente;
- `test_promotion_service` 25 e `test_cli` 1: mesma Route B indisponível.

Os 4 skips exigem ambiente sem RDKit. A coleta (1795) e a composição das falhas diferem do parecer independente (1603 coletados, 67 falhas) porque aqui o RDKit está instalado. O caso de concorrência flaky citado pelo revisor não mudou de desfecho nesta execução, e não afirmo que seja estável.

Discriminação: os arquivos de teste novos rodados contra o `src` do parent deram **31 falhas**, exatamente nos grupos corrigidos:
- FR-01: 11;
- FR-02: 1;
- FR-04: 7 nativos + 7 oráculos puros;
- FR-05: 2;
- FR-06: 3.

Os casos FR-03 e os controles positivos passaram também no parent.

Estáticas:
- `git diff --check` e `git show --check` limpos;
- delta `2410e122..HEAD`: apenas os 4 arquivos da allowlist;
- `ea8dac9..HEAD` e `08b797e..HEAD`: apenas esses 4 arquivos mais `tests/fixtures/receptor_materialization/` (19 fixtures preexistentes, intocadas);
- 0 `assert` em produção;
- import tardio confirmado em `-O`, sem gemmi/rdkit em `sys.modules`.

## 5. Matriz dos 79 cenários

O arquivo `claude-focal-residual-scenario-matrix.csv` tem 79 linhas e distingue três coisas:
1. a classificação independente herdada (78 COVERED / 1 PARTIAL / 0 GAP, de `2be191e`);
2. os testes permanentes do repositório em `3390550`, por nó;
3. o desfecho Linux observado.

Grupos com prova permanente nova:
- T021-041, 042, 061, 062, 072, 073, 074, 075, 088, 154, 155 e 158;
- os 7 pares 164–172;
- 165 e 167, preservados.

T021-072, antes PARTIAL, agora tem comportamento corrigido e prova nativa. Não o reclassifico como fechado: essa classificação cabe à revisão independente. Os demais cenários são herdados, sem mudança de código relacionada.

## 6. Errata ao relatório `962ba452` (A42-02)

O relatório anterior (`claude/021-cp2-review-corrections-20261125`) afirmou que os testes de anisotrop tinham sido estendidos com U/B citados. Afirmou também que havia casos permanentes para NCS citado, para occupancy/B/formal_charge (nulo/válido/citado/float/não-ASCII) e para posições especiais cobertas. **Essas extensões não existiam no commit `2410e122`**, como mostrou a AST do revisor. Os únicos casos permanentes novos daquela rodada eram a coordenada citada e as grafias de `model_num` em `_atom_site`.

Os casos agora existem de fato em `3390550`, e passam no Linux:
- FR-03: 39 nós;
- FR-05: 20 nós;
- FR-04: 8 nós.

O relatório histórico foi preservado sem edição.

## 7. Saídas, manifesto e publicação

Todas as saídas estão em `increments/021/35-checkpoint2-implementation/evidence/`:
- `claude-cp2-focal-residual-corrections-report-20261129.md` (este relatório);
- `claude-focal-residual-scenario-matrix.csv`;
- `claude-focal-residual-test-logs.txt`;
- `claude-focal-residual-added-node-ids.txt`;
- `claude-focal-residual-golden-derivation.json`;
- `claude-focal-residual-derive-pure7-oracles.py`;
- `claude-focal-residual-identity-manifest.json`: blobs Git, SHA-256, bytes e linhas dos 4 arquivos de código e das 19 fixtures em `3390550`, refs remotas e as próprias saídas, exceto ele mesmo.

Branch do governance: `claude/021-cp2-focal-residual-corrections-20261129`, criada a partir de `09d9356`. A publicação é confirmada por `git ls-remote` após o push. Não editei STATUS, tarefas, parecer do revisor, documentos do arquiteto nem relatórios históricos.

## 8. Pendências e próximo gate

- Fechamento focal independente dos cinco parciais (MAJOR-2/5/7, MINOR-4/5), de N-A e de T021-072: **pendente**, cabe ao arquiteto/revisor.
- Observação nova sobre `NativeId` citado vazio (§3, FR-02): pendente de qualificação.
- A validação Windows dos testes novos não foi executada.

Não declaro o CP2 concluído. Próximo ator: Codex arquiteto (recebimento e fechamento focal independente).

RESIDUAL CORRECTIONS DELIVERED: YES (FR-01..FR-06, Linux)
INDEPENDENT FOCAL CLOSURE: PENDING
READY FOR OWNER CP2 DECISION: NO
CHECKPOINT2 APPROVED: NO
CHECKPOINT3 IMPLEMENTATION AUTHORIZED: NO
FINAL SPECIFICATION FROZEN: YES (não alterada)
INCREMENT 020-A: STAND-BY
WINDOWS EXECUTION BY IMPLEMENTER: NO
MAIN (CODE/GOVERNANCE) MODIFIED: NO
STATUS/TASKS MODIFIED BY IMPLEMENTER: NO
PR OPENED: NO
AUTOMATED DISPATCH: NO
