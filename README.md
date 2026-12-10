# HBOS Revisited — m-HBOS

**<ins>M</ins>odified <ins>H</ins>istogram-<ins>B</ins>ased <ins>O</ins>utlier <ins>S</ins>core**: A reproducible, NumPy-optimized Python implementation of the original Histogram-Based Outlier Score (HBOS), supporting static and dynamic histogram binning, with comparative benchmarks and AI-assisted development transparency.

## What is m-HBOS?

m-HBOS is a revisited, NumPy-optimized Python implementation of the original Histogram-Based Outlier Score (HBOS), introduced by Markus Goldstein and Andreas Dengel (DFKI, 2012).

The project aims to improve scientific reproducibility, computational efficiency, and robustness while preserving the fundamental HBOS scoring mechanism. It is inspired by the original RapidMiner Java implementation and investigates differences between existing Python implementations.

## Algorithm Details

HBOS constructs a univariate histogram for each numerical feature, normalizes histogram densities by their maximum, and aggregates inverse logarithmic density contributions. It assumes feature independence.

```math
\mathrm{HBOS}(x)=\sum_{j=1}^{d}\log\left(\frac{1}{\mathrm{hist}_j(x_j)}\right)
```

The current implementation uses base-10 logarithms and a density floor $\epsilon$:

```math
S(x)=-\sum_{j=1}^{d}\log_{10}\left(\max(\mathrm{hist}_j(x_j),\epsilon)\right)
```

This expression applies to observations matched to histogram bins; unmatched values follow the configured out-of-range policy. Higher scores indicate more anomalous observations, not probabilities of fraud or attack.

## Key Features

- Static (equal-width) and dynamic (variable-width) histogram binning.
- Feature-specific binning and bin-count configuration.
- Vectorized scoring using NumPy and `np.searchsorted()`.
- Handling of duplicate values, constant features, and singleton final observations.
- Configurable out-of-range scoring and numerical density floor.
- Unit tests and planned reproducible benchmark notebooks.

## Comparison of HBOS Implementations

| Feature | Original RapidMiner | Kanatoko | PyOD | m-HBOS |
|---|:---:|:---:|:---:|:---:|
| Language | Java | Python | Python | Python |
| Static-width binning | Yes | Yes | Yes | Yes |
| Dynamic-width binning | Yes | Yes | No | Yes |
| Vectorized scoring | No | Limited | Optimized | Yes |
| Implementation basis | Original | Java-inspired | Independent implementation | Java-inspired |
| Reproducible benchmarks | — | Available examples | Available examples | Planned notebooks |

Dynamic-width binning is distinct from automatic selection of the number of equal-width bins. Kanatoko's implementation already supports both static and dynamic modes; m-HBOS focuses on implementation improvements rather than introducing these modes as new functionality.

## Installation

Clone or download this repository, then run the following command from its root directory:

```bash
pip install numpy
```

## How to Use It?

The [`hbos_rapidminer.py`](./hbos_rapidminer.py) file provides the `HBOSRapidMiner` class.

```python
import numpy as np
from hbos_rapidminer import HBOSRapidMiner

X = np.array([
    [1, 2],
    [2, 3],
    [2, 4],
    [3, 3],
    [100, 90]
])

hbos = HBOSRapidMiner(n_bins="sqrt", binning="dynamic")
scores = hbos.fit_predict(X)
print(scores)
```

`fit_predict()` returns anomaly scores, not binary labels. Alternatively, fit and score separately:

```python
hbos.fit(X)
scores = hbos.decision_function(X)
```

Inputs must be nonempty, two-dimensional numerical datasets without NaN or infinite values. DataFrames are also accepted; preserve feature order when scoring new data.

## Model Parameters

| Parameter | Default | Available options |
|---|:---:|---|
| `n_bins` | `"sqrt"` | Positive integer, `"sqrt"`, or per-feature dictionary |
| `binning` | `"dynamic"` | `"static"`, `"dynamic"`, or per-feature dictionary |
| `out_of_range` | `"legacy_zero"` | `"legacy_zero"`, `"max"`, `"clip"`, `"raise"` |
| `epsilon` | `1e-10` | Finite density floor strictly between 0 and 1 |

### Static vs. Dynamic Binning

| Mode | Description | Typical use |
|---|---|---|
| `static` | Equal-width bins | Relatively uniform distributions |
| `dynamic` | Variable-width bins with duplicate-value handling | Skewed or long-tailed distributions |

