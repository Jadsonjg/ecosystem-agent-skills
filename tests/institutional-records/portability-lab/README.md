# Reprodução do ensaio documental serial

Da raiz do repositório, com Python 3 e uma pasta nova, exclusiva de laboratório:

```bash
export SKILLS_LAB_OUTPUT="$(mktemp -d)"
python tests/institutional-records/portability-lab/run_lab.py
python tests/institutional-records/portability-lab/repeat_intent.py
```

O primeiro comando gera todas as fontes fictícias, o catálogo inicial, a minuta e os rastros. O segundo processo repete a mesma intenção e exige hashes preservados. A fixture inicial é conservada em `evidence/catalogo-inicial.json` na pasta escolhida. O script recusa reinicializar um catálogo existente. Não use `python -O`, pois as verificações do ensaio usam assertivas.

A reserva é simulada/preconfirmada. Um único escritor executa serialmente. Não é um adaptador de produção, serviço de reserva, teste de concorrência ou teste independente de outro fornecedor. As fontes fictícias têm vigência exclusiva no ensaio. Não cria outra Skill nem identidade institucional. Resultados históricos permanecem nos arquivos de portabilidade da pasta superior; novas datas/caminhos podem alterar os hashes do catálogo entre execuções distintas. A invariância exigida ocorre nas repetições do mesmo ensaio.
