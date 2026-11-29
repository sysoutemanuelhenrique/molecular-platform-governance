# Recebimento das correções do CP2 e encaminhamento focal — Incremento 021

Codex arquiteto · 29/11/2026 · America/Sao_Paulo.

## 1. Objeto e estado

Recebimento técnico da entrega posterior à interrupção por limite de uso. Não há implementação a repetir: código e relatório já estão publicados. O responsável informou diagnóstico read-only sem divergências; o arquiteto reconfirmou os remotos e verificou os blobs por conta própria. Este documento prepara o próximo gate; não aprova o CP2 nem substitui o revisor independente.

| Referência | Snapshot confirmado |
|---|---|
| Coordenação de entrada | `fca6b8b57f78fc255609d5211c5c495de45a2a56` |
| Código corrigido | `2410e1220febd79cfc81f348720429bb1ac28cfe` |
| Parent direto do código | `a807b03f44089eb3cbacc14f871b63689a21aec9` |
| Relatório próprio do implementador | `claude/021-cp2-review-corrections-20261125` @ `962ba452c41a0529295d258339326734aaeb612b` |
| Parent direto do relatório | `fca6b8b57f78fc255609d5211c5c495de45a2a56` |
| Parecer independente anterior | `85c605e04ae61b2dad39f7d65d4531db860f71d4` |
| Main código / governance | `08b797e0985e123ffd4d7ca7e5a5e8f040e63851` / `a47183dfec8213c765ed43ae482c8c227760a3d5` |

Contrato e quatro anexos continuam congelados com as identidades da tarefa anterior; pacote `d1726d1ae0ae5929e6f8a97f9bb0916e3e205af6d841246b7fba58972570f69b`. O 020-A permanece em STAND-BY. A execução na nuvem não altera contrato, branch, allowlist, evidência Windows exigida ou separação implementador/revisor.

## 2. Verificações próprias e escopo

- 23 blobs de código/fixtures conferidos em tamanho, LF, SHA-256 e SHA-1 Git contra o manifesto do implementador e a árvore remota. Cobertura exata: quatro fontes/testes e 19 fixtures/manifests; nenhum caminho omitido do manifesto.
- Delta corretivo: seis arquivos; cumulativo baseline..HEAD e CP1..HEAD: os quatro caminhos permitidos e a raiz de fixtures, sem serviço/storage/registry/CLI/pyproject ou preparação química futura.
- Quatro arquivos novos no relatório, todos em `increments/021/35-checkpoint2-implementation/evidence/claude-*`, sem alteração central/histórica. O log Windows foi reencodado de texto de transporte para CP1252 exclusivamente após confirmar tamanho e SHA-1 do blob original; não foi reescrito no GitHub.
- Leitura própria do diff corretivo e dos testes novos. Comparação AST: 15 funções novas; nenhuma função de teste removida ou duplicada; apenas o teste preexistente de RAW >16 MiB mudou suas asserções para a taxonomia 021. Isso não prova que todo comportamento dos helpers/fixtures permaneceu igual: esses deltas também devem ser examinados pelo revisor.
- Derivado `1A2P_ncs_isolated.cif`: os bytes equivalem exatamente ao `1A2P_trimmed.cif` anterior menos a linha `metalc2`; todas as outras linhas, inclusive NCS, preservadas. O original e o trimmed anteriores permanecem com os mesmos blobs. A execução científica desse novo teste é evidência fornecida, não execução própria.
- Sondas puras sobre as funções reais do HEAD, com Gemmi/RDKit bloqueados, em modo normal e `-O`: coordenada citada recusada; `?` decodificado não vira null; CCD duplicado/tag desconhecida de entry recusados; endpoint indistinguível e altloc inexistente recusados. Inteiros crus `+1`/`01` aceitos e citados/float/não-ASCII/underscore recusados. Nenhuma sonda pura é apresentada como teste nativo.
- Sem checkout Git nesta recepção: não executei `git diff --check`. Fiz varredura das linhas Python acrescentadas/modificadas: nenhum trailing whitespace. Whitespace dos CIFs depositados foi preservado; o revisor deve separar essa condição do código-fonte.

