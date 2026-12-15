# Towards a Unified Theory of Information

**An Operational Framework Based on Arithmetic Tensor Geometry**
**Chuanyang Liu** · National University of Defense Technology, Changsha, China

[![alphaXiv](https://img.shields.io/badge/read-alphaXiv-2b6cb0)](https://www.alphaxiv.org/abs/2612.physical-records-reconstruction-arithmetic-tensor-geometry) [![Paper](https://img.shields.io/badge/PDF-v1.1-7b2cbf)](paper/Unified_Theory_of_Information_v1.1EN.pdf) [![Editable manuscript](https://img.shields.io/badge/Word-editable-2b6cb0)](paper/Unified_Theory_of_Information_v1.1EN.docx) [![Code](https://img.shields.io/badge/checks-finite%20models-198754)](code/replay.py)

> **What is information if not a distinction an interaction leaves available to the experiments that come next?**

A record may preserve an error just as faithfully as it preserves a signal. A reading that has no value for identifying a source *now* may still become indispensable when a later observation arrives. This project develops an operational framework for asking what one physical act of recording makes possible across future measurements, decisions and resource constraints.

**A distinction can become indispensable before it becomes evidence.**

---

## Read the paper
### Alphaxiv: Towards a Unified Theory of Information: An Operational Framework Based on Arithmetic Tensor Geometry
- https://www.alphaxiv.org/abs/2612.physical-records-reconstruction-arithmetic-tensor-geometry
- [English v1.1 manuscript — PDF, 76 pages](paper/Unified_Theory_of_Information_v1.1EN.pdf)
- [Public alphaXiv record](https://www.alphaxiv.org/abs/2612.physical-records-reconstruction-arithmetic-tensor-geometry)

The PDF and editable Word file are the matched v1.1 pair prepared for this repository. Their SHA-256 hashes are recorded in [`SHA256SUMS.txt`](SHA256SUMS.txt). The manuscript cites five related author works as specific scientific results; this repository contains the unified theory paper, not a claim that those papers are all new versions of one paper.

## What the paper develops

A probability table does not, by itself, specify how a reading was produced, which correlations survive between outputs, or what a later reader can still test after the source is gone. The paper defines comparisons for finite causal experiments and distinguishes a device's behavior at a fixed interface from the ability to reproduce selected responses using one common recording operation.

For a binary source and **one fixed classical readout**, a prior-dependent loss curve connects several quantities:

- worst-case error in reconstructing the original experiment;
- increase in minimum Brier risk;
- loss of mutual information; and
- under a reversible isothermal reset model, a difference in minimum mean erasure work.

Other results address the memory required to forecast after a later suffix arrives, the dimension of a shared encoder, the effect of changing backgrounds and question timing, and sufficient arithmetic-precision bounds for one repeated-preparation family.

### Conceptual map

![Preparation, contact, record, and future-test overview; panel A compares two one-bit records and panel B shows the forecast–audit tradeoff for the stated qubit example.](docs/figures/framework-overview.png)

*Figure 1. Preparation and setting lead to contact, coupling or reset, a common write, and a later test. Panel A shows the loss in success probability for two one-bit archives. Panel B is the task tradeoff for the parameter choices reported in the manuscript.*

### A quantum example with one shared readout

![Quantum task tradeoff and timing example.](docs/figures/quantum-task-tradeoff.png)

*Figure 2. Left: changing which log the auditor sees changes the guaranteed audit gap. Right: revealing the preparation axis before or after writing changes the minimum audit gap under the specified channel and fidelity constraints. These are theoretical predictions, not device measurements.*

## Selected results

- **Same prediction error, different origin evidence.** Two 16-position shutter designs have the same optimal squared prediction error for every scalar target, yet full audit preservation requires 5 versus 14 fixed-length bits in the stated model.
- **A preparation can be invisible until later.** For the named even/odd permutation family over `q` letters, the first route difference appears at `r = q(q − 1)/2` draws. At a midpoint, exact forecasting for all suffixes requires at least `q!/(r + 1)` memory states; the bound concerns that specified experiment and resource model.
- **One readout, multiple operational values.** The reconstruction curve links worst-case statistical reconstruction, the increase in optimal Brier risk and the mutual-information loss. A different quantum measurement chosen separately at each prior is not the fixed readout in this theorem.
- **Joint measurement can change confidence without changing the best guess.** In the specified three-qubit example at unit visibility, the joint Brier gain is `15/4` times the best sequential gain while their optimal fair-prior guessing probabilities agree.
- **A finite-precision boundary is a sufficient condition.** The arithmetic interpolation argument transfers a whole-table TV bound through a stated coarse-graining to a singular-value perturbation. It does not claim to find the true critical tolerance.

## Finite-check code

The code in [`code/`](code/README.md) is a finite numerical cross-check of selected formulae and examples. It is not a substitute for the manuscript's proofs, an originality search, peer review, or experimental data.

Requirements: Python 3.10 or later, NumPy and SciPy. From the repository root:

```bash
python -m pip install -r code/requirements.txt
python -B code/replay.py
```

Run without `-O`, which disables Python assertions. The script checks 102 small binary experiments by comparing a single common stochastic reconstruction kernel with the prior-dependent curve and two integral quantities. It also checks exact rational arithmetic for the seven-address example, the stated calibration-sensitivity crossing, and a three-letter renewal example. The stored output is [`data/finite-checks/verification.json`](data/finite-checks/verification.json). The independent finite replay of 15 earlier package programs is recorded separately in [`data/finite-checks/previous_package_replay.txt`](data/finite-checks/previous_package_replay.txt).

Numerical agreement on these finite instances does **not** establish the general theorem statements or validate every asymptotic limit. No experimental observations are included.

## Citation

```bibtex
@misc{liu2026unifiedinformation,
  author       = {Liu, Chuanyang},
  title        = {Towards a Unified Theory of Information: An Operational Framework Based on Arithmetic Tensor Geometry},
  year         = {2026},
  howpublished = {alphaXiv},
  url          = {https://www.alphaxiv.org/abs/2612.physical-records-reconstruction-arithmetic-tensor-geometry}
}
```

Machine-readable metadata are provided in [`CITATION.cff`](CITATION.cff). The four related repositories are maintained separately: [TimeStamp](https://github.com/Travis13197/1.TimeStamp), [RecordOrigin](https://github.com/Travis13197/2.RecordOrigin) and [FutureQuestion](https://github.com/Travis13197/3.FutureQuestion). This repository does not duplicate those codebases.

## Scope and limitations

The mathematical results have explicit domains. The loss-curve completeness claim requires a binary source and a fixed classical readout. The quantum examples require their stated preparation isolation, calibration, measurement timing, outcome budget and fidelity assumptions. The memory asymptotics use the named permutation family, a specified cut, no extra shared resource, and the stated whole-block total-variation criterion. The arithmetic tensor bounds are conditional on normalization and their finite-precision assumptions; tensor rank is not presented as a universal physical price.

The proposed physical interpretation is an operational hypothesis. The paper does not derive microscopic dynamics from information axioms or claim that finite results establish a unique ontology of information. Finite code checks cannot prove the general results, and the repository is not evidence of independent human review.

## File and reuse notes

- The repository's root [MIT License](LICENSE) applies to the finite-check code and associated code files.
- The MIT license does **not** grant an MIT license for the manuscript, figures or third-party content. See [`paper/RIGHTS.md`](paper/RIGHTS.md).
- The embedded figures are copies extracted from the matched author-designated Word manuscript. Their presence is for illustrating this article and does not change the article's rights status.

## 中文要点

**信息是什么？** 本文把信息操作性地理解为：一次相互作用建立、并且仍可能影响后续实验响应的区别。一个当下没有证据价值的记录，可能在后续观测到来后成为不可缺少的部分。

论文研究有限因果实验中的记录、未来可用性、预测风险、互信息、擦除功与跨时记忆；其定理各有明确的输入、接口、误差和资源假设。算术张量几何用于一个具体重复制备族中的整数证书、记忆维数和有限精度分析，不宣称是普适的信息物理定律。

仓库包含英文 v1.1 PDF、可编辑 Word 和有限数值复核程序。程序核对有限算例，不代替一般证明或独立同行审阅。根目录 MIT 许可仅适用于代码，不自动授予论文和图片的再使用许可。
