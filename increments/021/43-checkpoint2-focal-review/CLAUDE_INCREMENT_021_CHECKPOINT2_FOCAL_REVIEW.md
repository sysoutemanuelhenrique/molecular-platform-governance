# Revisão focal independente das correções do CP2 — Incremento 021

Claude, revisor independente (sessão separada do implementador) · 29/11/2026 · America/Sao_Paulo
Tarefa: `tasks/021-CHECKPOINT2-FOCAL-REVIEW.json` · Veredito: **REQUEST_CHANGES**

## 1. Snapshots e identidades

| Referência | Esperado pela tarefa | Observado (`git ls-remote`) |
|---|---|---|
| Despacho governance `docs/020-a-candidate1-review-20261020` | `60b00b772097a28b638ace97ec6f4bb1cd07d21b` | igual |
| Código `feature/increment-021-receptor-materialization` | `2410e1220febd79cfc81f348720429bb1ac28cfe` (parent `a807b03`) | igual |
| Relatório do implementador | `962ba452c41a0529295d258339326734aaeb612b` | igual |
| Parecer independente anterior | `85c605e04ae61b2dad39f7d65d4531db860f71d4` | igual |
| Main código / governance | `08b797e…` / `a47183d…` | iguais, preservadas |

Conferi tamanho, SHA-256 e blob Git dos 21 inputs listados na tarefa e dos 41 do manifesto `INDEPENDENT_CP2_FOCAL_REVIEW_INPUT_IDENTITIES.json`: 0 divergências. Contrato e quatro anexos conferem com os hashes congelados. Não houve motivo de interrupção.

## 2. O que executei e o que é evidência fornecida

**Execução própria (Linux x86_64, Python 3.13.18, pytest 9.1.1, pydantic 2.13.5).** Usei Gemmi 0.7.5 nativo, compilado do pin `5cc1c23` (tag v0.7.5) com nanobind v2.9.2. O build foi isolado em `/tmp`, via PYTHONPATH, sem instalação global e sem stub. typer/rich e dependências puras vieram de tags GitHub, só para a coleta. RDKit está ausente e o PyPI é inalcançável nesta sessão. O código rodou a partir de cópias `git archive` do HEAD e do parent, fora do repositório. Comandos e saídas estão em `evidence/claude-cp2-focal-review-commands-and-environment.txt`.

| Medida | Própria (Linux, Gemmi nativo) | Fornecida (Windows 11, Py 3.14.7) |
|---|---|---|
| Foco parsing+materialization | **248 passed** | 248 passed |
| Regressão 020 (5 módulos) | **121 passed** | 121 passed |
| Coleta total | 1603 (+34 vs parent, 0 removidos) | 1698 |
| Suíte total | 1531 passed / 67 failed / 7 skipped | 1693 passed / 5 skipped |

A diferença de coleta (1603 contra 1698) vem de dois módulos que fazem `importorskip("rdkit")` no nível do módulo e não são coletados aqui. As 67 falhas são de ambiente:
- 65 em `test_atomic.py`: a Route B falha fechada fora do Windows/NTFS.
- 2 em `test_cli.py`: rdkit ausente.

O conjunto de falhas é idêntico no parent `a807b03`. Nos 1571 nós comuns, só um desfecho mudou: um teste de concorrência flaky (FAILED→PASSED), que passou 3/3 em execuções isoladas. **Regressões: 0.** Os 34 nós novos coincidem com a aritmética do recibo: 13 simples, 14 de interrupção (7×2) e 7 de seed. Não há duplicatas nem remoções (`evidence/claude-cp2-focal-review-added-node-ids.txt`).

Fiz 171 sondas nativas próprias pela função pública real `materialize_receptor_cif021`. Elas usam RAW mutado em memória, incluindo derivações em memória de 3DG1 e 1A2P reais, e os quatro documentos YAML reais montados pelo helper do repositório. Nenhuma função de produção foi alterada para fabricar sucesso. Scripts e resultados brutos: `evidence/claude-probe-*.py` e `evidence/claude-cp2-focal-review-native-probes.json`.