The requested bin count is a target; the actual number may differ, particularly with repeated values. `"sqrt"` uses the rounded square root of the number of observations.

### Feature-Specific Configuration

```python
hbos = HBOSRapidMiner(
    n_bins={0: 10, 1: 15},
    binning={0: "static", 1: "dynamic"}
)
scores = hbos.fit_predict(X)
```

Dictionaries must cover all features and can use feature indices or DataFrame column names.

### Out-of-Range Handling

| Option | Behaviour |
|---|---|
| `legacy_zero` | Zero contribution for unmatched values |
| `max` | Maximum per-feature contribution, $-\log_{10}(\epsilon)$ |
| `clip` | Uses the selected boundary or preceding bin score |
| `raise` | Raises a `ValueError` for unmatched values |

**Note:** The default `legacy_zero` policy can underestimate anomalies outside the fitted histogram range. Consider `max` when scoring previously unseen observations, and validate the policy for the application.

## Unit Tests and Validation

[`test_hbos_rapidminer.py`](./test_hbos_rapidminer.py) contains three unit tests:

| Test | Validation |
|---|---|
| `test_modes()` | Static and dynamic modes, observation counts, finite scores |
| `test_constant_and_ties()` | Constant features, duplicate values and small datasets |
| `test_per_feature_and_unseen()` | Feature-specific configuration and unseen-value exceptions |

```bash
python test_hbos_rapidminer.py
```

Alternatively:

```bash
pip install pytest
pytest -v test_hbos_rapidminer.py
```

All three tests passed locally. These tests establish basic functionality, not comprehensive correctness or exact numerical equivalence with the original Java implementation. Histogram boundary behaviour and all out-of-range policies require additional validation.

## Experimental Evaluation

Initial experiments use the [Credit Card Fraud Detection dataset (MLG-ULB)](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud).

| Dataset characteristic | Value |
|---|---:|
| Transactions | 284,807 |
| Numerical features | 30 |
| Normal transactions | 284,315 |
| Fraudulent transactions | 492 |
| Fraud prevalence | 0.173% |
| Missing values | 0 |

Comparative experiments evaluate HBOS (PyOD), HBOS (by Kanatoko), and m-HBOS using AUROC, Average Precision (AP), TP@K, Precision@K, F1@K, and execution time. Class labels are used for evaluation, not unsupervised model fitting.

Experimental notebooks and benchmark results will be added to the repository. Dataset size above describes the full dataset, not necessarily every experimental subset.
## Reproducible Experimental Notebooks

The [notebooks](./notebooks/) directory provides reproducible
experiments comparing the following implementations:

- HBOS (PyOD)
- HBOS (by Kanatoko)
- HBOS (m-HBOS)

Evaluation metrics include AUROC, Average Precision (AP),
TP@K, Precision@K, F1@K, and execution time.

## AI-Assisted Development and Transparency

OpenAI ChatGPT was used to assist with source-code analysis, implementation, optimization, debugging, unit tests, and experimental notebook development. Relevant prompts, model identifiers (where known), code modifications, and validation procedures will be documented. AI-assisted contributions remain subject to human review and experimental validation.

## References and Acknowledgments

- [Original HBOS paper — Goldstein and Dengel (2012)](https://www.goldiges.de/publications/HBOS-KI-2012.pdf)
- [HBOS research poster — DFKI](https://www.dfki.de/fileadmin/user_upload/import/6431_HBOS-poster.pdf)
- [Original RapidMiner Java implementation](https://github.com/Markus-Go/rapidminer-anomalydetection/blob/master/src/de/dfki/madm/anomalydetection/evaluator/statistical_based/HistogramEvaluator.java)
- [HBOS Python implementation — Kanatoko](https://github.com/Kanatoko/HBOS-python)
- [HBOS implementation — PyOD](https://pyod.readthedocs.io/en/latest/_modules/pyod/models/hbos.html)
- [Credit Card Fraud Detection dataset](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud)

## Maintainer

[Mehryar Majd](https://sec.hpi.de/en/team/mehryar-majd/)

## Research Status

Research in progress. m-HBOS is an implementation and reproducibility contribution, not a claim of a fundamentally new outlier detection algorithm. It is intended to serve as a baseline for subsequent XBOS and Adaptive XBOS research.

## License

AGPL-3.0 is the intended repository license, subject to confirmation of applicable upstream licensing and contribution rights. The current Python files still contain BSD 3-Clause headers; these must be reconciled with the applicable license and upstream copyright notices before public distribution.
