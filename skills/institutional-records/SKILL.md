---
name: institutional-records
description: "Aplica identificação, classificação, emissão, persistência e versionamento de Registros Institucionais com fontes vigentes, emissor habilitado e reserva exclusiva. Usar ao formalizar decisão, emitir delegação, registrar ocorrência, catalogar entrega institucional ou atualizar um registro existente. Preservar minutas quando fontes, autoridade ou reserva não puderem ser confirmadas. Não acionar para conversa informal, explicação, tradução ou tarefa sem necessidade de registro institucional."
---

# Registros Institucionais

**Versão técnica:** 0.1.0. **Estado:** aprovada institucionalmente em 07/12/2026.
A aprovação da Skill não habilita emissão definitiva em produção nem comprova instalação nativa.
Aplicar as regras normativas vigentes às operações documentais autorizadas. Preservar autoridade, identidade permanente, histórico e rastreabilidade.

## Fontes e preparação

1. Identificar a demanda e decidir se exige registro persistente. Aproveitar o registro existente quando a atividade apenas o atualiza. Evitar documentos administrativos sem finalidade.
2. Localizar ECOSYSTEM.md pelo ponto de entrada institucional disponibilizado no ambiente e PROJECT.md do projeto. Consultar por essas referências o Dicionário de Conceitos Institucionais, o Protocolo de Identificação e Nomenclatura e o catálogo central. Não adivinhar endereços nem criar esses componentes.
3. Conferir versão, estado vigente, autoridade, acesso e permissões das fontes. Usar o dicionário para conceitos, o protocolo para regras e as bibliotecas operacionais para códigos e habilitações. Consultar apenas o necessário, reutilizando fontes conferidas na operação enquanto não houver indicação de mudança.
4. Ler [fontes e integração](references/fontes-e-integracao.md) no primeiro uso ou quando houver conflito normativo. A minuta v0.6 é referência de desenvolvimento com decisões parciais aprovadas. Não apresentar suas propostas futuras como normas implantadas.
5. Se uma fonte material estiver ausente, contraditória ou sem vigência confirmada, limitar o resultado a análise ou minuta claramente identificada e indicar a dependência afetada. Não escolher silenciosamente a fonte mais recente.

## Projeto, emissor e classificação

6. Confirmar o Projeto Institucional e seu código no cadastro autorizado. Biblioteca de códigos aprovada, existência de pasta e Projeto de interface não comprovam instituição, propósito ou permissão de escrita.
7. Consultar o vínculo canônico de agentes no cadastro do próprio Projeto para confirmar identidade do emissor, habilitação, domínio/especialidade, Superior direto e decisão autorizadora. PROJECT.md referencia esse vínculo. Preservar código na sucessão e registrar origem da emissão por conversa ou execução, quando disponível.
8. Aplicar as convenções aprovadas de GD + domínio e EXT/CODE + especialidade, em bloco único. Especialidade é obrigatória se houver múltiplos executores da categoria no projeto e recomendada desde a instituição. Resolver colisões pela autoridade competente. Não criar códigos, vínculos, funções, permissões nem cadastro independente de emissores.
9. Classificar pela finalidade do documento usando a biblioteca vigente. ERRO corresponde a falha constatada ou ocorrência operacional. Propor expansão à autoridade competente quando faltar um tipo adequado, sem oficializar novos códigos.
10. Missão Avulsa pode produzir trabalho transitório. Para persistência institucional, exigir vínculo autorizado a projeto existente ou instituição competente de projeto. Não atribuir AVL nem persistir autonomamente por ser uma missão avulsa.

## Novo registro ou nova versão