**Não executei** Windows/NTFS, RDKit nem CP3/CP4. Os números Windows continuam como evidência fornecida.

**Estáticas próprias:**
- `git diff --check` limpo em fontes e testes; os 8645 avisos estão todos no derivado `1A2P_ncs_isolated.cif` (bytes depositados).
- Allowlist respeitada: baseline..HEAD, CP1..HEAD e o delta tocam só os 4 caminhos permitidos mais a raiz de fixtures.
- Import tardio sem gemmi/rdkit, em modo normal e `-O`; 0 `assert` em produção.
- Leitor 020 (`parse_receptor_raw`) fora do delta.

## 3. Disposição individual

| Achado | Disposição | Evidência própria decisiva |
|---|---|---|
| MAJOR-1 save frames | **CLOSED** | `_reject_save_frames(block)` via `Item.frame` real |
| MAJOR-2 gramática crua | **PARTIAL** | comportamento correto; prova permanente incompleta; relatório impreciso |
| MAJOR-3 null citado | **CLOSED** | K=0 nativo distingue literal de null real |
| MAJOR-4 chem_comp/entry | **CLOSED** | guardas genéricas + auditoria da entry fonte |
| MAJOR-5 branch | **PARTIAL** | refs compostas fechadas; coerência átomo↔lista/scheme aberta |
| MAJOR-6 indistinguíveis | **CLOSED** (obs. O-1) | endpoint recusa; A/B válidos |
| MAJOR-7 taxonomia | **PARTIAL** | casos enumerados fechados; escape `ValidationError` |
| MINOR-1 ordem de tags | **CLOSED** | categorias e tags alfabéticas; bytes determinísticos |
| MINOR-2 snapshots reais | **CLOSED** | YAML real do writer 020; mudança altera plan_key |
| MINOR-3 interrupções | **CLOSED** | 14 combinações; instância idêntica; sem retry |
| MINOR-4 IdentityBasis | **PARTIAL** (A42-01) | provei nativamente; o repositório não |
| MINOR-5 posição especial | **PARTIAL** (A42-02, obs. O-2) | comportamento correto; sem casos permanentes |
| MINOR-6 NCS real | **CLOSED** (A42-03, nota N-B) | pipeline completo real alcança o guard |
| NOTE-1..4 | **PRESERVADAS** | §3.4 |

### 3.1 MAJORs

**MAJOR-1 — CLOSED.** `parse_receptor_cif_dom021` chama `_reject_save_frames(block)` depois do `read_string` e itera os `Item` reais com `.frame`. Não há regex nem parser artesanal.

Pela função pública, `save_`, `SAVE_`, `Save_`, frame indentado, frame com tab e frame vazio recusam todos com `MaterializationExecutionError INVALID_CIF/parse`, causa `CifSaveFrameRejectedError`. Os controles de texto multilinha (com linhas `save_…`/`SAVE_X`) e do token citado `'save_x'` sobrevivem byte a byte na saída escrita.

**MAJOR-2 — PARTIAL.**

*Comportamento: fechado nativamente.*
- Recusam com INVALID_CIF/plan: coordenadas com aspas simples, duplas ou em campo multilinha; occupancy e B citados; `'?'` citado em occupancy; `1_000`; `1.2(4)e3`; occupancy negativa.
- São aceitos: null real em occupancy/B, occupancy zero, sinais, expoente e su `1.000(3)`.
- `pdbx_formal_charge`: `?`, `.`, `0`, `-1` e `+1` são aceitos, com o token preservado na saída. `'1'`, `1.5`, `abc`, `1_0` e `'?'` recusam.
- `model_num`: `+1` e `01` valem como modelo 1. `'1'`, `"1"`, `1.0`, `0`, `-1`, `1_0`, `abc` e `?` recusam com INVALID_CIF/plan. O dígito árabe-índico é recusado antes, pelo próprio Gemmi (INVALID_CIF/parse).
- No pipeline completo do derivado 1A2P real recusam: componente NCS citado, NCS NaN e `U[1][1]` citado no anisotrop.

