# Nine agents are necessary and sufficient for instability under best-companion preferences

<!-- verification-workflow-badges -->
[![Repository verification](https://github.com/DannyExperiments/nine-agent-best-companion/actions/workflows/verify.yml/badge.svg)](https://github.com/DannyExperiments/nine-agent-best-companion/actions/workflows/verify.yml) [![Finite diagnostic](https://github.com/DannyExperiments/nine-agent-best-companion/actions/workflows/diagnostics.yml/badge.svg)](https://github.com/DannyExperiments/nine-agent-best-companion/actions/workflows/diagnostics.yml) [![Partial Lean check](https://github.com/DannyExperiments/nine-agent-best-companion/actions/workflows/lean.yml/badge.svg)](https://github.com/DannyExperiments/nine-agent-best-companion/actions/workflows/lean.yml) [![PDF build](https://github.com/DannyExperiments/nine-agent-best-companion/actions/workflows/pdf.yml/badge.svg)](https://github.com/DannyExperiments/nine-agent-best-companion/actions/workflows/pdf.yml)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24649934.svg)](https://doi.org/10.5281/zenodo.24649934)
<!-- /verification-workflow-badges -->

The smallest population with an unstable best-companion instance is nine.

McKay proves stability below nine in Theorem 4.4. The new witness rules out all 280 partitions of nine agents with strict improvement for each member of a blocking triple.

For partition 012 | 345 | 678, the triple 047 improves the best rank of all its members. The guide displays the three comparisons. [Open the worked guide](figures/explore.html)

![Worked proof guide](figures/guide.gif)

- [Manuscript](paper/main.pdf) and [complete proof](proof/PROOF.md).
- [Mathematical audit](audits/MATHEMATICS.md) and [literature audit](audits/PRIORITY.md).
- [Partial Lean verification](formalization/README.md), [replay instructions](REPRODUCIBILITY.md), and [citation](CITATION.cff).

<!-- rotating-coordinate-model -->

## Rotating coordinate model

![A blocking triple across a proposed partition, rotating orthographic view](figures/rotate.gif)

[Open the interactive 3D model](figures/rotate.html). Drag to rotate, or use the keyboard controls. Select a plotted point to inspect its coordinates.

<!-- /rotating-coordinate-model -->
