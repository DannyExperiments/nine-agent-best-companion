# Partial Lean verification

The Lean development checks the exact nine-agent preference certificate. It enumerates 280 canonical candidate partitions and proves that every listed partition has a blocking triple. The manuscript proves that this enumeration covers all triple partitions and separately gives the lower bound for smaller populations.

From this directory run:

    lake build
    lean -DwarningAsError=true Nine.lean