*Qualificação do arquiteto sobre inteiros.* Confrontei com o §6 congelado ("inteiro decimal não citado") e com a construct do tipo `int` do DDL2/mmCIF citada, `[+-]?[0-9]+`. Não reconsultei a página wwPDB nesta sessão. Por esse critério, `+1`/`01` são grafias válidas, e a comparação numérica com preservação do token é a leitura correta. Aceito a qualificação por esse fundamento, não por concordância com o parecer anterior.

*Lacuna (A42-02).* O relatório afirma que os testes de anisotrop foram estendidos com U/B citados e que há casos permanentes para NCS citado e para occupancy/B/formal_charge (nulo/válido/citado/float/não-ASCII). A AST mostra **zero funções alteradas** em `test_receptor_materialization.py`, e não existe nenhum teste com `formal_charge`, occupancy/B citados, NCS citado ou tensor citado. Os únicos casos permanentes novos são a coordenada citada e as grafias de `model_num` em `_atom_site`. A prosa do relatório está factualmente incorreta nesse ponto.

**MAJOR-3 — CLOSED.** O segundo colapso `.`/`?` foi removido do resolver. Montei nativamente K=0, uma conexão entre dois átomos não retidos da cadeia B:

| ptnr1_symmetry | symmetry_class | identity_basis |
|---|---|---|
| `'?'` ou `'.'` citado | unsupported-discarded | (not-applicable, pdbx-1_555-convention) |
| `?` ou `.` real | one-null | idem |
| ambos nulos reais | both-null | — |

Cada linha tem row_key próprio. Em K>0, o teste do repositório e as minhas sondas recusam com UNSUPPORTED_SYMMETRY. A matriz de 15 células é herdada. A precedência foi reconfirmada nos 7 pares (MINOR-4).

**MAJOR-4 — CLOSED.**
- `_chem_comp`: id duplicado ou nulo e `type` ausente dão INVALID_CIF; tag desconhecida dá UNSUPPORTED_TAG.
- `_entry`: tag desconhecida dá UNSUPPORTED_TAG; duas linhas, linha duplicada ou id nulo dão INVALID_CIF.
- Entry fonte presente: `source_rows_key` não nulo e `omitted_row_ordinals=(0,)`, com `generated_tags=('id',)`. Entry ausente: `source_rows_key=None`.
- A saída reparseada tem bloco e `_entry.id` iguais a `tbmp_<plan_key>`. A verificação de saída passa depois da ordenação de tags.
- *Carry CP3:* a transmissão do id original (`AuditRecord.source_entry_id`) pertence ao registro de auditoria do CP3. No CP2, a linha original está coberta pelo hash.

**MAJOR-5 — PARTIAL.** Fechado: link com num, comp ou entity errados, ou com num nulo, recusa INVALID_CIF/plan; scheme trocado em relação à lista recusa; link ou scheme sem lista recusa. Os controles positivos também passam: ramo válido; MAN não observado com leaving atoms sem coordenadas, mantido inteiro; link ausente, sem invenção.

**Aberto — o próprio contraexemplo 2 do MAJOR-5 original continua aceito.** A lista e o scheme dizem 1=BMA e 2=NAG, enquanto os átomos retidos são NAG em auth_seq 1 e BMA em auth_seq 2. Variante: lista e scheme coerentes entre si, mas o `label_comp_id` dos átomos contradiz o `pdb_mon_id`/`pdb_seq_num` do scheme. Nos dois casos a saída é **ACCEPTED**, com o ramo inteiro mantido.

O §11 exige validar a "coerência de asym↔entity↔seq/branch↔CCD … na fonte relevante". A solução aceita pede um "mapeamento inequívoco átomo-ocorrência retido usando colunas suportadas". A validação nova só compara categorias de branch entre si. Além disso, os testes de MAJOR-5 são todos de domínio puro (DTO), sem caso nativo.

**MAJOR-6 — CLOSED.** `_resolve_endpoint_atoms` recusa AMBIGUOUS_ENDPOINT/plan quando há duplicata com altloc nulo ou com o mesmo altloc. Altlocs A/B reais formam um conjunto válido `(10,11)`.

