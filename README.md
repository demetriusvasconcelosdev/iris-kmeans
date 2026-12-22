# Clusterização do Iris Dataset

Discover Iris flower groups with K-means and measure separation.

## Run locally

Use Python 3.12 in a virtual environment.

```sh
python -m pip install -r requirements.txt
python analyze.py
python analyze.py path/to/data.csv
```

The default run uses a reproducible demo dataset. Pass a CSV to replace it. Pass four numeric measurements per flower.

Results are written to `output/`. Synthetic examples illustrate the technique only. Do not use demo results to make real-world decisions.

## Project structure

The CLI supplies input data, chart rendering and the output directory. The analysis workflow uses a separate domain contract to validate records before generating artifacts.

## Verification

Run `python -m unittest discover -s tests` and `python analyze.py` from the repository root.

<!-- fluxo -->
## Análise com dados de demonstração

O K-means agrupa as flores pelas medidas padronizadas. A projeção em dois componentes principais permite comparar os grupos representados por cores.

Execute `python analyze.py` sem argumentos para usar a amostra incluída ou gerada pelo projeto. A execução produz `output/chart.png` e grava o resumo em `output/summary.csv`.

**1. Agrupamentos das flores Iris**

![Agrupamentos das flores Iris](docs/fluxo/1.png)
<!-- /fluxo -->