11. Buscar registro existente por propósito, projeto, emissor, tipo e referências históricas. Uma alteração no mesmo propósito preserva a identidade. Novo propósito independente exige novo registro. Resolver duplicidade ou ambiguidade material antes de escrever.
12. Aplicar a identificação em seis elementos: PROJETO — EMISSOR — TIPO — NÚMERO — VERSÃO — DESCRIÇÃO. Os quatro primeiros formam a identidade permanente. Exibir no formato compacto `PROJETO-EMISSOR-TIPO-001 vX.Y — Descrição`.
13. Consultar o catálogo para a sequência independente de Projeto + Emissor + Tipo. Iniciar em 001, manter pelo menos três dígitos e permitir 1000 e seguintes. Não contar arquivos nem reutilizar número cancelado, abandonado ou descontinuado.
14. Aplicar v0.1 à primeira minuta, v0.2 às evoluções, v1.0 à primeira versão oficial, v1.1/v1.2 às alterações pontuais e v2.0 à mudança estrutural. Separar versão, estado, revisão, tentativa e etapa. A versão vigente permanece até promoção pela autoridade aplicável, mesmo quando há candidata mais nova.
15. Preservar identificadores históricos e registrar equivalências autorizadas sem renomeação por inferência. ECOSYSTEM.md e PROJECT.md conservam seus nomes fixos e levam identificação, versão e data nos metadados internos.
16. Para conferir uma identificação já definida, usar opcionalmente `python scripts/identificacao.py PROJETO EMISSOR TIPO NUMERO VERSAO "Descrição"`. O script apenas formata e valida sintaxe; habilitação, reserva, aprovação e emissão dependem das verificações acima.

## Reserva, persistência e confirmação

17. Antes da primeira emissão definitiva, obter uma reserva exclusiva confirmada para o emissor habilitado, usando mecanismo autorizado. Ler [contrato operacional](references/contrato-operacional.md) ao integrar ou avaliar esse mecanismo.
18. Usar uma chave estável de idempotência para a mesma intenção de emissão. Conferir comprovante, escopo, identificador e situação da reserva. Em timeout ou resposta incerta, consultar a operação pela mesma chave antes de repetir. A simples leitura seguida de escrita em planilha não comprova exclusividade concorrente.
19. Na atualização, conferir identidade existente, versão vigente, autorização e revisão da fonte. Proteger a atualização contra concorrência com capacidade de escrita condicional ou serialização equivalente verificada. Não sobrescrever edição concorrente.
20. Se não houver reserva confirmada, preparar apenas minuta sem número definitivo presumido. Uma minuta pode manter o ID de registro existente comprovado, com versão candidata e estado distintos. Salvar minuta persistente somente com destino e autorização aplicáveis.
21. Com os requisitos confirmados, persistir o documento no local autorizado, preservar as versões oficiais anteriores e completar o catálogo com ID, versão, descrição, projeto, emissor, tipo, estado, data, origem, responsável atual, missão pertinente, link canônico e ID histórico quando aplicável. Preservar metadados existentes.
22. Reabrir ou reler documento e entrada do catálogo. Conferir conteúdo, identificação, versão/estado, destino, link e correspondência entre reserva e cadastro. Promoção a vigente exige autoridade específica, além da reserva administrativa.
23. Se o documento for salvo e o cadastro falhar, registrar o link e a operação pendente no local autorizado disponível, sem declarar conclusão. Consultar e reconciliar a mesma operação na retomada. Se só a reserva existir, manter a reserva incompleta conforme o mecanismo, sem liberar/reutilizar número por iniciativa própria. Não apagar documentos ou histórico como compensação automática.
24. Retornar de forma breve o resultado real: minuta ou registro confirmado, identificação quando comprovada, versão/estado, link verificado e eventual pendência. Nunca afirmar emissão ou persistência sem readback.

## Limites, composição e portabilidade

Respeitar a governança vigente do projeto e a autoridade do Operador. Não conceder permissões, instituir agentes, ampliar mandato, aprovar conteúdo, migrar registros, implantar catálogo/BMS ou criar automações por ativar esta Skill. Permissões administrativas e acesso técnico devem ser verificados separadamente.

Com `agentic-workflow-governance`, preservar autoridade, escopo, fontes e critérios de parada. Com `delegation-context-skill`, manter o conteúdo e os blocos vigentes da delegação. Com `nivel-de-criticidade`, aplicar rigor sem promover estado ou autoridade. Consultar as versões aplicáveis apenas quando a operação exigir.

O núcleo depende de capacidades: ler fontes, consultar vínculos, reservar exclusivamente, armazenar com controle de concorrência, atualizar catálogo e verificar. Mapear ao ambiente autorizado. No ecossistema atual, o destino operacional previsto é Drive com catálogo em planilha; GitHub mantém a fonte técnica da Skill. Outros ambientes podem fornecer capacidades equivalentes sem mudar as garantias. Não assumir conectores, endpoints ou instalações nativas.

Na ausência das capacidades de emissão, executar o modo de minuta. Distinguir candidatação técnica, validação em laboratório, instalação nativa e habilitação institucional de produção.
