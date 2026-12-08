# Incremento 021 — preparação do Checkpoint 3

Codex arquiteto · 08/12/2026 · **PREPARADO; IMPLEMENTAÇÃO NÃO AUTORIZADA**.

## 1. Autoridade e snapshots

O responsável aprovou CP2 em `856bcc5ac377f619febf7fc58643b50506303ef1` e permitiu preparar esta tarefa. Mensagem literal em `increments/021/49-checkpoint2-acceptance/OWNER_CHECKPOINT2_ACCEPTANCE.md`. Esta preparação não é ordem de execução. Antes de implementar, exigir autorização própria que identifique o commit deste pacote e a allowlist, inclusive a ponte de integração explicitada abaixo; o arquiteto então registra autorização e despacho imutável. Não inferir consentimento de flags, autoria de commit ou existência de JSON.

| Referência | Snapshot de entrada |
|---|---|
| Governance, coordenação `docs/020-a-candidate1-review-20261020` | `94d708195a0975453368d484746cd444ab0d7b6d` |
| Código, `feature/increment-021-receptor-materialization` | `856bcc5ac377f619febf7fc58643b50506303ef1` |
| Parecer independente CP2 consolidado | `379e0230cfe087b46e7934bf14ea0f2b4bdd3b6b` |
| Main código / governance | `08b797e0985e123ffd4d7ca7e5a5e8f040e63851` / `a47183dfec8213c765ed43ae482c8c227760a3d5` |
| Congelamento normativo | `b0e60f6528f6fcb828aa6dd5577824e08c7c9fac` |

Os cinco arquivos normativos têm identidades no manifesto de inputs; chave do pacote `d1726d1ae0ae5929e6f8a97f9bb0916e3e205af6d841246b7fba58972570f69b`. Corpo §§3–5,8,12–20; SCHEMAS §§1–2,5–9; cenários T021-091–120 e T021-163. Cabeçalhos históricos de draft nos anexos não retiram a autoridade do congelamento. Divergência de contrato/identidade/HEAD suspende a execução; não selecionar versão conveniente nem alterar a especificação.

## 2. Entrega e divisão de responsabilidades

Entregar captura validada das quatro fontes e RAW, persistência create-once de política/bundle e Application Service com preview, declaração, execução e leituras. O resultado é **estrutura materializada**, sem preparação química, novo estado/conformer, nova inspeção, reparo ou docking. CP4 (CLI) está fora desta tarefa.

- `receptor_materialization_storage.py`: perfil Windows/NTFS, contenção, leitura limitada/no-follow/identidade, snapshots, diretórios privados, reservas exclusivas, publicação e unwind de recursos próprios.
- `receptor_materialization_registry.py`: records/outcomes necessários ao armazenamento, serialização fechada, política e bundle fixos, verificação de integridade/idempotência e readers. Tipos auxiliares podem ser compartilhados pelos três módulos novos sem ciclo de imports; o contrato não impõe que residam no módulo CP1.
- `receptor_materialization_service.py`: funções públicas da §17 com `project_dir` resolvido, preflight/ordem normativa, orquestração única do kernel aprovado, consentimentos explícitos e activity uma vez. Não escrever ciência duplicada nem introduzir retry automático.
- Três arquivos de testes novos correspondentes; novas fixtures apenas no root autorizado, com manifesto/lineage e dados sintéticos ou públicos controlados. Não instalar ferramentas nem alterar dependências por esta preparação.

### 2.1 Ponte de auditoria entre CP2 e CP3 — escopo proposto, ainda não autorizado

Inspeção real em `856bcc5ac377f619febf7fc58643b50506303ef1`: `MaterializationAdapterResult` possui somente `plan`, `output_bytes`, `reparsed`; `reparsed` representa o **derivado**. `MaterializationPlan` tem vetores de decisões, mas não observações completas das ocorrências nem `source_entry_id` original. Este dado não pode ser recuperado do hash da categoria. Reabrir o RAW, extrair CIF por regex no service ou usar o `_entry.id` gerado produziria prova incorreta.

Solução concreta proposta para o carry já preservado: ponto de entrada **aditivo** no adapter que compartilhe um único pipeline privado com a função atual e devolva, por DTOs Python/bytes, o token `_entry.id` original (ou null), observações/ocorrências fonte necessárias e resultado aprovado. Ler esses dados no mesmo DOM já capturado. Preservar assinatura, forma de retorno, hashes, bytes e recusas da função CP2 existente; não expor objeto Gemmi, não duplicar parsing fonte nem reimplementar planner/serializer. Os novos dados não entram nos envelopes de identidade fora dos campos já congelados. Testar equivalência do caminho antigo e novo, um único parsing do RAW e distinção entre entry original e entry gerada. A localização da função privada é escolha de implementação, não alteração de schema.

