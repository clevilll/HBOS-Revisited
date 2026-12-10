# Author: Mehryar Majd (https://sec.hpi.de/en/team/mehryar-majd/)
# Based on: HBOS by Goldstein & Dengel (2012)
# Reference: https://github.com/Markus-Go/rapidminer-anomalydetection
# License: BSD 3-Clause
# Python: 3.x

import numpy as np
from hbos_rapidminer import HBOSRapidMiner


def test_modes():
    rng = np.random.default_rng(42)
    x = np.column_stack([rng.exponential(size=300), rng.normal(size=300)])
    for mode in ('static', 'dynamic'):
        model = HBOSRapidMiner(binning=mode, n_bins=15).fit(x)
        assert all(count == len(x) for count in model.observed_count_)
        assert np.isfinite(model.decision_function(x)).all()


def test_constant_and_ties():
    for mode in ('static', 'dynamic'):
        for n in (1, 2, 3, 10, 100):
            x = np.ones((n, 2))
            model = HBOSRapidMiner(binning=mode).fit(x)
            assert all(count == n for count in model.observed_count_)
            assert np.isfinite(model.decision_function(x)).all()


def test_per_feature_and_unseen():
    x = np.array([[0., 1.], [1., 2.], [2., 3.], [3., 4.]])
    model = HBOSRapidMiner(binning={0: 'static', 1: 'dynamic'},
                           n_bins={0: 2, 1: 2}, out_of_range='raise').fit(x)
    assert model.binning_per_feature_ == ['static', 'dynamic']
    try:
        model.decision_function(np.array([[100., 2.]]))
    except ValueError:
        pass
    else:
        raise AssertionError('Expected ValueError for unseen values')


if __name__ == '__main__':
    test_modes()
    test_constant_and_ties()
    test_per_feature_and_unseen()
    print('All HBOS tests passed')
