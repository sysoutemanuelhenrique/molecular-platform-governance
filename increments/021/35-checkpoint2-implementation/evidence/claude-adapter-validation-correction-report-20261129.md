# Relatório do implementador — R-EMPTY, correção de taxonomia do adaptador (CP2, Incremento 021)

Claude implementador (sessão separada do revisor independente) · 29–30/11/2026 · execução Linux na nuvem.

Tarefa: `tasks/021-CHECKPOINT2-ADAPTER-VALIDATION-ERROR-CORRECTION.json` (SHA-256 `50d0ae39440a660d443e7922bc636cbeaac85983696c75e5a8beaf55a1075986`). Este relatório trata **somente R-EMPTY**. A entrega FR-01..FR-06 (`8a689a5`) permanece como foi publicada e não foi repetida nem editada.

## 1. Identidades confirmadas antes do trabalho

| Item | Esperado | Observado (remoto) |
|---|---|---|
| Despacho governance `docs/020-a-candidate1-review-20261020` | `c9a693790c136eab227f9551e3d9e50e262aa788` | idêntico |
| Código `feature/increment-021-receptor-materialization` (entrada) | `3390550c2c8c3b7b9d7921f9e4acc47266ffefb7` | idêntico; parent único `2410e1220febd79cfc81f348720429bb1ac28cfe` |
| Relatório FR `claude/021-cp2-focal-residual-corrections-20261129` | `8a689a58145eebf4834408d834a4e64df2d28696` | idêntico |
| Parecer independente `claude/021-cp2-focal-review-20261129` | `2be191ef39460ec860cf35ef878e05ed7b7d6e66` | idêntico |
| Main código / governance | `08b797e0985e123ffd4d7ca7e5a5e8f040e63851` / `a47183dfec8213c765ed43ae482c8c227760a3d5` | idênticas, não alteradas |
| Base CP2 autorizada | `ea8dac9cdc203c337d7f3f9947b54042291f7484` | presente no histórico |

Os 13 inputs com SHA-256 declarados na tarefa (recebimento, verificação do arquiteto, manifesto de entrada, três sondas puras, especificação congelada, quatro anexos normativos, brief e registro de autorização do responsável) conferem em bytes e SHA-256 no snapshot `c9a6937`. Nenhuma divergência. Lidos: `AGENTS.md`, `protocol/AGENT_WORKFLOW.md`, `STATUS.md`, a tarefa e o recebimento §4.

Autorização usada: a mensagem literal do responsável para o CP2 (`owner_message_literal` da tarefa) e a instrução direta de Emanuel nesta sessão (30/11/2026, 03:08 UTC) para executar somente R-EMPTY. Nenhuma autorização nova foi inferida.

## 2. Ambiente (Linux, não Windows)

Container Linux na nuvem, venv descartável fora do repositório: Python 3.13.18, Gemmi 0.7.5 (wheel nativo), RDKit 2026.03.6, Pydantic 2.14.4, pytest 9.2.0. Pacote instalado em modo editável sem dependências (`--no-deps`), sem alterar `pyproject.toml`, pins ou ferramentas globais. **Windows não foi executado.** A validação Windows continua gate próprio e não é substituída por esta execução.

## 3. Reprodução nativa antes da correção

Script: `claude-adapter-validation-native-reproducer-20261129.py`. Usa a função pública real `materialize_receptor_cif021`, Gemmi real e o `_MINIMAL_CIF` dos testes, mutado só em memória na linha do átomo 1, com `source_context` recalculado (tamanho/SHA-256) pelo helper existente `_materialize_mutated_minimal_cif`.

Resultado em `3390550` sem patch (`claude-adapter-validation-repro-before-3390550-20261129.json`):

| Caso | Desfecho | Campo do ValidationError |
|---|---|---|
| `label_comp_id ''` (original) | `pydantic_core.ValidationError` escapa, sem `code`/`phase` | `ccd` |
| `label_comp_id ""` | idem | `ccd` |
| `label_asym_id ''` | idem | `label_asym_id` |
| `auth_asym_id ''` | idem | `auth_asym_id` |
| `label_atom_id ''` | idem | `label_atom_id` |
| controle sem mutação | aceito, `plan_key 4f326091…183a` | — |

