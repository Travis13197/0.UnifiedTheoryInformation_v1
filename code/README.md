# Finite-check code

This is a compact, deterministic-seed set of numerical cross-checks accompanying the paper. It is not a replacement for the analytic proofs and does not simulate a physical device.

## Environment

Python >=3.10; NumPy; SciPy. This run used Python 3.12.8, NumPy 2.4.3 and SciPy 1.17.1. Install with `python -m pip install -r requirements.txt`. Run at repository root as `python -B code/replay.py`; assertions must be enabled.

## What it checks

- 102 finite binary experiments: a linear program for one shared stochastic reconstruction kernel, the prior-dependent loss-curve peak, the Brier-risk area, the mutual-information integral, and stated sharp envelopes.
- Seven-address cyclic and full triple designs: exact rational calculations for the reported pair values.
- The two-log calibration example: baseline values and the stated change in the optimized late-question ordering under the specified per-cell total-variation tolerance.
- A three-letter renewal example: exact rational normalization, equal guessing bias and the two Brier gains.

`data/finite-checks/verification.json` records the run and its numerical discrepancies. `data/finite-checks/previous_package_replay.txt` records the separate replay of 15 earlier finite programs from the pre-release archive. These are finite examples and implementation checks. Agreement does not prove the general asymptotic bounds, establish the novelty of a result, or certify every theorem.
