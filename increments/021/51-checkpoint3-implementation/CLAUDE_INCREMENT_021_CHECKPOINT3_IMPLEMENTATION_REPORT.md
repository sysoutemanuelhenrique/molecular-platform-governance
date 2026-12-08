# Incremento 021 — Relatório de implementação do Checkpoint 3 (Claude implementador)

- Tarefa: `021-CHECKPOINT3-IMPLEMENTATION`
- Papel: implementador. Este relatório não é aprovação; não há autoaprovação.
- Data: 2026-12-08
- Estado declarado: **CP3 implementado e testado em Linux; gate Windows 11 x64/NTFS NÃO executado (PENDENTE). CP3 não aprovado.**

## 1. Identidades e gates de entrada

| Item | Valor |
|---|---|
| Snapshot autorizado (governance, `docs/020-a-candidate1-review-20261020`) | `defb182c46fe2757e6ae63a3c3d19e358a76d61f` |
| Preparação (brief, matriz de escopo, manifesto) | `091afe3396151e153a47d3a4d661b2bc02c639b4` |
| Congelamento normativo | `b0e60f6528f6fcb828aa6dd5577824e08c7c9fac` |
| Main código (baseline) | `08b797e0985e123ffd4d7ca7e5a5e8f040e63851` (inalterada) |
| Main governance | `a47183dfec8213c765ed43ae482c8c227760a3d5` (inalterada) |
| Feature código — parent (CP2 aprovado) | `856bcc5ac377f619febf7fc58643b50506303ef1` |
| Feature código — commit CP3 | `382bde46f0465f8b3593387048ce870bf242bb8d` |

Antes de qualquer mutação, os HEADs remotos foram conferidos e coincidiram com os quatro valores fornecidos. AGENTS.md, protocol/AGENT_WORKFLOW.md, STATUS.md e a tarefa foram lidos no snapshot `defb182`. Depois do push, o remoto mostrava a feature em `382bde4` e a main do código ainda em `08b797e`.

As identidades de entrada foram verificadas nos commits fixados: tarefa (escopo, manifesto, verificação, manifesto de autorização), anexos normativos, brief e cada entrada de `CP3_INPUT_IDENTITIES.json` e `CP3_AUTHORIZATION_INPUT_IDENTITIES.json`. As 42 entradas conferem por sha256. Os valores históricos `THIS_PUBLICATION` foram resolvidos para o commit de publicação do respectivo manifesto, e não para o commit de autorização. Um commit (`379e023`, revisão focal consolidada do CP2) não é alcançável a partir da branch de coordenação; foi buscado explicitamente e confere. Evidência: `evidence/claude-cp3-input-identities.json`.

## 2. Delta de código (allowlist)

Um commit normal (`382bde4`, parent `856bcc5`), com push normal e staging de caminhos explícitos. Não houve reset, clean, stash, rebase, amend nem force.

| Arquivo | Estado | +/− |
|---|---|---|
| src/molecular/receptor_materialization_storage.py | novo | +838 |
| src/molecular/receptor_materialization_registry.py | novo | +904 |
| src/molecular/receptor_materialization_service.py | novo | +922 |
| src/molecular/receptor_parsing.py | modificado (ponte aditiva) | +106/−2 |
| tests/test_receptor_materialization_storage.py | novo | +468 |
| tests/test_receptor_materialization_registry.py | novo | +303 |
| tests/test_receptor_materialization_service.py | novo | +1310 |
| tests/test_receptor_parsing.py | modificado (só acréscimos) | +162 |
| tests/fixtures/receptor_materialization/cp3_io/two_chain_metalc.cif | novo | +110 |
| tests/fixtures/receptor_materialization/cp3_io/PROVENANCE.json | novo | +20 |

Todos os arquivos estão na allowlist de código ou na raiz de fixtures nova autorizada. Nenhuma fixture CP2 pré-existente foi alterada. A CLI, o contrato congelado, o 020 e a main não foram tocados. sha256, bytes e linhas por arquivo: `evidence/claude-cp3-code-delta.json`.

