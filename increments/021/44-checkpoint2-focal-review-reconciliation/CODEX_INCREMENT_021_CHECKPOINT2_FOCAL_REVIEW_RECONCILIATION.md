# Reconciliação da revisão focal do CP2 — Incremento 021

Codex arquiteto · 29/11/2026 · America/Sao_Paulo.

## 1. Snapshot e natureza

O parecer independente `REQUEST_CHANGES` foi recebido e confrontado com o código real, o contrato congelado e fontes primárias. Este documento consolida as correções residuais dentro da autorização existente do CP2. Não altera contrato, catálogo, main, código ou parecer histórico; não fecha achados em nome do revisor.

| Entrada | Snapshot confirmado |
|---|---|
| Coordenação | `60b00b772097a28b638ace97ec6f4bb1cd07d21b` |
| Parecer focal | `claude/021-cp2-focal-review-20261129` @ `2be191ef39460ec860cf35ef878e05ed7b7d6e66` |
| Parent único do parecer | `60b00b772097a28b638ace97ec6f4bb1cd07d21b` |
| Código | `feature/increment-021-receptor-materialization` @ `2410e1220febd79cfc81f348720429bb1ac28cfe` |
| Relatório confrontado | `962ba452c41a0529295d258339326734aaeb612b` |
| Main código / governance | `08b797e0985e123ffd4d7ca7e5a5e8f040e63851` / `a47183dfec8213c765ed43ae482c8c227760a3d5` |

Os 12 arquivos novos do parecer (11 saídas declaradas mais o próprio manifesto) conferem em LF, bytes, SHA-256 e SHA-1 Git. Principal: 230 linhas, 20.745 bytes, SHA-256 `030cd02f3df197700ea7d0bd21070d9a27f00c6bc9b11e17329508f20fef2672`. Não houve divergência de entrada. Normativos preservados: pacote `d1726d1ae0ae5929e6f8a97f9bb0916e3e205af6d841246b7fba58972570f69b`.

## 2. Disposição de todos os achados anteriores

| Item | Disposição independente recebida | Disposição do arquiteto / ação |
|---|---|---|
| MAJOR-1 | CLOSED | Aceito; preservar guarda nativa de frames e controles literais |
| MAJOR-2 | PARTIAL, comportamento correto | Aceito; FR-03: testes permanentes e errata factual do relatório |
| MAJOR-3 | CLOSED | Aceito; preservar null real versus token citado |
| MAJOR-4 | CLOSED | Aceito; preservar guardas/auditoria de `_entry` e `_chem_comp` |
| MAJOR-5 | PARTIAL | Aceito; FR-01: coerência átomos↔scheme↔branch_list |
| MAJOR-6 | CLOSED | Aceito; preservar endpoints; O-1 qualificado abaixo |
| MAJOR-7 | PARTIAL | Aceito; FR-02: recusa estreita de ocorrência não distinguível |
| MINOR-1 | CLOSED | Aceito; preservar ordem de tags e linhas |
| MINOR-2 | CLOSED | Aceito; snapshots dos quatro documentos reais |
| MINOR-3 | CLOSED | Aceito; manter 14 casos; call-count adicional é sugestão não bloqueante |
| MINOR-4 / A42-01 | PARTIAL | Aceito; FR-04: tornar permanente a prova nativa demonstrada pelo revisor |
| MINOR-5 / A42-02 | PARTIAL | Aceito; FR-05: testes permanentes e qualificação O-2 |
| MINOR-6 / A42-03 | CLOSED | Aceito; derivado NCS tem prova nativa e lineage válidas; N-B não reabre fechamento |
| NOTE-1 | PRESERVADA | Preservar whitespace científico depositado |
| NOTE-2 | PRESERVADA | Manter originais/derivados/inventários identificados |
| NOTE-3 | PRESERVADA | Carry da precedência para gate CP3, sem implementar agora |
| NOTE-4 | PRESERVADA | Manter perfil conservador para operador 2 |

Oito de treze achados foram fechados independentemente; cinco permanecem parciais. Não se confundem três MAJORs históricos parciais com três falhas científicas atuais: MAJOR-2 agora é prova permanente/documentação; MAJOR-5/7 têm comportamentos residuais. Há ainda N-A, MINOR preexistente qualificado para correção abaixo. Nenhum fechamento é reaberto por preferência.

## 3. Soluções arquiteturais concretas

### 3.1 FR-01 — átomos branched e esquema de numeração

Aceito o contraexemplo: conferir apenas lista↔link↔scheme deixa passar NAG/BMA observados em posições incompatíveis com as declarações. §11 exige coerência átomo↔branch↔CCD na fonte relevante e na saída. A sonda pura própria confirmou o caso pelas funções reais de categoria; a execução pública nativa é do revisor.

Mapear cada ocorrência branched retida em M por **asym/entity e identificadores fonte suportados**, formando candidatos inequívocos e validando a chave completa entidade/num/componente do scheme/lista. Manter variantes legítimas de micro-heterogeneidade/altloc, sem first-match, num fictício ou exigência de coordenadas para monômero não observado. Não comparar coordenadas por distância nem reconstruir grafo.