A troca CA→CB no átomo 3 de `_MINIMAL_CIF` remove uma duplicata indistinguível que a fixture antiga carregava (ALA1 tinha dois CA). Verifiquei que nenhuma asserção anterior dependia do endpoint de dois átomos, e as contagens de linhas mantidas não mudaram. Não é enfraquecimento de teste.

*Observação O-1 (para qualificação do arquiteto):* duas águas fisicamente idênticas, sem nenhuma struct_conn, continuam aceitas e ambas são escritas. A solução aceita menciona recusar identidade física repetida "na fronteira fonte/resolver"; o texto congelado não diz isso explicitamente fora de endpoints.

**MAJOR-7 — PARTIAL.** Fechado pela função pública, com a causa preservada:

| Caso | Erro e fase |
|---|---|
| BOM ou UTF-8 inválido | INVALID_CIF/raw (`InvalidCifEncodingError`) |
| gzip | INVALID_CIF/raw |
| RAW > 16 MiB | LIMIT_EXCEEDED/raw |
| dois blocos | INVALID_CIF/parse (`MultipleDataBlocksError`) |
| sintaxe ou tag duplicada | INVALID_CIF/parse (`ReceptorParseFailureError`) |
| frames | INVALID_CIF/parse |
| atom→entity inexistente ou campos obrigatórios nulos | INVALID_CIF/plan (`MaterializationAdapterError`) |
| parser de source_context divergente | ConfigurationError IDENTITY_MISMATCH/metadata |

Nos casos de parser divergente, nunca aparece ENGINE_UNAVAILABLE. Os códigos estão no enum congelado. KI/SystemExit não são capturados (MINOR-3).

**Aberto:** uma água com `label_seq_id` `.` e `auth_seq_id` `?` levanta **`pydantic_core.ValidationError`** cru de `OccurrenceIdentity`, a partir de `build_materialization_plan`. Saem sem `code`/`phase`. É exatamente o caso de recusa do §6 ("ocorrência não distinguível, recusar"). É preexistente (idêntico no parent), mas está dentro do escopo aceito ("invalid atom/entity mapping → Execution INVALID_CIF/plan"). Correção esperada: estreita, sem `except` amplo.

*Nota:* `reparse_and_extract_cif_dom021` continua sem tradução para INVALID_OUTPUT/verify. Hoje isso é inalcançável, porque o writer é determinístico. Registro sem exigir.

### 3.2 MINORs

**MINOR-1 — CLOSED.** As categorias e as tags de cada categoria saem em ordem alfabética. A ordem das linhas sobreviventes não muda, e a reexecução produz bytes e plan_key idênticos.

**MINOR-2 — CLOSED.** `_real_record_snapshot` faz o hash dos bytes `yaml.safe_dump(model_dump(mode="json"), sort_keys=False)`, que é exatamente o formato do writer 020 (`receptor_registry.py`). Os timestamps são fixos. O teste novo prova que um documento diferente muda o plan_key. Nenhum leitor de CP3 foi inventado.

**MINOR-3 — CLOSED.** O teste permanente cobre 7 fronteiras × {KI, SystemExit} e patcha o namespace dono certo. Ele verifica a identidade da instância e o `code == 7`. Complementei com uma sonda própria que conta chamadas: nas 14 combinações, a fronteira injetada é chamada exatamente 1 vez e nenhuma fronteira posterior é alcançada. Não há retry nem reparse. O teste do repositório não verifica a contagem; fica como sugestão, não como exigência.

**MINOR-4 — PARTIAL (A42-01 confirmado).** `test_identity_basis_plan_key_stable_across_hash_seeds` só exercita o planner puro, com `_source_context()` de DTO, sem RAW e sem os quatro documentos reais. Ele também não mostra que a ordem de visita mudou: só a seed muda.

Fiz a prova nativa exigida pela solução aceita: os 7 pares pela função pública, RAW real fixo e quatro documentos YAML reais, sob PYTHONHASHSEED 0/1/12345. Em cada caso rodei também uma permutação real em memória, com todos os dicts de categoria e de coluna do DOM visitados em ordem invertida, sobre os mesmos bytes. Foram 42 execuções:
- base correta nos 7 pares;
- um único plan_key, connection_decisions_key e SHA da saída por par;
- 7 plan_keys distintos entre os pares.

