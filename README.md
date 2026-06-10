# AgroSat - Differentiated Problem Solving

## Proposta matemática

A modelagem usa funções aplicadas ao AgroSat:

- `N(lux) = 1 - e^(-lux / 50000)`: NDVI proxy por saturação exponencial.
- `R_h(t,u,l)`: risco hídrico polinomial normalizado por temperatura, umidade e luminosidade.
- `R_g(t) = e^(-0,45(t - 4))`: risco de geada por função exponencial decrescente.
- `R_total = max(R_h, R_g)`: risco final entre 0 e 1.

## Arquivos

- `agrosat_modelagem.py`: código Python com cálculos e simulação.
- `relatorio_agrosat_dps.pdf`: relatório técnico da modelagem.
- `grafico_risco_agrosat.png`: gráfico gerado para análise visual.

## Execução

```bash
python agrosat_modelagem.py
```

## Integrantes

- Pedro Viana - RM 572971
- Lucas Kobayashi - RM 569905
- Jhonathan Dourado - RM 569568
- João Matheus - RM 569850
