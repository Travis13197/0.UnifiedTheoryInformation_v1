# Contributing

Thank you for helping improve the finite checks and documentation. The paper is a scientific article; changes to a numerical script must not silently change a stated model, parameter regime or expected output.

## Reporting a discrepancy

Please include:

- the paper version and equation, proposition, figure or table involved;
- the exact command and operating system;
- Python, NumPy and SciPy versions;
- expected and observed values, including the first differing output; and
- whether the discrepancy is numerical, typographical, or concerns an assumption in the proof.

Run finite checks without `-O`, which disables Python assertions. Avoid including private, unpublished material or device data unless it is cleared for public distribution.

## Pull requests

Keep model assumptions and code outputs explicit. A finite test is evidence for the tested instances, not a proof of a general theorem. Please identify any edits to licensing, paper versions, or third-party material separately. Do not replace the author-designated manuscript or change authorship statements without the corresponding author’s approval.
