# Autorização do responsável — Incremento 021, Checkpoint 3

Registro por Codex arquiteto em 08/12/2026 (America/Sao_Paulo). Origem: mensagem direta de Emanuel Henrique da Silva nesta conversa. Não é consentimento inferido de documento, commit ou parecer de agente.

## Mensagem literal recebida

```text
Autorizo somente o Checkpoint 3 do Incremento 021,
conforme tasks/021-CHECKPOINT3-IMPLEMENTATION.json
publicada no commit
091afe3396151e153a47d3a4d661b2bc02c639b4.

Incluo a ponte aditiva de auditoria descrita no brief,
nos dois arquivos do adaptador e seus testes.

Autorizo implementação, testes, commit e push apenas
na allowlist da tarefa, partindo de
856bcc5ac377f619febf7fc58643b50506303ef1,
na branch feature/increment-021-receptor-materialization.

Autorizo o relatório nos caminhos definidos,
em branch própria do governance.

Não autorizo CP4, alteração do contrato congelado,
PR, merge ou alteração de main.
```

## Alcance autorizado e preservação do contrato

1. Tarefa preparada e aprovada para execução: `tasks/021-CHECKPOINT3-IMPLEMENTATION.json` no commit `091afe3396151e153a47d3a4d661b2bc02c639b4`. Brief, matriz31cenários e manifestos permanecem byte-idênticos naquele snapshot. Este registro satisfaz a pendência de autorização da preparação; não altera sua descrição histórica.
2. Código de partida obrigatório: `856bcc5ac377f619febf7fc58643b50506303ef1`, branch `feature/increment-021-receptor-materialization`. O primeiro commit de implementação deve descender diretamente dessa base, sem integrar trabalho externo, reescrever história ou alterar main.
3. Somente os oito arquivos da allowlist, mais fixtures **novas** no root `tests/fixtures/receptor_materialization/`. Os seis arquivos principais novos são storage/registry/service e seus três testes. Os dois existentes são `src/molecular/receptor_parsing.py` e `tests/test_receptor_parsing.py`, apenas para a ponte aditiva de auditoria do brief§2.1.
4. A autorização da ponte é explícita: compartilhar o pipeline já aprovado e transmitir token entry original/observações necessárias pela fronteira própria, sem reabrir/reparsear RAW, duplicar ciência, expor Gemmi ou alterar o retorno/comportamento/hashes do ponto de entrada CP2 existente. Redistribui apenas essa integração entre checkpoints dentro da allowlist total; não altera schema, algoritmo, perfil, catálogo ou contrato científico congelado.
5. Implementação, testes, commit e push autorizados somente nessa feature. Relatório e evidências próprios nos caminhos definidos pela tarefa, em branch própria do governance, sem atualizar STATUS/tarefas centrais. Verificar branch/HEAD antes de agir e imediatamente antes de publicar. Se o ambiente impuser branch incompatível, registrar o bloqueio; não publicar em alternativa não autorizada.
6. Preservar todas as NOTES, os fechamentos CP1/CP2, os 13 goldens CP1, a precedência normativa e o lineage. Os avisos históricos de não implementação nos documentos de preparação descrevem a etapa anterior; a execução atual deriva exclusivamente desta mensagem e desta tarefa atualizada.
7. CP3 exige evidência Windows 11 x64/NTFS local, Gemmi0.7.5 real, concorrência de dois processos e demais gates do contrato. Execução Linux pode avançar implementação/testes compatíveis, mas não comprova o gate Windows. Se Windows não estiver disponível, publicar resultados reais e a pendência; não declarar CP3 aprovado/concluído integralmente nem suporte POSIX de produção. Não usar mocks de host como qualificação Windows.
8. Nenhum pytest/Gemmi/Windows executado pelo arquiteto neste registro. Esta publicação não significa que o implementador iniciou; o encaminhamento é manual. Nova entrega passa por recebimento do arquiteto, revisão independente separada e decisão do responsável.

## Exclusões mantidas

CP4, mudança do contrato congelado, PR, merge, alteração de main, tag/release, dependências/configurações/visibilidade ou automação continuam fora desta autorização. Não tocar em atomic.py, activity.py, modelos/registries020, CLI, módulos ligantes/tautômeros ou arquivos fora da allowlist. Não reescrever fixturesCP2 nem documentos históricos. Preservar itens locais pessoais/untracked. O 020-A permanece STAND-BY.

CHECKPOINT3 OWNER IMPLEMENTATION AUTHORIZATION RECEIVED: YES
CHECKPOINT3 IMPLEMENTATION AUTHORIZED: YES
RESTRICTED AUDIT BRIDGE AUTHORIZED: YES
CODE COMMIT AND PUSH AUTHORIZED WITHIN TASK: YES
OWN GOVERNANCE REPORT PUBLICATION AUTHORIZED: YES
CHECKPOINT3 APPROVED: NO
CHECKPOINT4 IMPLEMENTATION AUTHORIZED: NO
FINAL SPECIFICATION FROZEN: YES
CODE REPOSITORY MODIFIED BY ARCHITECT: NO
AUTOMATED DISPATCH: NO
