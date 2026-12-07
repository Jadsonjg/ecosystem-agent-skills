# Interface mínima proposta para emissão

Este contrato define garantias para um futuro adaptador. Não implementa um serviço, não prescreve banco de dados e não declara a planilha concorrencialmente segura. A Coordenação competente definirá a tecnologia e autorizará implantação.

## Operações necessárias

| Operação semântica | Entrada mínima | Confirmação necessária |
| --- | --- | --- |
| Consultar fontes e vínculo | Projeto, emissor, contexto | Fontes/revisões, habilitação, domínio, destino permitido e referência autorizadora. |
| Reservar novo registro | Projeto + Emissor + Tipo, chave de idempotência, intenção | ID exclusivo, comprovante de reserva, mesma chave e escopo, situação inequívoca. |
| Consultar operação | Chave ou comprovante | Reserva atribuída, documento/catalogação existentes ou pendência verificável. |
| Persistir documento | Reserva/ID existente, versão, conteúdo, destino, revisão esperada | Link/ID persistente e revisão confirmados por releitura. |
| Completar catálogo | ID, versão/estado, metadados, link, revisão esperada | Entrada única da operação e versão vigente preservada/promovida conforme autorização. |

Nomes semânticos não são nomes de ferramentas disponíveis. O adaptador deve declarar como oferece cada capacidade e quais falhas podem ocorrer.

## Concorrência e repetição

A reserva deve ser indivisível na implementação efetiva para a chave Projeto + Emissor + Tipo. O mecanismo deve impedir que duas solicitações diferentes confirmem o mesmo ID. Mesma chave com mesma intenção retorna a operação original. Mesma chave com intenção diferente deve ser rejeitada como conflito. O escopo da chave deve ser explícito.

A chave de idempotência deve sobreviver à retomada na fonte operacional autorizada. Sem acesso a ela ou sem garantia da implementação, não presumir exclusividade nem refazer a emissão com uma nova chave. Após timeout, consultar antes de repetir.

Atualizações de documento e catálogo precisam de comparação da revisão esperada ou serialização equivalente. Ler e escrever isoladamente não garante esse requisito. Detectar duplicidade existente antes da persistência; diante de conflito, reconciliar as fontes sem apagar histórico.

## Reservas incompletas e falhas parciais

- Apenas reserva confirmada: retomar pela mesma chave. Não declarar emissão.
- Documento salvo, catálogo incompleto: guardar referência verificável, comunicar pendência e completar o mesmo cadastro após reconciliação.
- Timeout após escrita: reler antes de criar novo documento.
- Registro cancelado ou abandonado: preservar número e trilha. A política de abandono/expiração cabe à implantação autorizada e não deve reciclar número atribuído.
- Fonte, habilitação ou reserva indisponível: minuta sem novo número presumido. Respeitar também a autorização para persistir minutas.
- Falha ao preservar versão anterior: interromper a substituição afetada.

## Metadados e conclusão

Identidade permanente, versão e estado são campos distintos. Registrar origem da emissão e responsável atual separadamente para manter autoria na sucessão. Campos não pertinentes permanecem ausentes, sem dados inventados. Confirmar conclusão apenas após readback consistente do documento e do catálogo. Não tratar reserva, checksum ou sucesso de API como aprovação humana.
