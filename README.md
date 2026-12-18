# Measuring in bits what transformers learn from Riemann zeta zero spacings beyond random matrix theory

Replication materials for the preprint by **Juan Camilo Vega Barbosa** (independent researcher).

The paper proposes a protocol for measuring, in bits and out of sample, how much a learned model extracts from the
history of a sequence beyond an explicit null process, and applies it to the spacings of Riemann zeta zeros against
the circular unitary ensemble (CUE). All reported results are on training and validation data; the test partitions
were not opened. The prime lines in the spacing spectrum are the known diagnostic of Odlyzko (1987), not a new
finding.

| Folder | Contents |
|---|---|
| `paper/` | `paper.tex`, `paper.pdf`, bibliography, figures, `cifras.json` (all numbers in the paper), `ANCLAJES.md` (number → source) and recomputation scripts |
| `scripts/` | `01_ceros.py` zeros with Arb (python-flint) · `02_desplegar.py` unfolding · `03_cue.py`, `cue_modal.py` CUE sampling · `modelo.py` models and history gain · `zeta_modal.py` pilot on Modal (GPU) · `04_potencia.py` power · `05_materiales.py` figures and `cifras.json` |
| `docs/` | idea, novelty search, pre-registered analysis plan (versions v3–v5 with amendments), model reviews of the plan, data sheet, findings (`HALLAZGOS.md`) and project status. Working documents are in Spanish. |

The zeros and CUE matrices are not distributed (about 2 million zeros); they can be recomputed with the scripts.
The scripts were written inside a larger repository, so some paths assume that layout (`~/datos/zeta/` for data).

Requirements: Python 3.12, `numpy`, `scipy`, `python-flint`, `torch`, `matplotlib`; `modal` for the GPU runs.

AI tools were used extensively (Claude and Codex); see the "Use of AI tools" section of the paper.

Code is released under the MIT License (`LICENSE`). The paper text is © the author until it is posted on arXiv
under the license chosen there.