Isso propõe tocar restritamente `src/molecular/receptor_parsing.py` e `tests/test_receptor_parsing.py`, além dos seis arquivos CP3. São arquivos da allowlist total congelada (§19), mas o recorte original os atribui ao CP2. **Esta preparação não concede essa redistribuição**: a autorização do responsável deve abranger explicitamente essa ponte de integração CP3. Sem ela, parar para decisão; não interpretar a tabela de checkpoints como autorização automática. Nenhum contrato científico é reaberto. `receptor_materialization.py` e seus testes permanecem fora da escrita proposta.

## 3. Captura de fontes e preflight

Ordem: ids → host/engine → captura/vínculos → RAW/DOM/limites → seleção → reconhecimentos → publicação. Preservar a precedência interna conexão/catálogo do CP2, sem chamar inspect/resolve ou recuperar outra inspeção. Imports de storage/registry/service devem funcionar sem Gemmi/RDKit; engine é verificado tardiamente e antes de criar work. Exigir distribuição `molecular-platform` instalada para `application_version`; registrar runtime observado, não SHA de build inventado.

Quatro paths fixos: `inputs/proteins/<id>.yaml`, `scientific/receptor_inspections/<inspection_id>.yaml`, `scientific/receptor_selections/<selection_id>.yaml` e `scientific/receptor_selections/resolved/<selection_id>.yaml`. Capturar **cada arquivo uma vez por operação**, hash/tamanho dos bytes realmente lidos, UTF-8 estrito, newline universal apenas no texto entregue a safe_load, BOM como o loader antigo. Validar com os modelos antigos e comparar ids internos/referências exatamente, inclusive caixa, parser, formatos, checksums e identidade da inspeção. Não usar loader público e depois reabrir para hashear. Não prometer snapshot simultâneo dos quatro arquivos.

RAW contido em `inputs/proteins/<ProteinInput.id>/` a partir de `acquisition.raw_artifact.path`. Validade léxica de ID não substitui elegibilidade Windows. Recusar absoluto/traversal/reparse/nomes reservados/ancestrais trocados e origem não regular. Leitura controlada por handle, identidade e estabilidade antes/depois, sem permitir substituição/escrita cooperante durante captura. RAW tem teto 16 MiB; cada YAML020 16 MiB; novos policy/manifest 1 MiB; receptor/audit/preview 32 MiB, inclusive. Conferir magic/extensão comprimida sem descompressão. Entregar ao adapter os mesmos bytes hasheados; nunca `read_text`/open inseguro como fallback.

Fato verificado: `atomic.create_verified_raw_snapshot` autoriza somente `inputs/ligands/{input_id}`; não serve diretamente para proteína. `atomic_write_text` usa replace e o registry020 faz check seguido de persistência, sem promessa multiprocesso. `publish_staged_directory` isolado não qualifica a garantia CP3. Não modificar esses módulos; helpers novos devem provar o perfil necessário. O helper público de diretório privado pode ser reaproveitado se seus pressupostos forem demonstrados; importar função existente não comprova sozinho a operação completa.

## 4. Serviços e atos do cientista

Implementar os nomes da §17: `preview_receptor_materialization`, `declare_receptor_materialization`, `materialize_receptor_selection`, `load_receptor_materialization_policy`, `load_receptor_materialization_artifact`. Usar schemas/outcomes do anexo, estritos/frozen/extra-forbid, conversão de arrays explicitamente apenas nas fronteiras JSON/YAML. Não retrofit nos DTOs020; não aceitar bytes como str, bool como int ou texto numérico como inteiro. Os erros existentes preservam classe/code/phase e cause; introduzir erros storage/postcommit e detalhes estruturados conforme contrato nos módulos novos, sem mascarar validações por catch genérico.

Preview não publica política/artefato e não fabrica consentimento: X/O completos, hashes, contagens e avisos até teto, sem truncamento. Pode ter temporário próprio e evento operacional. Declare recalcula plano e exige acknowledgements recebidos, plano sempre, X/O apenas quando não vazios (null quando vazios), ator validado e timestamp UTC real. Não preencher reconhecimentos ausentes com hash calculado. Persistir política integral e equivalente uma única vez; reuse conserva timestamp/bytes originais.

Run captura novamente fontes, recalcula plano e compara integralmente à política **antes** de qualquer reuse ou publicação. Mudança de bytes YAML, mesmo semanticamente equivalente, recusa; não atualizar aprovação. Reusar só bundle íntegro e equivalente; corrupção não dispara rebuild/overwrite. `application_version` participa de request/artifact, não de plan/policy. Manifesto não tem checksum de si mesmo nem running/succeeded. Readers show/show-policy validam bundles sem reler RAW, sem reconstruir arquivos ausentes e sem alegar disponibilidade atual das fontes.