## 3. Evidência fornecida e contagem

O implementador fornece Windows 11, Python 3.14.7, Gemmi 0.7.5, Pydantic 2.13.5: foco **248 passed**, regressão 020 **121 passed**, suíte **1693 passed / 5 skipped**, **1698 coletados**. Não reexecutei pytest, Gemmi nativo, RDKit ou Windows nesta recepção. Ambiente próprio: Python 3.12.14, Pydantic 2.13.4, sem os três primeiros módulos de execução citados.

A aritmética é coerente: 1664 → 1698, +34 itens; 15 funções novas: 13 simples + 14 itens de interrupção (7×2) + 7 itens de seed/IdentityBasis = 34. Esta é reconciliação estática, não coleta própria. Os cinco skips declarados são os mesmos quatro dependentes da presença do RDKit e um de privilégio de symlink no Windows, discriminados no log. Não há dedução de regressão apenas pela ausência de Windows no ambiente do revisor.

## 4. Atenções concretas para o fechamento independente

**A42-01 / MINOR-4:** o novo teste `test_identity_basis_plan_key_stable_across_hash_seeds` chama `_source_context`, `_connection_scenario` e `build_materialization_plan` no módulo de testes puro. Não chama o pipeline `materialize_receptor_cif021`, nem prova, por si só, os sete casos nativos com RAW/documentos reais. Mudar a seed também não comprova que ocorreu uma permutação das visitas relevantes. O ganho de goldens e subprocessos é real, mas a alegação de completude nativa não está estabelecida por esse teste. O revisor deve confrontar essa diferença com o requisito aceito, sem inventar novo requisito.

**A42-02 / MAJOR-2 e MINOR-5:** algumas descrições dizem que testes numéricos preexistentes foram estendidos e que há novas provas de modelos/altloc inválidos. A AST das funções de teste antigas de materialização não mudou. É necessário conferir as chamadas, helpers e casos concretos; a prosa e um nome de teste não fecham a exigência. A observação não afirma que toda cobertura está ausente.

**A42-03 / MINOR-6:** o caminho do derivado NCS é permitido para confronto pelo revisor e sua lineage de bytes foi conferida. A suficiência da prova completa e o resultado de `guard_then_omit` exigem execução/avaliação independente; não são fechados pelo hash da fixture.

Não há fechamento independente novo neste recebimento. As 7 MAJORs, 6 MINORs, 4 NOTES e as 15 classificações parciais anteriores seguem para disposição individual no parecer focal. Preservar os controles já sólidos (15 células, verificação de saída, CP1, 13 goldens, R-1, imports e lineage) sem repetir a revisão inteira por preferência.

## 5. Encaminhamento

Tarefa ativa: `tasks/021-CHECKPOINT2-FOCAL-REVIEW.json`. Revisor Claude em sessão separada do implementador; código estritamente read-only; saída apenas em nova branch própria do governance, nos caminhos da tarefa. Inputs completos e checksums em `evidence/INDEPENDENT_CP2_FOCAL_REVIEW_INPUT_IDENTITIES.json`; verificação própria e sondas anexas neste diretório. O SHA de despacho será o commit desta publicação após conferência remota; não é o antigo fca6b8b.

Não há autorização de CP3/CP4, PR, merge, alteração de main ou mudança de contrato. O recebimento torna a entrega revisável, não aprovada. Após parecer focal: reconciliação do arquiteto se necessária e, somente com fechamento suficiente, decisão futura do responsável sobre o CP2. Nenhum agente foi acionado automaticamente.

RECEIPT COMPLETE: YES
READY FOR INDEPENDENT FOCAL REVIEW: YES
INDEPENDENT FINDINGS CLOSED BY ARCHITECT: NO
READY FOR OWNER CP2 DECISION: NO
CHECKPOINT2 APPROVED: NO
CHECKPOINT3 IMPLEMENTATION AUTHORIZED: NO
FINAL SPECIFICATION FROZEN: YES
CODE REPOSITORY MODIFIED BY ARCHITECT: NO
AUTOMATED DISPATCH: NO