O escape relatado em FR-02 foi reproduzido nativamente. Causa confirmada pela leitura: `_build_atom_observations` chamava `rm.AtomObservation(...)` sem tradução; a fronteira pública só captura `MaterializationAdapterError` nessa etapa.

## 4. Correção aplicada

Commit de código `856bcc5ac377f619febf7fc58643b50506303ef1`, parent único `3390550`, árvore `fcabee038a44f4e0d322a8ab3c7591353639505e`. Push normal (`3390550..856bcc5`), sem force.

Em `src/molecular/receptor_parsing.py` (+19/−3):

- import `from pydantic import ValidationError as _PydanticValidationError` (Pydantic já é dependência declarada e já importado por `receptor_materialization`);
- `try/except _PydanticValidationError` **somente** em volta do construtor individual `rm.AtomObservation(...)` da linha bruta em `_build_atom_observations`; reergue `MaterializationAdapterError("INVALID_CIF", ...) from error`;
- mensagem fixa e limitada: `_atom_site row {row_index} has a token refused by the atom observation model (Section 6 / SCHEMAS Section 1)`. Não concatena `str(validation_error)`, valores CIF, traceback ou caminhos; a causa completa fica em `__cause__`.

A fronteira pública existente (sem alteração) converte em `MaterializationExecutionError(INVALID_CIF, phase="plan") from error`. Nenhum catch em volta do parser, planner ou serviço; nenhum `except Exception/BaseException`. Nenhuma regra científica, schema, enum, catálogo, precedência ou conjunto de RAWs aceitos/recusados mudou: os mesmos tokens já eram recusados pelo DTO, agora com o erro tipado. `receptor_materialization.py` não foi editado.

Resultado após o patch (`claude-adapter-validation-repro-after-patch-20261129.json`; o campo `code_head` desse arquivo mostra `3390550` porque a execução foi na árvore de trabalho com o patch, antes do commit): os cinco casos passam a `INVALID_CIF`/`plan`, cadeia `MaterializationExecutionError → MaterializationAdapterError → pydantic_core.ValidationError`; o controle continua aceito com o mesmo `plan_key`.

## 5. Testes permanentes novos (`tests/test_receptor_parsing.py`, +80/−0, só acréscimo ao final)

Dez node IDs (`claude-adapter-validation-new-node-ids-20261129.txt`):

- `test_rempty_quoted_empty_native_id_is_typed_invalid_cif_plan[label_comp_id-single | label_comp_id-double | label_asym_id-single | auth_asym_id-single]` — tipo exato, `code`/`phase`, cadeia Execution→Adapter→ValidationError com `loc` do campo, mensagem fixa;
- `test_rempty_nonempty_native_ids_still_accepted[baseline | label_comp_id-quoted-nonempty | auth_asym_id-quoted-nonempty]` — controles válidos;
- `test_rempty_translation_is_validation_error_only[KeyboardInterrupt | SystemExit | RuntimeError]` — com o construtor substituído por um que levanta outra exceção, a mesma instância propaga sem tradução.

Prova de que os testes detectam o defeito: os mesmos testes contra a árvore de `3390550` (cópia por `git archive`, `PYTHONPATH` para ela): **4 failed / 6 passed** — exatamente os quatro casos de refusa, com `ValidationError` em `receptor_parsing.py:1455` (`claude-adapter-validation-new-tests-on-parent-20261129.log`). Em `856bcc5`: 10 passed.

## 6. Execução real (Linux) em `856bcc5`

| Execução | Resultado |
|---|---|
| `pytest --collect-only -q` | 1805 coletados (1795 + 10 novos) |
| Foco `test_receptor_parsing.py` + `test_receptor_materialization.py` | **355 passed** (345 + 10) |
| Regressão 020 (inspection/selection/resolution/registry/service) | **121 passed** |
| Suíte completa | **1710 passed / 91 failed / 4 skipped** |
| Suíte completa no parent `3390550`, mesmo ambiente | 1700 passed / 91 failed / 4 skipped (1795) |