As fontes oficiais wwPDB foram consultadas nesta reconciliação e corrigem uma ambiguidade importante da expressão genérica "pdb/auth seq":

| Campo do scheme | Referência fonte documentada |
|---|---|
| `pdb_seq_num` | `_atom_site.auth_seq_id` |
| `auth_seq_num` | `_atom_site.pdbx_auth_seq_id`, outro campo; não é alias do anterior |
| `pdb_asym_id` | `_atom_site.auth_asym_id` |
| `mon_id` | `_atom_site.label_comp_id` |
| `pdb_mon_id` | `_atom_site.auth_comp_id`, não `label_comp_id` |
| `num` | `_pdbx_entity_branch_list.num`, não numeração do autor |
| `pdb_ins_code` | `_atom_site.pdbx_PDB_ins_code` |

Usar os namespaces corretos, lendo os campos opcionais já suportados de `_atom_site` por ordinal quando necessário; não estender schemas congelados ou inventar `auth_comp_id` a partir do label. Numeração de autor é identificador, pode conter letras/sinais e não passa por coerção numérica. Exigir mapeamento demonstrável com as colunas fonte; contexto insuficiente/contraditório recusa no perfil, sem afirmar que todo mmCIF seria inválido pelo DDL. A regra não é `num == auth_seq_id`. Detalhes e URLs em `evidence/PRIMARY_SOURCE_CHECKS.json`.

Provas permanentes nativas: os dois contraexemplos, controle válido completo, esquema com numeração de autor diferente do índice branch, aliases de componente legítimos e campos de inserção, ambiguidade/ausência de vínculo e monômero declarado sem coordenadas. Enriquecer explicitamente fixtures unitárias que não forneciam vínculo comprovável; não enfraquecer uma asserção cientificamente correta.

### 3.2 FR-02 — ocorrência sem label_seq nem auth_seq

Aceito. `OccurrenceIdentity` recusa corretamente, mas o fluxo público deixa escapar `ValidationError` sem code/phase. Minha sonda pura confirma a origem no construtor; o escape público foi reproduzido nativamente pelo revisor.

Preferência: guardar explicitamente a ausência de ambos os identificadores em `_build_atom_observations`, antes da construção da identidade. Lançar `MaterializationAdapterError(INVALID_CIF)`; a captura estreita já existente converte para `MaterializationExecutionError(INVALID_CIF, phase='plan') from error`. Não capturar `ValidationError` em torno de todo o pipeline; não usar `except Exception/BaseException`. Preservar o modelo puro/CP1 e KI/SystemExit. Teste permanente nativo da água sem sequência, causa e controles válidos label/auth.

### 3.3 FR-03 e FR-04 — prova permanente e honestidade documental

Aceito a qualificação do revisor: gramática, inteiros `+1`/`01` e sete pares funcionam nativamente; ainda faltam os testes permanentes descritos pela tarefa. Não há nova decisão científica a tomar. Adicionar casos de occupancy/B citados, formal_charge, NCS/tensor citados e controles lexicais válidos/inválidos. Não calcular carga, impor faixa química ou transformar IDs nativos/operadores em números.

Para sete pares: função pública real, RAW e quatro documentos reais, seeds e inversão efetiva da visita em memória sobre os mesmos bytes. O revisor já mostrou viabilidade em 42 execuções e recomputou os envelopes. Reusar a técnica revisada, adaptada ao repositório, sem dependência de caminhos `/tmp` de outra sessão. Instrumentação só muda ordem de dicionários do DOM real; não simula aceitação científica. Fixar expectativas independentes após FR-06; registrar payloads e relação entre oráculos puros/nativos. Não exigir igualdade entre pares com RAWs diferentes.

O relatório anterior permanece histórico. Publicar errata nova identificando que as extensões de testes afirmadas não existiam, quais foram adicionadas agora e seus resultados. Não repetir a frase "tudo corrigido" enquanto algum item estiver pendente.

## 4. Qualificações solicitadas ao arquiteto

**O-1 — sem nova correção contratual.** O §6 exige IDs atômicos globalmente únicos e identidade de ocorrência distinguível; §9 exige endpoint inequívoco. Não há exigência explícita de validador universal de duplicação física fora de conexões. A sugestão anterior "fronteira fonte/resolver" oferecia local de implementação, não ampliava o contrato. Preservar MAJOR-6 CLOSED e sua recusa em endpoints. Não introduzir rejeição global adicional, nem anunciar que esse recorte valida integridade química geral. NOTE não bloqueante.

**O-2 — aceito dentro de MINOR-5 / FR-05.** Modelo informado inexistente no RAW não é "outro modelo conhecido". §11 manda resolver contexto antes de omitir; minha sonda pura confirma que hoje retorna 1/0/0. Exigir modelo fonte realmente presente e contexto resíduo/altloc correspondente naquele modelo. O caso de outro modelo realmente existente, com ocorrência correspondente excluída, continua válido com interseção zero. Se só existe outro resíduo/modelo parecido, o contexto nomeado não foi resolvido. Nulos mantêm a interpretação suportada existente. Testes permanentes: modelo 2 inexistente em 3DG1 recusa; contexto válido em segundo modelo real excluído produz zero; componentes removidos e contadores já provados preservados. Não aplicar a mesma exigência de coordenadas às categorias específicas de resíduos ausentes.