A fixture `cp3_io/two_chain_metalc.cif` (sha256 `4cb631de…2ca6`, 2143 bytes) é sintética, cópia byte a byte do `_MINIMAL_CIF` já usado nos testes CP2. A procedência está documentada em PROVENANCE.json.

### 2.1 Ponte aditiva de auditoria (brief §2.1)

- O corpo de `materialize_receptor_cif021` foi movido sem alteração para `_materialize_receptor_cif021_pipeline`. A função aprovada devolve `.result`, com a mesma assinatura, o mesmo tipo e o mesmo `MaterializationAdapterResult`.
- `materialize_receptor_cif021_with_audit` usa os mesmos kwargs e devolve `MaterializationAuditBridgeResult(adapter_result, source_entry_id, atom_observations)`. Os dados vêm de uma única execução do pipeline: um parse RAW e o mesmo DOM. `source_entry_id` é o token bruto original de `_entry.id`, distinto do entry gerado. As observações são DTOs puros, alinhadas às decisões.
- Testes `test_cp3_bridge_*` (10 funções, 15 itens) provam:
  - assinatura e forma inalteradas;
  - equivalência com o resultado CP2 aprovado (mínimo e 3DG1 real);
  - um único parse;
  - recusas idênticas, inclusive de checksum e de `_entry.id` nulo, que o CP2 já recusa e que portanto nunca chega à auditoria.
- Não houve mudança científica, de defaults ou de hashes do CP2. Os 1805 itens do baseline têm desfecho idêntico (§4).

## 3. Rastreabilidade dos 31 cenários

`evidence/claude-cp3-scenario-matrix.csv` tem 71 linhas: cenário → alvo → node id → asserção (docstring) → plataforma → resultado Linux → gate Windows. Os 31 cenários normativos (T021-091..120 e T021-163) estão todos rastreados a testes que exercitam a lógica real de produção. Nenhum mock de sucesso nativo foi usado e Linux não foi rotulado como Windows.

- Em hosts não Windows, os testes usam `POSIX_LOGIC_HARNESS`, um perfil apenas de teste. Ele tem `qualification=False` e nunca é devolvido pela detecção. O host Linux real falha fechado (T021-098).
- T021-101, 102 e 114 usam processos reais (`subprocess`) concorrentes ou mortos.
- Quatro testes só fazem sentido em Windows e foram pulados em Linux:
  - storage:96 — detecção real do perfil Windows 11 x64 com NTFS local;
  - storage:243 — lookup NTFS case-insensitive;
  - service:298 — semântica de share mode do handle de captura;
  - service:491 — junction NTFS.

## 4. Resultados Linux (NÃO substituem o gate Windows)

Ambiente: contêiner Linux x86_64, Python 3.13.18, gemmi 0.7.5 (wheel nativo), rdkit 2026.03.6. Detalhes em `evidence/claude-cp3-environment.json`.

| Execução | Resultado |
|---|---|
| Foco CP3 (3 arquivos novos) | 186 passed / 4 skipped |
| CP1+CP2+CP3 (5 arquivos) | 556 passed / 4 skipped |
| Regressão 020 | 121 passed |
| venv sem opcionais (sem gemmi/rdkit) | `molecular --help` OK; storage, registry e service não importam gemmi nem rdkit; 57 passed / 2 skipped |
| Suíte completa, baseline `856bcc5` | 1805 coletados: 1710 passed / 91 failed / 4 skipped |
| Suíte completa, head `382bde4` | 2010 coletados: 1911 passed / 91 failed / 8 skipped |

- O delta é de +205 itens: storage 57, registry 38, service 95, parsing 15. Nenhum item foi removido.
- As listas de falhas do baseline e do head são idênticas, com 91 node ids cada: 65 em `test_atomic.py`, 25 em `test_promotion_service.py` e 1 em `test_cli.py`. São falhas ambientais de Linux já conhecidas antes deste commit.
- Os desfechos alterados entre os 1805 itens do baseline são zero.
- Os 4 skips novos são os testes só-Windows citados em §3. Os 4 skips antigos dependem de ambiente sem RDKit.