## 5. Protocolo de publicação e compensação

Paths científicos exatos da §14: políticas em `scientific/receptor_materialization_policies/<policy_id>/policy.yaml`; artefatos em `scientific/receptor_materializations/<artifact_id>/{manifest.yaml,receptor.cif,audit.json}`; work privado em `scientific/receptor_materialization_work/<uuid>/`; reservas em `scientific/receptor_materialization_locks/policy-<id>.lock` ou `artifact-<id>.lock`. Nenhum nome externo determina destino. Bundle e policy têm lista fechada de arquivos, recusa de extras/links, schemas/hashes/tamanhos/ids/coerência conferidos.

Validar roots/ancestrais/casefold/reparse. Diretórios compartilhados são idempotentes e nunca compensados. Work UUIDv4 exclusivo mais nonce/propriedade; colisão não gera tentativa silenciosa. Reserva por chave com criação exclusiva real (xb), conteúdo kind/key/nonce/identidade ≤4 KiB. Reserva alheia sem resultado íntegro gera BUSY sem esperar, expirar, roubar ou force-unlock; resultado final íntegro pode ser reused sem remover reserva órfã de outro dono.

Preparar no mesmo NTFS, fechar/flush/fsync e conferir bytes/schema/saída antes de rename do diretório para destino ausente, com recusa Windows de substituição. Revalidar identidades de ancestrais/staging. Não `os.replace` de resultado científico. Se outro writer venceu, verificar equivalência/integridade; nunca remover vencedor. Rename incerto exige reconciliação por identidade, `committed=null` enquanto indeterminado, sem supor propriedade pelo nome. Leitores ignoram work/locks e só reconhecem final completo.

Unwind remove somente recursos privados cuja propriedade/identidade continue provada. Nunca RAW, registro020, política preexistente, destino preexistente, reserva alheia ou sharedroot. Falha preserva primário, resíduos relativos e causa; pós-commit nunca desfaz resultado. Não implementar recuperação automática após crash nem prometer durabilidade a falta de energia. Documentar diagnóstico manual T021-163, com suspensão externa de writers e evidência de propriedade; idade não prova abandono e não fornecer comando recursivo genérico.

## 6. Auditoria, falhas e activity

Criar AuditRecord/ManifestRecord/Summary completos exatamente conforme SCHEMAS. `AuditRecord.source_entry_id` recebe o token fonte, nunca `tbmp_<plan_key>` inventado como origem; ocorrência/altloc/ordem/modelos/decisões/conexões e hashes permanecem fiéis aos mesmos bytes RAW. JSON UTF-8 sem floats, chaves ordenadas/compacto e LF final; YAML safe_dump de primitivas validadas, sort_keys=true e Unicode preservado. Payloads já serializados gravados em bytes, sem tradução de newline Windows.

Activity uma vez por operação do service, via `activity.record_activity` e dataclass nova com campos fixos/validados. Não copiar o best-effort silencioso do service020: falha de log pós-commit é `MaterializationPostCommitError/LOG_AFTER_COMMIT`, committed=true; resultado fica. Falha secundária em operação já falha não substitui primário. Cleanup sem primário: IO_ERROR/cleanup antes de commit; CLEANUP_AFTER_COMMIT depois dele. Sem registro universal de execution_attempts.

KeyboardInterrupt e SystemExit separados, mesma instância/código, em todas as dez fases dos cenários112/113 e no unwind/log/cleanup. BaseException somente unwind privado com repropagação incondicional; não handler científico genérico. Código CLI/exit/banner será CP4; CP3 deve devolver estado tipado suficiente ao futuro exit1, sem implementar CLI agora. Paths absolutos, texto CIF arbitrário e traceback não são serializados em mensagens públicas/auditoria/activity; causas nativas ficam somente em memória.

## 7. Testes e qualificação

`evidence/CP3_SCENARIO_SCOPE.csv` contém os **31 cenários exatos**, copiados do anexo imutável (não 31 funções obrigatórias). Entregar matriz cenário → node IDs → asserções/produção → plataforma → resultado/limite. Contar funções, parametrizações e itens; demonstrar delta contra856bcc5 e nenhum teste removido/afrouxado. Fixtures020/RAW com checksums reais, monkeypatch no namespace chamado, falha injetada só na fronteira pertinente. Sem pytest.raises(Exception), mocks de sucesso científico ou snapshots/diff de attempts.

