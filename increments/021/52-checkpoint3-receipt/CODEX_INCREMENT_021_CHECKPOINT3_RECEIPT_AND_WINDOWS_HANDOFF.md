# Incremento 021 — recebimento do CP3 e encaminhamento Windows

Codex arquiteto. Recebimento da entrega; **não é revisão adversarial completa nem aprovação do CP3**. Probes próprios de lógica pura são separados dos testes fornecidos pelo implementador.

## 1. Snapshots e identidade

| Referência | SHA remoto confirmado |
|---|---|
| Coordenação/despacho autorizado | `defb182c46fe2757e6ae63a3c3d19e358a76d61f` |
| Código CP3 | `382bde46f0465f8b3593387048ce870bf242bb8d` |
| Parent direto CP2 aprovado | `856bcc5ac377f619febf7fc58643b50506303ef1` |
| Relatório do implementador | `de340b74dbdc0c4e5ae13069c9f4484ef09d3422`, branch `claude/021-cp3-implementation-20261208` |
| Main código / governance | `08b797e0985e123ffd4d7ca7e5a5e8f040e63851` / `a47183dfec8213c765ed43ae482c8c227760a3d5` |

Os HEADs coincidem com a entrega e o despacho. Um commit de código filho direto da base. Conferidos SHA-256/tamanho/linhas e blob Git de **10 arquivos de código/fixture** e **12 saídas do relatório**, estas com11entradas no manifesto que exclui a si próprio. Relatório principal:132LF,10.337bytes,SHA-256 `3954891ec0ac6cc1a45274ccd2ce5d3f44d8e0e7e65b70b8d94b3955260a8eac`. As instruções/tarefa e os cinco normativos também conferem com os blobs e identidades pinados. O manifesto do implementador diz ter verificado42inputs; este recebimento não reexecuta toda aquela auditoria histórica.

## 2. Escopo recebido

Delta: seis módulos/testes novos, adapter e teste aditivos, duas fixtures novas cp3_io. Todos os10caminhos estão na allowlist autorizada. As19fixtures/manifestosCP2 são byte-idênticos e o módulo/teste de domínioCP1/CP2 não mudou. AST:108funções de teste anteriores de parsing preservadas;10novos testes de ponte mais1helper. A equivalência científica completa da ponte continua objeto de revisão independente; a comparação de blobs/AST não é nova execução Gemmi.

Matriz fornecida:71linhas de dados,31ids normativos distintos; todos os nomes de função referenciados existem. Isso prova rastreabilidade documental, **não** que as asserções provam integralmente cada contrato. Não classificar31COVERED apenas por essa tabela.

## 3. Evidência executada e fornecida

Fornecido pelo implementador/Linux:186passed/4skipped no focoCP3;556/4 nos cinco arquivos;121passed regressão020;2010coletados→1911passed/91failed/8skipped na suíte completa, frente a1805→1710/91/4 na base. Delta+205itens, sem remoção e sem mudança de desfecho antigo conforme o relatório. As listas publicadas de91falhas são **byte-idênticas**, conferidas por mim. Não há arquivo de todos os desfechos individuais neste pacote que permita ao arquiteto comprovar sozinho a afirmação dos1805resultados invariantes; ela permanece fornecida.

Próprio do arquiteto: identidades/parent/allowlist/AST/contagens documentais e chamadas restritas de funções puras de produção em cópia temporária externa, Python3.12.16, imports Gemmi/RDKit bloqueados sem stubs. O probe comprova importação dos módulos puros, o comportamento atual da contagem whole-partner, o código de versão ausente/cause e propagação da mesma instância de KeyboardInterrupt/SystemExit sem recursos. **Não executei pytest, Gemmi nativo, Windows/NTFS, processos concorrentes ou materialização científica.** O probe não substitui esses gates.

Correção documental **DOC-01/MINOR**: `claude-cp3-test-counts.json` declara55funções de service; AST do arquivo entregue tem **53**, sem classe de teste ou async que justifique55. Storage31 e registry16 conferem; ponte10confere. O dado não altera por si o delta informado de205itens. Registrar errata em documento novo na próxima entrega; não editar relatório histórico nem inventar dois testes faltantes.

## 4. Disposição arquitetural da seção6