**N-A — aceito, MINOR de identidade de auditoria / FR-06.** O nome canônico de categoria usado no catálogo e em CategoryDecision é `_struct_conn`; ConnectionDecision usa `struct_conn` no envelope. A recomputação própria confirma dois hashes para os mesmos tokens/ordinal/contexto. A escolha do underscore resulta da leitura conjunta dos envelopes e nomes canônicos congelados; não é citação de uma frase isolada que o schema não contém. Corrigir o ponto de chamada da conexão para `_struct_conn`, sem normalização global de identificadores ou mudança de tokens/ordem. Uma linha fonte deve ter a mesma identidade nos dois caminhos de auditoria.

Essa correção muda deliberadamente os hashes CP2 que dependem da linha/conexões/plano. Atualizar somente os oráculos CP2 afetados após recomputação independente dos envelopes; registrar o delta esperado e preservar os 13 goldens CP1. É correção da implementação do contrato congelado, não novo schema/profile/catálogo nem migração de bundles; o CP2 não foi aprovado/publicado como bundle final. Prova permanente: linha real identificada pelo ordinal, envelope manual `_struct_conn`, ConnectionDecision e row-key de entrada do source_rows_key concordantes.

**N-B — NOTE documental aceita.** O derivado NCS deixa anotações antigas de coordenação em `_pdbx_struct_conn_angle` e `_struct_site_gen`. Registrar a limitação em novo relatório/adendo de proveniência; não reescrever os CIFs para apagá-la. A prova NCS e MINOR-6 continuam fechadas.

**Carry CP3 — `AuditRecord.source_entry_id`.** Requisito congelado já existente. Preservar no próximo gate a transmissão do id original; o hash da linha fonte no CP2 já foi fechado. Nenhuma implementação de CP3 é autorizada por este carry.

## 5. Evidência, limites e contagens

Minha execução: Python 3.12.14, sondas puras normal e `-O`, opcionais bloqueados, cópia externa dos módulos exatos. Sem pytest/Gemmi nativo/RDKit/Windows, sem instalações ou alterações de código. Confirmei aceitação indevida do ramo em `compute_category_decisions`, erro não tipado no construtor de identidade, modelo inexistente convertido em zero e divergência de hashes por namespace. Isso corrobora a análise, não substitui execução pública nativa.

Revisor independente: 248 foco e 121 regressão 020 passaram; 1603 itens coletados versus 1698 no Windows, diferença de 95 dos dois módulos RDKit não coletados. A suíte Linux registra 1531 passed/67 falhas de ambiente/7 skips; sete inclui dois skips de módulo, além de cinco itens. As 67 falhas também estão no parent. Houve ainda um caso preexistente de concorrência flaky FAILED→PASSED, com três reruns isolados positivos; não declarar que todos os resultados históricos foram idênticos. Novos +34 itens, zero removidos. Os números Windows 1693/5 continuam fornecidos, não execução minha.

Matriz independente: 78 COVERED/1 PARTIAL/0 GAP, 79 cenários; somente T021-072 permanece parcial. COVERED por sonda independente não equivale a prova permanente no repositório; daí FR-03/04/05. Os fechamentos sólidos, 15 células, CP1/R-1/13 goldens/3 NOTES e verificações de saída ficam preservados, com regressão dirigida às mudanças reais.

## 6. Despacho e limite de autorização

Tarefa: `tasks/021-CHECKPOINT2-FOCAL-RESIDUAL-CORRECTIONS.json`, implementador separado do revisor. A autorização humana original do CP2 continua suficiente para essas correções dentro dos quatro arquivos e fixtures já permitidos. Não é preciso reapresentar a mesma autorização nem obter mudança contratual. Nenhuma escolha de escopo depende do responsável nesta reconciliação.

Implementar os seis grupos em conjunto, verificar todos os critérios antes de declarar entrega completa, publicar relatório/errata/testes/manifesto próprios em branch do governance. Ambiente de nuvem permitido; distinguir testes Linux e Windows, falhas ambientais e regressões. Não marcar Linux como Windows nem implantar CI/automação sem autorização. Preservar a tarefa/parecer anteriores como registros; STATUS aponta a nova tarefa. Após entrega concreta, o arquiteto prepara fechamento focal separado, sem repetir a auditoria inteira.

RECONCILIATION COMPLETE: YES
WITHIN-SCOPE CP2 RESIDUAL CORRECTIONS AUTHORIZED: YES
READY FOR OWNER CP2 DECISION: NO
CHECKPOINT2 APPROVED: NO
CHECKPOINT3 IMPLEMENTATION AUTHORIZED: NO
FINAL SPECIFICATION FROZEN: YES
INCREMENT 020-A: STAND-BY
INDEPENDENT RESIDUAL FINDINGS CLOSED BY ARCHITECT: NO
CODE REPOSITORY MODIFIED BY ARCHITECT: NO
AUTOMATED DISPATCH: NO