Gate indispensável: **Windows 11 x64, NTFS local em disco fixo**, Gemmi0.7.5 real. Dois processos reais para mesma chave e chaves diferentes, leitor durante publicação, concorrência/vencedor intacto, rename para destino existente, falhas antes/depois do commit, processo morto antes do commit, limites e ancestral substituído. Testar reparse points quando tecnicamente disponível e declarar privilégios/indisponibilidade; skip não vira prova. Não falsear Windows/NTFS por monkeypatch como comprovação da qualificação. Testes Linux podem provar lógica/fail-closed; Windows não executado mantém gate pendente, sem retrofit de suporte POSIX/nuvem.

Comandos de referência após autorização e dentro do ambiente identificado:

```text
python -m pytest tests/test_receptor_materialization_storage.py tests/test_receptor_materialization_registry.py tests/test_receptor_materialization_service.py -q
python -m pytest tests/test_receptor_materialization.py tests/test_receptor_parsing.py tests/test_receptor_materialization_storage.py tests/test_receptor_materialization_registry.py tests/test_receptor_materialization_service.py -q
python -m pytest tests/test_receptor_inspection.py tests/test_receptor_selection.py tests/test_receptor_resolution.py tests/test_receptor_registry.py tests/test_receptor_service.py -q
python -m pytest -q
git diff --check
```

Confirmar nomes de arquivos existentes antes de rodar e reportar comando real, dependências, OS/volume, logs e IDs de skips/falhas. Demonstrar regressão017/018/019/020 e imports/help sem opcionais; CLI nova continua CP4. Não exigir suíte verde em host não suportado nem chamar falhas ambientais de aprovação; separar baseline/head no mesmo ambiente quando necessário. Fixtures depositadas permanecem byte-idênticas; distinguir whitespace científico do problema novo em código/documentação. Não instalar globalmente nem executar sonda desconhecida por esta tarefa de preparação.

## 8. Allowlist proposta e saídas

Seis arquivos principais novos:

- `src/molecular/receptor_materialization_storage.py`
- `src/molecular/receptor_materialization_registry.py`
- `src/molecular/receptor_materialization_service.py`
- `tests/test_receptor_materialization_storage.py`
- `tests/test_receptor_materialization_registry.py`
- `tests/test_receptor_materialization_service.py`

Ponte aditiva restrita, dependente de autorização explícita como descrito em2.1:

- `src/molecular/receptor_parsing.py`
- `tests/test_receptor_parsing.py`

Fixtures novas de I/O somente `tests/fixtures/receptor_materialization/`; as 19 fixtures/manifestos do CP2 não podem ser reescritas. Proibidos: atomic.py/activity.py/registry.py/receptor_registry.py/modelos020, pyproject.toml, CLI/test_cli, módulos ligante/tautômero, módulo/testesCP1 e qualquer caminho fora desta lista. Se surgir necessidade diferente, parar e registrar antes de editar. A allowlist total normativa continua inalterada, e a ponte não muda comportamento020/CP2.

Após autorização futura, relatório do implementador em `increments/021/51-checkpoint3-implementation/CLAUDE_INCREMENT_021_CHECKPOINT3_IMPLEMENTATION_REPORT.md`, evidências próprias em `.../evidence/claude-*`, branch própria `claude/021-cp3-implementation-<data>` criada do despacho autorizado. Não publicar relatório nesta fase. Relatório identifica tarefa/commit normativo/baseline/parent/finalSHA, allowlist do delta e acumulada, hashes de todos os arquivos alterados, matriz31casos, resultados Linux e Windows separados, limites, resíduos e decisões pendentes. Manifesto exclui seu próprio hash; logs sem segredos/caminhos pessoais desnecessários. O implementador não altera STATUS nem tarefas centrais.

## 9. Conclusão do futuro trabalho

Entrega não aprova CP3: recebimento do arquiteto → revisão independente separada → reconciliação/fechamento → decisão do responsável. Ausência de evidência Windows requerida impede afirmar o gate concluído. Não despachar automaticamente revisor nem autorizar CP4. Não reabrir achados fechados por preferência; registrar apenas falha contratual/regressão concreta.

Preparação atual: leitura/identidades/cenários e desenho documental; nenhum pytest/Gemmi/Windows executado pelo arquiteto nesta preparação. Evidência histórica CP2 permanece atribuída a seu executor. Contrato congelado e main preservados; 020-A STAND-BY.

CHECKPOINT2 APPROVED: YES
CHECKPOINT3 TASK PREPARED: YES
CHECKPOINT3 IMPLEMENTATION AUTHORIZED: NO
CHECKPOINT4 IMPLEMENTATION AUTHORIZED: NO
FINAL SPECIFICATION FROZEN: YES
CODE REPOSITORY MODIFIED: NO
AUTOMATED DISPATCH: NO