Recomputei plan_key, connection_decisions_key, source_context_key e row_key com o H congelado (§ "H(payload)"), implementado por mim: todos conferem. **O comportamento está fechado por evidência própria; a prova permanente do repositório não.** Os 2 pares impossíveis continuam recusados pelo validador.

**MINOR-5 — PARTIAL (A42-02 confirmado).** No 3DG1 real mutado em memória e rodado pelo pipeline completo:
- `PDB_model_num` 1, `01`, `+1` ou nulo → 1/1/1;
- `'1'`, `0`, `-1`, `1.0`, `abc` → INVALID_CIF;
- `label_alt_id` Z inexistente → INVALID_CIF; altloc nulo → 1/1/1.

Não existe nenhum caso permanente para isso: os testes de posição especial do repositório não mudaram, embora o relatório diga que estão "cobertos".

*Observação O-2 (disponibilidade de modelo):* `PDB_model_num=2` num 3DG1 de modelo único dá 1/0/0, aceito em silêncio, tratado como "outro modelo conhecido". O altloc inexistente na fonte agora recusa, mas o modelo inexistente na fonte não. Peço que o arquiteto qualifique se o modelo ausente da fonte inteira é "contexto não resolvível" pela mesma regra.

**MINOR-6 — CLOSED (A42-03).** Conferi a lineage do derivado:
- `diff` mostra exatamente uma linha removida (`metalc2 … 3_675 D ZN`);
- os blobs do original e do trimmed não mudaram;
- o PROVENANCE rotula o arquivo como derivado e enumera a linha.

Execução própria do pipeline completo:
- `1A2P_trimmed` continua recusando UNSUPPORTED_SYMMETRY (o negativo original foi preservado);
- o derivado chega a `_struct_ncs_oper` com `guard_then_omit`, `kept=()`, `omitted=(0,1)`, `source_rows_key` não nulo e o aviso `source-ncs-annotations-omitted`;
- o guard está ativo no pipeline: `generate` não identidade → UNSUPPORTED_NCS; código desconhecido, componente citado ou NaN → INVALID_CIF.

Isso satisfaz o §23: entrada real com NCS, omissão auditada de `given` e edição de isolamento enumerada, sem chamar o arquivo de intacto.

*Nota N-B:* o derivado mantém linhas de `_pdbx_struct_conn_angle` e `_struct_site_gen` que ainda descrevem a coordenação 3_675 removida da struct_conn. Isso não afeta o desfecho, mas convém registrá-lo no PROVENANCE como inconsistência residual do recorte.

### 3.3 Novo achado preexistente (fora do delta)

**N-A (MINOR, preexistente desde `0d06ebd`).** O `ConnectionDecision.row_key` usa `category="struct_conn"`. O `source_rows_key` da mesma linha, na CategoryDecision `_struct_conn`, usa `"_struct_conn"`. A mesma linha física fica com dois row_keys diferentes conforme o caminho. Confirmei recomputando o H.

O SCHEMAS define o envelope com `category`, e o catálogo e as CategoryDecisions usam o nome com sublinhado. Peço que o arquiteto qualifique esse caso antes da aprovação do CP2, porque ele entra nos goldens/plan_key e afeta a correlação de auditoria do CP3. Não é regressão.

### 3.4 NOTES

- **NOTE-1:** whitespace só em bytes depositados ou derivados; fontes e testes limpos; nenhum RAW reescrito.
- **NOTE-2:** catálogo inalterado; o novo derivado tem rótulo próprio, distinto de original/trimmed; os 6 `PROVENANCE.json` conferem com os 13 `.cif` (teste executado).
- **NOTE-3:** ordem preflight/conexão/catálogo inalterada. 1A2P_trimmed recusa primeiro na simetria. Continua carry para o CP3.
- **NOTE-4:** reconfirmado nativamente. `2_555`, com op2 escrito como `x,y,z`, em K>0 recusa `same-nonidentity`; `1_555` com tabela dá `source-operator`.

