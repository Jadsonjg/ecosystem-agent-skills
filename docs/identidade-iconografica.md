# Identidade iconográfica das Skills

**Estado** · Padrão oficial desde 12/11/2026. As três identidades estão aprovadas. A versão funcional de cada Skill e o padrão PDF v1.2.0 são independentes do estado da identidade.

## Entrada do fluxo

Na etapa 4 da criação autorizada, prepare a especificação canônica, a entrada usual em `skills.json` e o JSON do guia em `docs/guias-visuais/conteudo/<id>.json`. Leia a finalidade e os limites da Skill. Proponha um conceito que permita reconhecê-la sem sua cor e desenhe uma vez o mestre em `skills/<id>/assets/identity/icone.svg`. Em revisão funcional, conserve o mestre quando o conceito permanecer adequado.

Use SVG autocontido com `viewBox="0 0 24 24"`, largura e altura 24, título descritivo e um path sem preenchimento. O traço é 1,6, com terminações e cantos arredondados. Use a cor já registrada no guia, preserve margem interna e revise a leitura a 16 e 24 px. Reutilize a estrutura de um mestre existente. Para fundo escuro use branco, para fundo claro use a cor institucional e para contexto neutro use a variante monocromática.

Instale as dependências fixadas em `docs/guias-visuais/requirements.txt`, use as fontes do padrão vigente e disponibilize o veraPDF quando houver revisão de publicação. Da raiz, execute:

```sh
python3 scripts/identidade.py prepare <id> --output <pasta-de-previas>
python3 scripts/identidade.py check
python3 tests/validate_catalog.py
python3 -m unittest discover -s tests -p test_identidade.py
```

`prepare` sincroniza variantes SVG, PNG transparente de 512 px, SHA-256 do mestre e do PNG, catálogo visual e trechos marcados de README. Gera os guias e executa o validador interno. Se encontrar veraPDF, executa `ua1`, registra o XML e reprova resultado sem conformidade automatizada. Se estiver indisponível, registra a pendência. `build` atualiza os arquivos de identidade sem gerar guias. `check` somente verifica. Sem IDs, o comando atua sobre todas as entradas. As decisões criativas ficam com o agente encarregado da criação. As tarefas determinísticas passam pelo script.

As prévias são geradas com o ícone piloto. O modo normal do gerador consulta o catálogo e exibe automaticamente identidades aprovadas. O símbolo fica no primeiro cabeçalho, como artefato vetorial decorativo, com o nome em texto. Os PDFs de avaliação devem ficar fora da pasta oficial do Drive.

## Publicação e continuidade

Use uma cópia de trabalho isolada por alteração. Faça commit de mestre, derivados, catálogo e documentação juntos e publique somente no branch autorizado, com atualização que falhe se a referência remota tiver avançado. Em caso de conflito, releia o catálogo remoto, reconcilie alterações e execute `check` novamente. Arquivos locais são trocados individualmente de forma atômica. Se houver interrupção, repita `prepare` na mesma cópia de trabalho antes de qualquer publicação.

Para oficializar, obtenha a decisão do Operador sobre os conceitos, confira a prancha em tamanho reduzido, valide os três guias incluindo o perfil automatizado PDF/UA-1 e revise a diferença do commit. Registre explicitamente `approved` apenas nas identidades autorizadas, execute as verificações novamente e publique nos destinos autorizados. Mudanças posteriores em identidade aprovada são detectadas pelo pipeline e exigem revisão explícita. Os assets legados de interface ficam fora dessa troca. Instalações nativas seguem seu próprio fluxo.

## Recuperação em conversas

Consulte exclusivamente o catálogo oficial na branch `main`. Fixe o SHA da revisão consultada antes de resolver os assets. O par commit e caminho em `icon_png` determina a URL estável, e `asset_sha256` identifica o PNG. Para resolver automaticamente a partir do catálogo da mesma revisão:

```sh
python3 scripts/identidade.py resolve --commit <sha-completo>
python3 scripts/identidade.py verify-remote --commit <sha-completo>
```

Na convenção institucional, use apenas os estados aprovados e a mesma revisão do catálogo. Recupere por HTTPS, confira o tipo de conteúdo e a assinatura do arquivo e, quando possível, compare SHA-256. Em superfícies com renderização de arquivos, use o PNG recuperado. Em fundo escuro com SVG disponível, prefira a variante negativa. Quando só houver suporte a PNG, confira o contraste na superfície usada. Se o ambiente não puder carregar ou exibir o asset, use o nome textual.

> Ao apresentar nominalmente uma Skill do ecossistema, consulte o catálogo oficial na branch main de Jadsonjg/ecosystem-agent-skills. Recupere somente o PNG aprovado na mesma revisão. Exiba o ícone recuperado junto ao nome textual quando a interface oferecer suporte. Use a variante adequada ao fundo. Quando faltar acesso, aprovação ou suporte, use somente o nome. Preserve código, comandos, URLs, identificadores e dados estruturados. Não use emojis, símbolos genéricos ou links isolados como substitutos.

A mesma instrução pode ser incorporada à inicialização de agentes, instruções de projetos aderentes ou personalização autorizada. Forneça acesso ao catálogo por meio disponível na superfície. Nenhum desses mecanismos garante a renderização. Metadados nativos de interface são independentes do corpo da resposta.

## Estado do primeiro ensaio real

**PRIMEIRO ENSAIO DE CRIAÇÃO REALIZADO EM CANDIDATA/LABORATÓRIO.** A Skill `institutional-records` 0.1.0 percorreu especificação, exportação, catálogo, identidade, documentação, guia e validações no [commit de referência](https://github.com/Jadsonjg/ecosystem-agent-skills/commit/21f41f7388516fddfd320b3cd1fb8305d181a704). A revisão independente e as correções estão registradas em [ajustes pós-revisão](../tests/institutional-records/ajustes-pos-revisao.md).

Em 07/12/2026, o Operador aprovou a oficialização institucional da Skill e de sua identidade, encaminhada pela Coordenação Geral. A publicação integra as correções da revisão e está registrada em [oficialização 0.1.0](../tests/institutional-records/oficializacao-0.1.0.md). Instalação nativa, distribuição conversacional comprovada e emissão em produção permanecem estados separados e não executados. Fontes, catálogo, vínculos e reserva dependem de implantação competente.

A evidência está em [relatório da candidata](../tests/institutional-records/0.1.0.md). O ensaio documental reproduzível usa reserva simulada/preconfirmada e execução serial; não comprova exclusividade concorrente. Para propagação conversacional, teste uma conversa independente que receba a convenção pela configuração e pergunte sobre a Skill sem fornecer arquivo ou URL. Registre separadamente identificação, localização, download, exibição observada e integridade do arquivo.