Comparação por node ID dos JUnit (`claude-adapter-validation-outcome-comparison-20261129.txt`): 1795 desfechos comuns, **0 alterados**; nenhum teste só no parent; 10 só no HEAD, todos passed. As 91 falhas são os mesmos node IDs do parent: 65 `test_atomic`, 25 `test_promotion_service`, 1 `test_cli`; mensagens predominantes `RawArtifactNoFollowUnavailableError: This platform is not Windows; Route B endurecida…` e consequências dela. Classificadas como ambientais Linux (Route B só Windows), como no baseline fornecido; **não é suíte verde**. Os 4 skips exigem ambiente sem RDKit (2 `test_application`, 2 `test_cli`).

Observação: na suíte completa usei `-rs -rf`; o último `-r` prevalece, então o log lista falhas e não os skips; os skips foram lidos do JUnit e estão acima. Nos logs publicados, caminhos locais do container foram normalizados (`<checkout-856bcc5>`, `<snapshot-3390550>`, `<venv>`); nenhum outro conteúdo alterado.

Verificações git: `git diff --check` e `git show --check` limpos. `git diff --name-status 3390550..856bcc5`: só `M src/molecular/receptor_parsing.py` e `M tests/test_receptor_parsing.py`. `ea8dac9..856bcc5` e `08b797e..856bcc5`: o mesmo conjunto cumulativo de 23 caminhos (4 fontes/testes CP2 + 19 fixtures/manifests). Nenhuma linha removida em `tests/test_receptor_parsing.py`.

## 7. Preservação e manifesto

`claude-adapter-validation-code-manifest-20261129.json`: 4 fontes/testes + 19 fixtures de `tests/fixtures/receptor_materialization/`, cada um com bytes, linhas LF, SHA-256, blob Git em `856bcc5` e em `3390550`. Somente os dois caminhos autorizados mudaram; `receptor_materialization.py`, `test_receptor_materialization.py` e as 19 fixtures são byte-idênticos a `3390550`. Goldens CP1/CP2, os 97 node IDs de FR-01..06, os testes nativos permanentes e os controles de foco anteriores continuam passando sem alteração.

| Caminho | Bytes | LF | SHA-256 | Blob Git |
|---|---|---|---|---|
| `src/molecular/receptor_parsing.py` | 79663 | 1886 | `16afcc43051468c6439695c646340cdd0dde7fbdda0d8c58455368848fb4dd63` | `c748ab3b5c854b56632007be8f85053a74e65fff` |
| `tests/test_receptor_parsing.py` | 133554 | 2838 | `0f93dbd4ca6f8ff7918415bdd8c6579ad829e4c21087f483fee86170d8f5703a` | `cf87d92b6868cb5ef02bad874d5501438c6c7ade` |

## 8. Saída governance

Branch própria `claude/021-cp2-adapter-validation-correction-20261129`, criada a partir de `c9a6937`, somente arquivos novos `increments/021/35-checkpoint2-implementation/evidence/claude-adapter-validation-*`. Sem edição de `STATUS.md`, tarefas, relatórios anteriores ou pareceres. O SHA-256 deste relatório e dos demais arquivos está no manifesto de saída `claude-adapter-validation-output-manifest-20261129.json` (exclui a si mesmo).

## 9. Estado e próximo gate

R-EMPTY corrigido no código `856bcc5`, com evidência Linux própria. Fechamento independente pendente. Próximo gate: recebimento do arquiteto e um único fechamento focal independente consolidado dos residuais FR-01..06 mais R-EMPTY. Sem PR, merge, main, tag ou alteração do 020-A.

R-EMPTY CORRECTION DELIVERED: YES
CODE COMMIT: 856bcc5ac377f619febf7fc58643b50506303ef1
WINDOWS EXECUTED: NO
INDEPENDENT CLOSURE: PENDING
CHECKPOINT2 APPROVED: NO
CHECKPOINT3/CHECKPOINT4 IMPLEMENTATION AUTHORIZED: NO
FINAL SPECIFICATION FROZEN: YES (UNCHANGED)
INCREMENT 020-A: STAND-BY