Os fechamentos anteriores preservados (CP1, 92 testes, 13 goldens, R-1, imports, verificação de saída, 15 células) não mostraram regressão. O suporte é a suíte foco 248/248, 0 mudanças de desfecho em relação ao parent, e nenhuma função antiga removida ou alterada além das cinco listadas na AST. Isso é evidência de apoio, não uma reauditoria integral.

## 4. Cenários

Matriz nova de 79 linhas: `evidence/claude-cp2-focal-review-scenario-matrix.csv`. Ela traz a classificação anterior, a nova e a base de evidência (herdada ou nativa própria de hoje).

**COVERED 78 · PARTIAL 1 · GAP 0.**
- Dos 15 parciais anteriores, 14 passaram a COVERED por execução nativa própria: 041, 062, 067, 073, 074, 082, 084, 085, 087, 088, 154, 157, 158 e 173.
- Fica parcial o **T021-072** (MAJOR-5, coerência átomo↔branch_list).
- Os 7 pares 164–172 ganharam prova nativa própria nova.
- Os demais 57 dos 64 cobertos anteriormente são herdados de `85c605e`, sem regressão observada.

COVERED significa desfecho observado por mim, não cobertura permanente no repositório. Onde as duas coisas divergem, a matriz registra (062, 154, 158, 164–172).

## 5. Correções pedidas para fechar

1. **MAJOR-5:** validar cada átomo branched retido contra `_pdbx_branch_scheme`/lista por colunas suportadas (asym, pdb/auth seq, mon/comp), recusando contradições, sem inventar num, sem first-match e sem reparo de grafo. Incluir casos nativos: lista trocada em relação aos átomos e comp do átomo contra o scheme.
2. **MAJOR-7:** traduzir de forma estreita a falha de `OccurrenceIdentity` (ocorrência indistinguível) para `MaterializationExecutionError INVALID_CIF/plan`, com causa, e incluir caso nativo.
3. **MAJOR-2 / MINOR-5:** casos permanentes reais para:
   - occupancy/B citados;
   - o conjunto de `formal_charge`;
   - NCS citado e tensor citado;
   - modelo `01`/`+1`/citado/0 e altloc inexistente em posição especial.

   Corrigir a prosa do relatório que afirma extensões inexistentes.
4. **MINOR-4:** teste permanente nativo dos 7 pares pela função pública, com RAW e quatro documentos reais e permutação efetiva de visita. As sondas `claude-probe-probe_basis7.py` mostram que isso é viável.
5. **Arquiteto:** qualificar O-1, O-2 e N-A, e registrar o carry `source_entry_id` para o CP3.

Não implementei nenhuma dessas correções.

## 6. Conclusão

As correções fecharam integralmente 8 dos 13 achados e mostram 0 regressões. Ficam três MAJORs parciais: MAJOR-5 e MAJOR-7 com comportamento aberto, e MAJOR-2 com prova permanente incompleta somada a uma imprecisão factual no relatório. Ficam também dois MINORs com prova permanente insuficiente. O CP2 ainda não está pronto para a decisão do responsável. Este parecer não aprova checkpoint, não autoriza CP3 e não aciona nenhum agente.

Próximo ator: **Codex arquiteto** (reconciliação). Depois, o implementador, somente com nova tarefa autorizada.

VERDICT: REQUEST_CHANGES
READY FOR OWNER CP2 DECISION: NO
CHECKPOINT2 APPROVED: NO
CHECKPOINT3 IMPLEMENTATION AUTHORIZED: NO
INCREMENT 020-A: STAND-BY
INDEPENDENT NATIVE EXECUTION: YES (Gemmi 0.7.5 compilado do pin, Linux; não Windows)
CODE REPOSITORY MODIFIED BY REVIEWER: NO
MAIN (CODE/GOVERNANCE) MODIFIED: NO
STATUS/TASKS MODIFIED BY REVIEWER: NO
PR OPENED: NO
AUTOMATED DISPATCH: NO
