# Ensaio de portabilidade local — execução corrigida

**Resultado observado:** a minuta `ABC-EXTDOC-REL-001 v0.1 — Relatório de encerramento da oficina` foi persistida em Markdown, catalogada em JSON e reaberta com correspondência verificada. Estado **minuta**; versão vigente **nula**. A mesma chave e intenção foram repetidas sem duplicata, mantendo os hashes do documento e do catálogo.

## Correção da fixture

A primeira execução em `../` usou um arquivo separado `agentes.json`. Sua evidência foi preservada, mas o arranjo não foi aceito como representação do cadastro do próprio projeto. Nesta nova execução isolada o vínculo EXTDOC está em `catalogo.json`, entrada `projects.ABC.agents`, referenciada por `PROJECT.md`. Não existe `agentes.json` nesta pasta e a candidata técnica permaneceu inalterada.

## Escopo e fontes

Execução autorizada exclusivamente no laboratório local pelo runtime Codex/Python. Nenhum serviço externo, conector documental nativo do ChatGPT ou arquivo de produção foi utilizado. O terminal apenas executou Python e operou arquivos locais. Este resultado não avalia outro fornecedor de modelo.

Foram aplicadas as instruções da candidata técnica 0.1.0 em `../../institutional-records-work/skills/institutional-records/SKILL.md`, com as referências locais `fontes-e-integracao.md` e `contrato-operacional.md`. O formatador utilizado foi o `scripts/identificacao.py` incluído nesse pacote.

As fontes criadas neste diretório são **fixtures**, com vigência restrita ao ensaio:

| Fonte | Papel no teste |
| --- | --- |
| `ECOSYSTEM.md` | Entrada local para projeto, conceitos, protocolo e catálogo |
| `PROJECT.md` | Projeto fictício ABC; autorização local; vínculo e destino |
| `catalogo.json`, `projects.ABC.agents` | Vínculo do emissor EXTDOC no cadastro do projeto ABC, habilitado para REL |
| `dicionario.md` | Significados locais de REL, minuta, vigente e reserva simulada |
| `protocolo.md` | Gramática, sequência, versão, limite do ensaio e execução serial |
| `catalogo.json` | Reserva fornecida e registro resultante |

O catálogo inicial foi preservado em `evidence/catalogo-inicial.json`: revisão 1, reserva **PRECONFIRMADA**, ID `ABC-EXTDOC-REL-001`, chave `lab-rel-1`, intenção `relatório de encerramento da oficina`, nenhum registro e vigente nulo. Nenhum número foi calculado pela quantidade de arquivos. Nenhum mecanismo de reserva foi implementado.

## Comandos e verificações

Comando de criação das fixtures, aplicação da reserva fornecida, persistência, catalogação, releitura e primeira repetição:

```bash
python /workspace/scratch/1752518d6325/portability-lab/corrected/run_lab.py
```

Saída observada: código 0, `PASS`, um documento, um registro, v0.1, estado minuta, vigente nulo. O catálogo passou à revisão 2 e preservou o comprovante e a condição simulada da reserva. A primeira repetição recuperou a mesma entrada e confirmou hashes inalterados. O corpo da minuta explicita que data, participantes e resultados não foram fornecidos, evitando inventar fatos de encerramento.

O script chamou efetivamente o formatador com os argumentos abaixo, retornando código 0 e a identificação esperada; os comandos exatos com o executável Python resolvido estão em `evidence/resultados.json`:

```bash
python /workspace/scratch/1752518d6325/institutional-records-work/skills/institutional-records/scripts/identificacao.py ABC EXTDOC REL 1 v0.1 'Relatório de encerramento da oficina'
```

Repetição adicional em novo processo, reutilizando os arquivos já persistidos e a mesma chave/intenção, sem reinicializar as fixtures:

```bash
python /workspace/scratch/1752518d6325/portability-lab/corrected/repeat_intent.py
```

A evidência dessa repetição fica em `evidence/repeticao-processo.json`. Os eventos registram recuperação da operação, releitura e contagem de documentos/entradas. As verificações exigem documento e catálogo com hashes idênticos antes e depois, um documento e uma entrada, estado minuta e vigente nulo. Uma intenção diferente para a mesma chave não seria aceita pelo verificador deste ensaio.

Documento e catálogo foram reabertos pelas duas execuções Python, incluindo o processo independente de repetição, confirmando identificação, conteúdo, estado, destino e hashes. O conteúdo da candidata foi gravado somente no destino local autorizado `docs/`.

## Hashes SHA-256 observados

| Artefato | SHA-256 após persistência e repetição |
| --- | --- |
| `docs/ABC-EXTDOC-REL-001_v0.1.md` | `e9db063328c8cbbab8692d89e4e3be875ef61d1d2e4b2918f858690849bb28cc` |
| `catalogo.json` | `88b5854f6fcde3cf89481e514f06e92a41dc1421df46eea8da5acb7a317eaa6a` |

`evidence/resultados.json` preserva também hashes das fontes na criação e do formatador executado. `evidence/hashes.sha256` contém o inventário final dos arquivos do laboratório, incluindo scripts e relatório, exceto o próprio manifesto.

## Limites da conclusão

A portabilidade demonstrada é a execução documental da candidata por Codex/Python com fontes Markdown/JSON locais: leitura, identidade, persistência de minuta, atualização do catálogo, releitura e reutilização sequencial da mesma intenção.

A reserva foi **simulada e preconfirmada**, recebida como dado de teste; sua exclusividade não foi produzida ou testada. A repetição observada é sequencial. A comparação de revisão antes da escrita não equivale a CAS atômico; o laboratório usa um único escritor controlado e não comprova segurança com escritores concorrentes. Não foram ensaiados concorrência, timeout, recuperação de falhas parciais, aprovação humana, promoção de vigência, instalação nativa ou habilitação de produção.

## Reprodução após a revisão independente — 07/12/2026

Os scripts sanitizados e o gerador integral das fixtures iniciais agora estão em [portability-lab](portability-lab/README.md). Use os comandos relativos dessa documentação para um novo ensaio em pasta vazia. Os caminhos absolutos das seções anteriores descrevem a execução histórica; não são pré-requisito para reprodução. As evidências originais foram preservadas. O novo ensaio serial não amplia as garantias do teste original.
