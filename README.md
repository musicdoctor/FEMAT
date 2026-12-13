# Five-Element Music Analysis Toolkit (FEMAT)

Research draft for author review, not a validated clinical or automatic classification tool.

## Quick start (Python 3.11 or newer, compatible with pinned dependencies)
From the repository root:
```sh
python -m pip install -r requirements.txt
python scripts/classify.py --values 0.4 5 75 4
python scripts/classify.py --validate
python scripts/measure.py examples/onsets.txt --tempo examples/tempo.txt
python scripts/agreement.py data/expert_ratings.csv
python scripts/analyze.py
```
The four inputs are mean inter-onset interval (seconds), percentage of intervals strictly greater than 1 second, mean tempo (BPM), and tempo coefficient of variation (percent). Example values are synthetic. The classifier returns two candidate modes, not a final diagnosis or calibrated probabilities. Labels: 角 Jue, 徵 Zhi, 宫 Gong, 商 Shang, 羽 Yu. Review score, listening and qualitative evidence; expand candidates or defer when evidence conflicts.

## Data and validation
`data/features.csv` contains 25 pieces, 12 features, provenance and P1/P2/P3 labels (25/18/24). `expert_ratings.csv` contains anonymized final labels for 26 versions. The fixed random forest uses 200 trees, depth 3, seed 42 and training-fold standardization. The reproduced leave-one-out results are 18/24 Top-1 and 23/24 Top-2. These are exploratory, following model comparison; not external validation. Expert agreement is 24/26, kappa 0.904587. Archived comparison and nested-validation outputs are in `results/`; scripts `compare_models.py`, `nested_cv.py`, `loocv.py` reproduce their respective workflows. The nested procedure selects models rather than validating RF alone. The current packaging run tested RF, agreement, measurement and permutation statistics, not all comparison scripts. `analyze.py` uses 19,999 permutations, seed 20261213, Holm correction within each scheme across 12 metrics, effect max(0,(H-k+1)/(n-k)); outputs may differ from manuscript Monte Carlo runs.

## Limitations and release checklist
Ten-sided Ambush tempo 208 BPM is author-confirmed; its CV is inherited and requires verification. Some scale-degree values were visually estimated; verify original counts. The supplied table and figures are manuscript drafts. Original audio/score extraction is not fully reproduced. Use reviewed main-melody onset exports and equally spaced positive tempo samples; do not count splices as onset intervals. The measurement script uses population SD; confirm the original convention. No audio, scores, signed expert forms or personal identifiers are distributed. Confirm permission for anonymized ratings, data and figures, verify source values, choose a license and archive a release before public posting. No license or DOI assigned. No independent validation has been performed.