| Item | Disposição nesta triagem | Fundamentação / limite |
|---|---|---|
| 6.1 contagens metalc/hydrog | **Q-SUMMARY: interpretação pendente de revisão independente** | Registry conta decisões com reason whole-partner, não todos os metalc/hydrog omitidos. Probe com duas linhas metalc omitidas, uma both-removed e outra whole-partner, devolve omitted_connection_count=2 e omitted_metalc_count=1. Cada decisão corresponde a linha: não se trata de contagem de átomos/endpoints. SCHEMAS§7 não explicita esse recorte por reason; não fixar nova semântica de campo nem re-pin de golden por ratificação unilateral. Revisão deve confrontar corpo/anexo e casos K=0/K=1 antes da aceitação. |
| 6.2 versão da aplicação ausente | **Aceito no nível arquitetural com limite** | A recusa configuration/preflight e a cause são comprovadas; contrato§12 exige distribuição instalada sem inventar versão, mas não determina código específico para essa ausência. UNSUPPORTED_PLATFORM é mapeamento atual, não novo suporte ou mudança contratual. Não classificar preferência de nome como violação sem evidência. Verificação de aplicação é feita no run; os demais pontos devem respeitar a ordem de suas próprias operações. |
| 6.3 reused=False em leitores | **Aceito** | Show apenas lê resultado; reused descreve a reutilização idempotente em declare/run. Não significa que o bundle lido é novo. Readers continuam obrigados a íntegro/published, sem recapturar RAW. |
| 6.4 inesperadas sem activity | **Parcial; qualificação para revisão** | Mesma instância de interrupção/unwind é compatível. Não estender essa regra a falhas esperadas de I/O/UTF8/YAML/Pydantic/publicação: estas devem ter taxonomia/causa/detalhes e activity normativa. Revisão deve procurar escapes de falhas esperadas; não exigir conversão de todo erro de programação em erro científico nem aceitar a isenção ampla como contrato. |
| 6.5 órfãos | **Aceito como protocolo, eficácia pendente** | Sem remoção automática/expiração/roubo. Reserva órfã sem resultado dá BUSY; resultado íntegro pode ser reused sem apagar reserva alheia (§14). Publicação incerta preserva resíduos e estado indeterminado; essa exceção não autoriza apagar destino presumido. |
| 6.6 raízes compartilhadas | **Aceito com precisão** | Roots compartilhadas novas e validadas podem permanecer e não são compensadas. O fato de determinado teste observar apenas receptor_materializations não torna essa a única sharedroot permitida no contrato; locks/work/policies têm o mesmo princípio. Nunca tolerar perda/alteração de conteúdo preexistente sob a rubrica de sharedroot. |
| 6.7 st_ino | **Pendente de execução Windows** | Comparação (st_dev,st_ino,kind) é usada entre lstat/fstat e na reconciliação. Não presumir correspondência Windows a partir de POSIX, nem relaxar identidade se falhar. Usar o handle real CreateFileW→open_osfhandle e as funções de produção. |

Essas disposições não são fechamento independente. Q-SUMMARY e a qualificação de6.4 ficam explicitamente no escopo da revisão posterior; nenhuma correção de código está sendo despachada por este recebimento. Os pytest.raises(Exception) apontados em testesCP2 são históricos e não foram introduzidos pela ponte; não reabrir CP2 só por preferência. Uma violação/regressão concreta ainda pode ser examinada com evidência.

## 5. Próximo gate já abrangido pela autorização CP3

Preparada `tasks/021-CHECKPOINT3-WINDOWS-VALIDATION.json`: **execução de testes/sonda em Windows11x64/NTFS local, código somente leitura no SHA382bde4**. O responsável já autorizou testes e relatório CP3; não se exige outra aprovação para executar esses testes existentes. Esta tarefa não permite corrigir código, alterar contrato, integrar branch ou repetir implementação. Instalações globais/configurações não estão incluídas; usar ambiente isolado já disponível ou declarar impedimento.

Rodar os quatro testes antes pulados, os processos reaisT021-101/102/114, reader concorrente, renameT021-115 e as suítes de foco/cumulativa/regressão/completa. Conferir host/volume real, share mode, reparse disponível, igualdade/estabilidade deidentidade incluindo fstat/lstat. Skips justificáveis são individualizados; não prometer um número fixo de skips no Windows nem declarar todos os cenários provados por suitegreen. Se um teste falhar, guardar resultado e solicitar correção; não editar o código durante a validação. Nenhum reset/clean/stash/force ou acesso aos itens pessoais preservados.

Relatório novo em `increments/021/53-checkpoint3-windows-validation/CLAUDE_INCREMENT_021_CHECKPOINT3_WINDOWS_VALIDATION.md`, evidências `evidence/claude-*`, branch própria criada do commit de publicação desta tarefa. Mantêm-se o relatório Linux e seu parent históricos. Próximo fluxo: recebimentoWindows→revisão independente separada de CP3, com notasQ-SUMMARY/DOC-01 e interpretações acima→reconciliação→decisão do responsável. Se Windows estiver inacessível, registrar bloqueio de execução sem dispensar o gate.

CP3 IMPLEMENTATION RECEIVED: YES
CP3 WINDOWS QUALIFICATION COMPLETE: NO
READY FOR OWNER CP3 APPROVAL: NO
CHECKPOINT3 APPROVED: NO
CHECKPOINT4 IMPLEMENTATION AUTHORIZED: NO
FINAL SPECIFICATION FROZEN: YES
CODE REPOSITORY MODIFIED BY ARCHITECT: NO
AUTOMATED DISPATCH: NO
