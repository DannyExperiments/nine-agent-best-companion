# Reproducibility

From the root, run:

    python3 -IB verification/check.py

Compare the output with [the receipt](receipts/finite.txt). Check integrity with:

    shasum -a 256 -c SHA256SUMS.txt

The [Lean build](formalization/README.md), [PDF build](paper/BUILD.md), and [worked guide](figures/README.md) have separate instructions.
