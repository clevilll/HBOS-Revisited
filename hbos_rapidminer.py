# Author: Mehryar Majd (https://sec.hpi.de/en/team/mehryar-majd/)
# Based on: HBOS by Goldstein & Dengel (2012)
# Reference: https://github.com/Markus-Go/rapidminer-anomalydetection
# License: BSD 3-Clause
# Python: 3.x

"""Vectorized, Java-inspired HBOS with static/dynamic and per-feature modes.

Reference: Markus-Go/rapidminer-anomalydetection, HistogramEvaluator.java,
HistogramBin.java.  This is a robust Python adaptation, not a bit-for-bit Java port.
"""
import numpy as np


class HBOSRapidMiner:
    """Histogram-based outlier scores; higher values mean more anomalous.

    n_bins: positive integer, 'sqrt', or dict keyed by DataFrame column name/index.
    binning: 'static', 'dynamic', or dict keyed by column name/index.
    out_of_range: 'legacy_zero', 'max', 'clip', or 'raise'.
    epsilon: finite score floor for zero-density bins.
    """

    def __init__(self, n_bins='sqrt', binning='dynamic',
                 out_of_range='legacy_zero', epsilon=1e-10):
        if out_of_range not in ('legacy_zero', 'max', 'clip', 'raise'):
            raise ValueError('Invalid out_of_range option')
        if not np.isfinite(epsilon) or not 0 < epsilon < 1:
            raise ValueError('epsilon must be finite and in (0, 1)')
        self.n_bins = n_bins
        self.binning = binning
        self.out_of_range = out_of_range
        self.epsilon = epsilon

    @staticmethod
    def _to_array(X):
        a = np.asarray(X, dtype=float)
        if a.ndim != 2 or a.shape[0] == 0 or a.shape[1] == 0:
            raise ValueError('Expected a nonempty 2D dataset')
        if not np.isfinite(a).all():
            raise ValueError('NaN and infinity are unsupported')
        return a

    @staticmethod
    def _resolve(spec, j, name):
        if not isinstance(spec, dict):
            return spec
        if name in spec:
            return spec[name]
        if j in spec:
            return spec[j]
        raise ValueError(f'Missing configuration for feature {name!r}')

    @staticmethod
    def _static(x, k):
        """Reproduce Java's inclusive construction, including empty bins."""
        n = len(x)
        width = (x[-1] - x[0]) / k
        if width == 0:
            width = 1.0
        start = float(x[0])
        first = 0
        bins = []
        count = 0
        while first < n:
            upper = float(x[-1]) if count == k - 1 else start + width
            end = int(np.searchsorted(x, upper, side='right'))
            # The Java loop can continue beyond k due to floating-point rounding;
            # fail explicitly instead of silently looping indefinitely.
            if count >= k and end == first:
                raise RuntimeError('Static histogram did not advance')
            # Java may create zero-width bins on degenerate inputs.
            # Retain positive-width bins; widen a populated degenerate bin.
            if upper <= start:
                if end > first:
                    upper = start + 1.0
                else:
                    first = end
                    start += width
                    count += 1
                    continue
            bins.append([start, upper, end - first])
            first = end
            start += width
            count += 1
        return bins

    @staticmethod
    def _dynamic(x, values_per_bin):
        """Match the original Java dynamic bin grouping and tie handling."""
        n = len(x)
        first = 0
        bins = []
        while first < n - 1:
            last = first
            end = min(first + values_per_bin, n)
            quantity = 1
            i = first + 1
            while i < end:
                if x[i] != x[last] and i + values_per_bin < n and x[i] == x[i + values_per_bin]:
                    break
                quantity += 1
                last += 1
                i += 1
            extended = int(np.searchsorted(x, x[last], side='right'))
            quantity += extended - (last + 1)
            last = extended - 1
            lower = float(x[first])
            upper = float(x[last + 1]) if last + 1 < n else float(x[-1])
            if upper > lower:
                bins.append([lower, upper, quantity])
            elif not bins:
                bins.append([lower, upper + 1.0, quantity])
            else:
                bins[-1][2] += quantity
                bins[-1][1] = upper
            first = last + 1
        # Java's outer while condition can skip a singleton final observation.
        # Correct this edge case by merging it into the last bin.
        accounted = sum(int(b[2]) for b in bins)
        if accounted < n:
            if bins:
                bins[-1][2] += n - accounted
                bins[-1][1] = max(bins[-1][1], float(x[-1]))
            else:
                bins = [[float(x[0]), float(x[-1]) + 1.0, n]]
        return bins

    def fit(self, X, y=None):
        a = self._to_array(X)
        n, d = a.shape
        names = tuple(X.columns) if hasattr(X, 'columns') else None
        if names is not None and len(set(names)) != d:
            raise ValueError('Duplicate feature names are unsupported')
        self.feature_names_in_ = names
        self.n_features_in_ = d
        self.histograms_ = []
        self.observed_count_ = []
        self.binning_per_feature_ = []
        self.n_bins_per_feature_ = []
        for j in range(d):
            name = names[j] if names is not None else j
            mode = self._resolve(self.binning, j, name)
            if mode not in ('static', 'dynamic'):
                raise ValueError(f'Invalid binning for {name!r}: {mode!r}')
            spec = self._resolve(self.n_bins, j, name)
            if spec == 'sqrt':
                k = max(1, int(np.floor(np.sqrt(n) + 0.5)))
            elif isinstance(spec, (int, np.integer)) and not isinstance(spec, (bool, np.bool_)) and spec >= 1:
                k = int(spec)
            else:
                raise ValueError(f'Invalid n_bins for {name!r}: {spec!r}')
            x = np.sort(a[:, j])
            if mode == 'dynamic':
                bins = self._dynamic(x, max(1, n // k))
            else:
                bins = self._static(x, k)
            if not bins:
                bins = [[float(x[0]), float(x[0]) + 1.0, n]]
            bins = np.asarray(bins, dtype=float)
            widths = bins[:, 1] - bins[:, 0]
            if np.any(widths <= 0):
                raise ValueError(f'Nonpositive bin width in feature {name!r}')
            density = bins[:, 2] / widths
            max_density = density.max()
            if max_density <= 0:
                raise ValueError('All bins are empty')
            normalized = density / max_density
            scores = -np.log10(np.maximum(normalized, self.epsilon))
            self.histograms_.append({'from': bins[:, 0], 'to': bins[:, 1],
                                     'quantity': bins[:, 2].astype(int), 'scores': scores})
            self.observed_count_.append(int(bins[:, 2].sum()))
            self.binning_per_feature_.append(mode)
            self.n_bins_per_feature_.append(k)
        return self

    def decision_function(self, X):
        if not hasattr(self, 'histograms_'):
            raise RuntimeError('Call fit() first')
        a = self._to_array(X)
        if a.shape[1] != self.n_features_in_:
            raise ValueError('Feature count mismatch')
        if self.feature_names_in_ is not None and hasattr(X, 'columns') and tuple(X.columns) != self.feature_names_in_:
            raise ValueError('Feature order mismatch')
        result = np.zeros(len(a), dtype=float)
        for j, h in enumerate(self.histograms_):
            starts, ends, scores = h['from'], h['to'], h['scores']
            idx = np.searchsorted(starts, a[:, j], side='right') - 1
            valid = (idx >= 0) & (idx < len(starts))
            idx = np.clip(idx, 0, len(starts) - 1)
            valid &= ((a[:, j] < ends[idx]) |
                      ((idx == len(starts) - 1) & (a[:, j] <= ends[idx])))
            if self.out_of_range == 'raise' and not np.all(valid):
                raise ValueError(f'Unseen values in feature {j}')
            feature_scores = scores[idx].copy()
            if self.out_of_range == 'legacy_zero':
                feature_scores[~valid] = 0.0
            elif self.out_of_range == 'max':
                feature_scores[~valid] = -np.log10(self.epsilon)
            result += feature_scores
        return result

    def fit_predict(self, X, y=None):
        """Return anomaly scores (not binary labels)."""
        return self.fit(X, y).decision_function(X)
