# HBOS Revisited — m-HBOS 
**<ins>M</ins>odified <ins>H</ins>istogram-<ins>B</ins>ased <ins>O</ins>utlier <ins>S</ins>core**:
A reproducible, NumPy-optimized Python implementation of the original Histogram-Based Outlier Score (HBOS), supporting static and dynamic histogram binning, with comparative benchmarks and AI-assisted development transparency.
## What is m-HBOS?

m-HBOS is a revisited and computationally optimized Python implementation of the original Histogram-Based Outlier Score (HBOS), introduced by Markus Goldstein and Andreas Dengel (2012) at the German Research Center for Artificial Intelligence (DFKI).

This project aims to improve the reproducibility, computational efficiency, and accessibility of the original algorithm while preserving its fundamental anomaly scoring mechanism.

The implementation is inspired by the original RapidMiner Java source code and revisits existing Python implementations to investigate implementation differences, histogram binning, numerical consistency, and computational performance.

## Key Features

- Static (equal-width) histogram binning.
- Dynamic (variable-width) histogram binning.
- NumPy-based vectorized operations.
- Efficient histogram-bin lookup.
- Configurable out-of-range handling.
- Reproducible experimental notebooks.
- Unit tests and comparative benchmarks.
- Transparent AI-assisted code development.

## Comparison of HBOS Implementations

| Feature | Original RapidMiner | Kanatoko | PyOD | m-HBOS |
|---|:---:|:---:|:---:|:---:|
| Language | Java | Python | Python | Python |
| Static-width binning | Yes | Yes | Yes | Yes |
| Dynamic-width binning | Yes | Yes | No | Yes |
| Vectorized scoring | No | Limited | Optimized | Yes |
| Implementation basis | Original | Java-inspired | Independent implementation | Java-inspired |
| Reproducible benchmarks | — | Available examples | Available examples | Project notebooks |

## How to Use It?

```python
from hbos_rapidminer import HBOSRapidMiner

model = HBOSRapidMiner(
    n_bins="sqrt",
    binning="dynamic"
)

scores = model.fit_predict(X)
```

Higher scores indicate more anomalous observations.

## Experimental Evaluation

The initial experiments use the Credit Card Fraud Detection dataset (MLG-ULB), containing 284,807 transactions, including 492 fraudulent transactions.

The following implementations are compared:

- HBOS (PyOD)
- HBOS (by Kanatoko)
- HBOS (m-HBOS)

Evaluation metrics include AUROC, Average Precision (AP), TP@K, Precision@K, F1@K, and execution time.

## AI-Assisted Development

Generative AI tools were used to assist with source-code analysis, implementation optimization, debugging, test generation, and experimental notebook development.

Relevant prompts, LLM model information, code modifications, and validation procedures will be documented for transparency and reproducibility.

## References and Acknowledgments

- [Original HBOS paper — Goldstein and Dengel (2012)](https://www.goldiges.de/publications/HBOS-KI-2012.pdf)
- [Original HBOS poster — DFKI](https://www.dfki.de/fileadmin/user_upload/import/6431_HBOS-poster.pdf)
- [Original RapidMiner Java implementation](https://github.com/Markus-Go/rapidminer-anomalydetection/blob/master/src/de/dfki/madm/anomalydetection/evaluator/statistical_based/HistogramEvaluator.java)
- [HBOS Python implementation — Kanatoko](https://github.com/Kanatoko/HBOS-python)
- [HBOS implementation — PyOD](https://pyod.readthedocs.io/en/latest/_modules/pyod/models/hbos.html)
- [Credit Card Fraud Detection dataset](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud)

## Maintainer

[Mehryar Majd](https://sec.hpi.de/en/team/mehryar-majd/)

## Research Status

This project focuses on scientific reproducibility and implementation improvements rather than proposing a fundamentally new outlier detection algorithm.

## License

Pending verification of upstream licensing requirements.
