# Ajustes após revisão independente — Processo de criação de Skills

**Data:** 07/12/2026, America/Fortaleza. **Versão do relatório:** 0.1. **Estado:** correções técnicas validadas no branch candidato; sem promoção institucional.

## Origem e autorização

O [parecer de Julian](https://drive.google.com/file/d/1uFOpqyoJE5qYw8aV9MQsNRDr5z36zPmr/view) aprovou com ajustes o processo para criar e testar candidatas. Após a avaliação do Gestor, o Operador determinou: “Então realize os ajustes!”. Base da revisão: [21f41f7388516fddfd320b3cd1fb8305d181a704](https://github.com/Jadsonjg/ecosystem-agent-skills/commit/21f41f7388516fddfd320b3cd1fb8305d181a704). A implementação permanece no branch `candidate-institutional-records-0.1.0`.

## Correções e critérios de fechamento

| Achado | Correção | Evidência / alcance |
| --- | --- | --- |
| Link podia apontar para outra Skill sob a mesma referência | `skill_id` explícito nos quatro JSONs; helper compartilhado entre gerador e validador exige URL exata dessa identidade; catálogo verifica identificador, nome e versão | Controle negativo de outra pasta na mesma ref rejeitado por ambos; configurações corretas aprovadas |
| Asset legado podia desaparecer de interface dependente | Campo exigido quando `native_status = installed_verified` ou quando o YAML da interface referencia `assets/icon.svg`; se presente, caminho e existência sempre conferidos | Dois controles negativos rejeitados; candidata não instalada e sem dependência aprovada |
| Avisos contraditórios sobre o primeiro ensaio | Seção única registra criação real em candidata/laboratório, com commit fixo e estados ainda não comprovados separados | Texto corrigido neste branch; atualização da documentação da main depende da integração; confirmação de alcance pela Coordenação pendente |
| Falta de vínculo entre XML e PDF recuperado | Revalidação do binário exato do Drive; SHA-256 do PDF e XML registrados juntos; pipeline passa a gerar manifestos com hashes | [Evidência estruturada](revalidation/evidence.json) e [XML do arquivo do Drive](revalidation/drive-ua1.xml) |
| Ensaio portátil não reproduzível só pelo repositório | Versionados scripts sanitizados e gerador integral das fontes fictícias iniciais, com comandos relativos e destino isolado | [Laboratório reproduzível](portability-lab/README.md), executado em pasta nova; uma minuta e uma entrada, repetição em processo separado sem alteração de hashes |

## Verificações realizadas

- Suíte de regressão: 16 testes aprovados, incluindo cinco novos testes pós-revisão. Regressão XMP: 1 teste aprovado separadamente. Catálogo com quatro entradas válido.
- Pipeline `prepare` executado para os quatro guias. `check` posterior: quatro identidades válidas, zero arquivos a atualizar.
- veraPDF 1.30.4, perfil explícito `ua1`: quatro guias regenerados aprovados, 106 regras por PDF, zero regras reprovadas. O PDF candidato já publicado no Drive foi revalidado separadamente: aprovado nas mesmas 106 regras. XMLs integrais na pasta [revalidation](revalidation/).
- Comparação entre geração anterior e corrigida: todas as páginas dos quatro guias idênticas em pixels a 144 dpi; textos e links iguais. Comparação do guia candidato regenerado com o arquivo do Drive também idêntica em pixels. Não houve mudança de conteúdo, paginação ou identidade visual.
- PDF do Drive: 77.085 bytes, SHA-256 `914b9aaebfb622131841b5f8faf4eab1673f75f4b1d502eb06c19802490351f8`. Sua aprovação agora está ligada ao XML dessa revalidação. Não se atribui retroativamente esse vínculo ao XML antigo.
- O novo laboratório manteve uma entrada, um documento, estado minuta e vigente nulo; repetição no segundo processo preservou os hashes de ambos. Reserva continua simulada/preconfirmada e execução serial.
- Pacotes funcionais das quatro Skills e catálogo preservados em relação ao commit revisado; versões funcionais, estados candidate/pilot/approved e padrão PDF v1.2.0 inalterados.

Comandos de regressão e suas saídas estão em [checks.txt](revalidation/checks.txt). Os manifestos emitidos pelo pipeline ligam os hashes do PDF/configuração/XML. Bytes dos PDFs regenerados podem variar entre execuções; a equivalência visual não implica identidade binária.

## Reprodução e operação futura

Da raiz do repositório, instale as dependências declaradas em `docs/guias-visuais/requirements.txt`; PyYAML 6.0.3 foi acrescentado para ler a dependência real do YAML de interface. Use:

```bash
python -m unittest discover -s tests -p 'test_*.py' -v
python tests/validate_catalog.py
python docs/guias-visuais/test_metadados.py
python scripts/identidade.py prepare --output <pasta-de-previas>
python scripts/identidade.py check
```

O `verapdf` deve estar disponível no PATH para a validação externa do `prepare`. Sua ausência é registrada como pendência. Para reproduzir a persistência local, siga [portability-lab/README.md](portability-lab/README.md). Use os manifestos apenas com os arquivos cujos hashes coincidam; na publicação, recupere e confira o binário do destino.

## Preservações e pendências

A main, os PDFs publicados e as instalações nativas não foram alterados. O guia do Drive pôde ser preservado porque seu próprio binário foi validado. As correções não concedem aceite institucional à candidata nem ao ícone. A documentação oficial da main ainda precisa receber a seção atualizada quando a integração for autorizada. O parecer original permanece preservado; esta execução não se apresenta como nova revisão independente.

Continuam pendentes fontes normativas definitivas, vínculos habilitados, adaptador real de reserva/persistência, concorrência e recuperação de escritas parciais, compatibilidade institucional com a arquitetura 2.1 e aceite competente para implantação. Nenhum desses componentes foi implementado ou testado em produção nesta rodada. Aprovação no veraPDF não equivale a certificação formal nem a teste humano com leitor de tela. Propagação conversacional não foi testada.

**Resultado:** ajustes técnicos recomendados implementados e validados no branch candidato. Processo disponível para continuar criando/testando candidatas. Promoção à main e aceite da candidata permanecem decisões separadas.
