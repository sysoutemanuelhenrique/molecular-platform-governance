# Recebimento R-EMPTY e preparação do fechamento focal consolidado — Incremento 021 CP2

Codex arquiteto · 08/12/2026 · America/Sao_Paulo.

## 1. Snapshot e identidades confirmadas

| Referência | Snapshot remoto confirmado |
|---|---|
| Coordenação de entrada | `c9a693790c136eab227f9551e3d9e50e262aa788` |
| Código final a revisar | `856bcc5ac377f619febf7fc58643b50506303ef1` |
| Parent único | `3390550c2c8c3b7b9d7921f9e4acc47266ffefb7` |
| Relatório R-EMPTY | `claude/021-cp2-adapter-validation-correction-20261129` @ `a4dd9e55c97dc26f30e96b00a75c119a21c62517` |
| Parent único do relatório | `c9a693790c136eab227f9551e3d9e50e262aa788` |
| Relatório FR-01..06 | `8a689a58145eebf4834408d834a4e64df2d28696` |
| Último parecer independente | `2be191ef39460ec860cf35ef878e05ed7b7d6e66` |
| Main código / governance | `08b797e0985e123ffd4d7ca7e5a5e8f040e63851` / `a47183dfec8213c765ed43ae482c8c227760a3d5` |

Todos os HEADs coincidiram antes do trabalho. O relatório R-EMPTY tem 107 linhas, 10.443 bytes, SHA-256 `83e423ff42f9ecf38666aacf3f747b6815d506ca4b3e0666399da3504d5cd1a7`. Conferi os 23 blobs de código/fixtures e as 13 saídas do relatório em bytes, LF, SHA-256 e SHA-1 Git. O manifesto de saída lista 12 saídas e exclui a si mesmo; sua identidade também foi conferida. Não houve mismatch.

## 2. Escopo e correção recebidos

Delta `3390550..856bcc5`: somente `src/molecular/receptor_parsing.py` e `tests/test_receptor_parsing.py`. Os outros dois arquivos CP2 e todas as 19 fixtures/manifests permanecem byte-idênticos. Cumulativo baseline..HEAD: quatro caminhos de código/testes CP2 mais a raiz de fixtures; delta consolidado `2410e122..856bcc5`: apenas os quatro caminhos. Nenhum serviço/storage/CLI/pyproject/contrato/main foi alterado.

Leitura própria do patch: `pydantic.ValidationError` é capturado somente ao construir o `AtomObservation` individual, reerguendo `MaterializationAdapterError(INVALID_CIF) from error`. A tradução pública existente permanece e fornece INVALID_CIF/plan, com cadeia de causas. A mensagem é fixa/limitada ao índice fonte, sem concatenar dump, tokens CIF ou caminho. Não há catch genérico novo, ampliação de regra científica ou alteração de schemas.

Os três testes novos parametrizados produzem dez itens: quatro negativos de identificador vazio citado, três controles válidos, três exceções que devem propagar por identidade (KeyboardInterrupt, SystemExit, RuntimeError). AST comparada: nenhuma função antiga de parsing alterada/removida; apenas três funções novas ao final. Isso preserva as evidências FR-01..06 recebidas, sem declarar seu fechamento independente.

## 3. Evidência observada e fornecida

Execução própria: Python 3.12.16 neste ambiente, sem Gemmi/pytest/RDKit. Executei imports reais dos módulos com importação dos opcionais bloqueada, em modo normal e `-O`: nenhum import nativo tentado. A verificação AST do bloco de captura confirma uma única construção de DTO e uma única classe capturada, com causa preservada. Conferi as identidades, escopo, registros e linhas Python acrescentadas/modificadas (sem whitespace final). Não executei pytest, pipeline nativo ou Windows, nem git diff --check em checkout.

Implementador, Linux com Gemmi 0.7.5/RDKit presentes: **1805 coletados**, **355 foco**, **121 regressão 020**, **1710 passed / 91 failed / 4 skipped** na suíte; parent3390550:1700/91/4,1795coletados. Esses números são execução do implementador, não minha nem de um revisor independente. Não é suíte verde. As quatro omissões dependem da presença de RDKit; as 91 falhas são classificadas no relatório como Route B indisponível no Linux (65 atomic,25 promotion_service,1 CLI).

Conferi nos dois logs publicados os mesmos 91 node IDs de falha. A declaração de zero alterações nos 1795 desfechos comuns vem do resumo de comparação JUnit fornecido, não de uma reexecução/reconstrução própria de todos os resultados. Arquivo de novos node IDs contém dez entradas únicas; 1795+10=1805 e345+10=355. O log de regressão sobre parent declara4failed/6passed nos testes novos, precisamente os quatro negativos do defeito. Os logs são versões com caminhos do container normalizados pelo autor; seus hashes identificam esses bytes publicados.

O JSON de reprodução depois do patch registra code_head3390550 por ter sido executado na árvore corrigida antes do commit, como o relatório declara. Isso não é evidência de executar o commit final imutável; tampouco é contradição ocultada. O fechamento independente deve executar856bcc5 diretamente. Windows não foi executado nesta entrega; suas contagens antigas continuam históricas/fornecidas.

## 4. Fechamento independente a executar

Há resposta concreta e revisável para R-EMPTY e para FR-01..06. Não permanece impedimento arquitetural conhecido que justifique pedir outra implementação antes da revisão. **O recebimento não fecha nenhum residual independentemente e não aprova CP2.**

A tarefa `tasks/021-CHECKPOINT2-CONSOLIDATED-FOCAL-REVIEW.json` confronta o delta2410e122..856bcc5, com atenção ao delta estreito3390550..856bcc5. Verificar FR-01..06, os cinco achados antes parciais, N-A e R-EMPTY, controles positivos, goldens CP2 deliberadamente atualizados e errata. Preservar os oito fechamentos independentes anteriores, quatro NOTES, CP1/13goldens/R-1 e qualificações O-1/O-2/N-B. Reutilizar a matriz79 anterior, distinguindo cobertura independente herdada, novos testes permanentes e execuções próprias; não repetir auditoria completa por preferência.

Revisor em sessão separada do implementador; código read-only, saídas somente em nova branch própria do governance e caminhos da tarefa. Relatório e scripts antigos são inputs imutáveis, não autorizações para alterar contratos. Nenhum agente foi acionado automaticamente. Após parecer suficiente, o responsável decidirá sobre CP2; CP3/CP4 continuam não autorizados e020-A em STAND-BY.

R-EMPTY DELIVERY RECEIVED: YES
READY FOR CONSOLIDATED INDEPENDENT FOCAL REVIEW: YES
INDEPENDENT RESIDUAL CLOSURE BY ARCHITECT: NO
READY FOR OWNER CP2 DECISION: NO
CHECKPOINT2 APPROVED: NO
CHECKPOINT3 IMPLEMENTATION AUTHORIZED: NO
FINAL SPECIFICATION FROZEN: YES
CODE REPOSITORY MODIFIED BY ARCHITECT: NO
AUTOMATED DISPATCH: NO