Evidências: `claude-cp3-linux-full-suite-summary.txt`, `claude-cp3-linux-failures-baseline-856bcc5.txt`, `claude-cp3-linux-failures-head-382bde4.txt`, `claude-cp3-focused-tests.log`, `claude-cp3-no-optional.log` e `claude-cp3-test-counts.json`.

## 5. Gate Windows 11 x64 / NTFS — PENDENTE

O gate não foi executado: este ambiente não tem Windows 11 nem NTFS. Pela tarefa, os skips Linux não são qualificação, e o CP3 permanece não aprovado. Para satisfazer o gate, é preciso rodar no host Windows 11 x64 com NTFS local fixo e Gemmi 0.7.5 nativo, no mínimo:

- os quatro testes só-Windows (§3);
- os testes de processos reais T021-101, 102 e 114;
- a suíte de foco CP3 completa com o perfil real (sem harness);
- a suíte CP1+CP2+CP3 e a suíte completa, com as listas de falhas e skips.

Um ponto deve ser verificado especificamente no gate: a consistência de `st_ino` entre `fstat` (handle de captura) e `lstat` em Windows/NTFS, de que dependem a verificação de identidade e a reconciliação da publicação.

## 6. Interpretações a ratificar pelo arquiteto

1. **Contagens metalc/hydrog do Summary.** Elas usam as razões de parceiro inteiro (`whole-partner`) das decisões CP2, e não uma contagem por linha de conexão.
2. **Distribuição da aplicação ausente.** Quando a versão da aplicação não pode ser lida dos metadados instalados, `_application_version` responde com `UNSUPPORTED_PLATFORM` (Configuration), antes de criar qualquer recurso.
3. **Leitores.** `show`/leitura de bundles existentes devolvem `reused=False`. Só o caminho de criação idempotente devolve `reused=True`.
4. **Exceções fora do §16.** Uma exceção inesperada que não pertence à taxonomia do §16 propaga sem linha de atividade. Exceções do §16 registram exatamente uma linha. `KeyboardInterrupt` e `SystemExit` propagam como a mesma instância, depois do unwind privado.
5. **Órfãos.** Reservas e diretórios de trabalho órfãos (de crash ou de publicação incerta) nunca são removidos automaticamente. Os casos são:
   - um órfão de crash aparece como `RESERVATION_BUSY`;
   - uma publicação incerta é reportada como resíduo.

   O procedimento manual está documentado no docstring do módulo de storage (T021-163).
6. **Raiz compartilhada.** `receptor_materializations` é criada de forma idempotente e não é compensada no unwind. É a única diferença de árvore admitida em T021-106.
7. **st_ino em Windows.** Ver §5.

## 7. Observações

- Os testes CP2 pré-existentes `test_receptor_parsing.py`, linhas 1719 e 1863, usam `pytest.raises(Exception)`. Isso vem do CP2 aprovado e não foi alterado aqui; fica registrado só para a revisão.
- NOTES preservadas: NOTE-1, NOTE-2 e NOTE-4 (bytes RAW e simetria conservadora inalterados). Sobre NOTE-3 e CONSOLIDATED-NOTE-3, a precedência do preflight e o `source_entry_id` original foram implementados no CP3 conforme `carry_cp3`. Nenhuma correção nova foi derivada da CONSOLIDATED-NOTE-2.
- O 020-A permanece em STAND-BY.
- Não houve:
  - CP4;
  - PR;
  - merge;
  - alteração de mains, STATUS.md, tarefas centrais ou contrato congelado;
  - despacho automático;
  - início da revisão independente.

## 8. Próximo gate

Recebimento pelo arquiteto, execução do gate Windows 11/NTFS e revisão independente separada. Este relatório não aprova o CP3.

## 9. Evidências

Os arquivos estão em `evidence/claude-cp3-*`. Os hashes estão em `evidence/claude-cp3-evidence-manifest.json`, que exclui o próprio hash.
