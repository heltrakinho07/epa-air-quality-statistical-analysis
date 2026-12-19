# Análise Estatística da Qualidade do Ar — EPA

[English](README.md) · [Português](README.pt.md)

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white) ![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat&logo=pandas&logoColor=white) ![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat&logo=numpy&logoColor=white) ![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=flat) ![Seaborn](https://img.shields.io/badge/Seaborn-4C78A8?style=flat) ![SciPy](https://img.shields.io/badge/SciPy-8CAAE6?style=flat&logo=scipy&logoColor=white) ![Jupyter Notebook](https://img.shields.io/badge/Jupyter-Notebook-F37626?style=flat&logo=jupyter&logoColor=white) ![Tableau](https://img.shields.io/badge/Tableau-ready-E97627?style=flat&logo=tableau&logoColor=white) ![GeoPandas](https://img.shields.io/badge/GeoPandas-optional-139C5A?style=flat) ![Plotly](https://img.shields.io/badge/Plotly-optional-3F4F75?style=flat&logo=plotly&logoColor=white)

**Ciência de dados ambientais · Estatística descritiva · Monóxido de carbono (CO)**

Projecto de portfólio independente, desenvolvido com assistência de IA, inspirado na actividade de estatística descritiva do Google Advanced Data Analytics. Analisa duas amostras pedagógicas correspondentes, derivadas do EPA AirData.

## Resultados principais

| Observações | Jurisdições | Média AQI | Mediana AQI | Máximo AQI |
|---:|---:|---:|---:|---:|
| 260 | 52 | 6,76 | 5 | 50 |

| Estatística | Resultado |
|---|---:|
| Moda | 2 |
| Desvio-padrão amostral | 7,06 |
| Q1 / Q3 | 2 / 9 |
| Amplitude interquartil | 7 |
| Registos sinalizados pelo IQR | 14 (5,38%) |
| Média sem os sinalizados | 5,50 |
| Assimetria ajustada, original → log1p | 2,69 → 0,53 |
| Correlação de Pearson: concentração média de CO e AQI | 0,960 |
| AQI observado de 0–50 | 260 / 260 |

- Os dados referem-se apenas a **1 de Janeiro de 2018**; não é possível analisar tendências temporais.
- A transformação `log(1 + AQI)` corresponde exactamente à segunda amostra dentro da tolerância numérica; reduz a assimetria.
- 14 registos ultrapassam o limite IQR superior de 19,5. Devem ser investigados, não removidos automaticamente.
- A Califórnia tem 66 registos; a amostra não é equilibrada nem necessariamente representativa. As 52 jurisdições incluem DC e Porto Rico.
- O máximo de 50 foi observado em Phoenix, Arizona. Os valores específicos de CO estão todos na faixa 0–50; não significam que a qualidade global ou actual do ar dos EUA seja boa.
- A associação entre concentração e AQI é descritiva e não causal; a análise não valida o cálculo oficial do índice.

## Visualizações

![Distribuição original e transformada](visualizations/distribution.svg)

![Valores atípicos](visualizations/outlier_review.svg)

![Cobertura da amostra](visualizations/sample_coverage.svg)

![Comparação das médias amostrais](visualizations/jurisdiction_comparison.svg)

![Dispersão concentração e AQI](visualizations/concentration_scatter.svg)

![Sensibilidade da média](visualizations/sensitivity.svg)

## Entregáveis

| Recurso | Descrição |
|---|---|
| [Notebook Jupyter](notebooks/01_descriptive_statistics.ipynb) | Código, resultados Python e explicações EN/PT |
| [Resumo executivo EN](reports/executive_summary.en.md) · [PT](reports/executive_summary.pt.md) | Comunicação aos stakeholders |
| [Estatísticas CSV](results/descriptive_statistics.csv) · [JSON](results/summary.json) | Resultados e hashes dos dados |
| [Resumo por jurisdição](results/jurisdiction_summary.csv) · [Frequências](results/aqi_frequency.csv) | Dados agregados |
| [Análise Python](src/analysis.py) | Validação, cálculos e gráficos |
| [Tableau](tableau/README.md) | CSV pronto e guia; publicação pendente |
| [Plotly e GeoPandas](extensions/README.md) | Extensões opcionais não executadas |
| [Dados de entrada](data/README.md) | Origem e instruções |

## Reprodução

Descarrega as duas cópias autorizadas do curso e coloca-as na pasta `data/`, conforme o [guia](data/README.md). Não redistribuímos os ficheiros pedagógicos brutos. O pipeline foi executado com Python, Pandas, NumPy, Matplotlib, Seaborn e SciPy. Os resultados das células do notebook foram capturados mediante execução sequencial em Python, sem um kernel Jupyter.

```bash
python -m venv .venv
# Linux/macOS: source .venv/bin/activate
# Windows: .venv\Scripts\activate
pip install -r requirements.txt
python src/analysis.py --raw data/c4_epa_air_quality.csv --log data/modified_c4_epa_air_quality.csv
python -m unittest discover -s tests -v
```

Para Jupyter e extensões: `pip install -r requirements-optional.txt`.

## Fontes e limitações

- [EPA AirData](https://www.epa.gov/outdoor-air-quality-data) — origem dos dados ambientais.
- [AirNow AQI basics](https://www.airnow.gov/aqi/aqi-basics/) — contexto do índice.
- Google Advanced Data Analytics/Coursera — amostras modificadas para fins pedagógicos.

A análise é limitada a uma amostra educativa de um dia; não constitui relatório oficial da EPA, monitoramento actual, avaliação de conformidade ou estudo nacional representativo. Não foram fornecidas coordenadas ou limites geográficos. Não se declara licença de terceiros.
