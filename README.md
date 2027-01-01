# Grant Wilson

Independent engineer. Reproducible experiments on LLM agent architectures.

- ORCID: [0009-0007-5470-1127](https://orcid.org/0009-0007-5470-1127)
- Site: [quantumbug.uk/research/ac1-loop.html](https://quantumbug.uk/research/ac1-loop.html)

## Current work (January 2027 — ongoing)

Ongoing AC1 3-arm crossover experiments on two unattended desktop agents (Agent A and Agent B) using `gemma-4-26b-a4b-it-qat-q4_0` with a required tool-argument observation field and `spark-gbrain` paired probes. A 36-minute pilot (`a07386e4`) confirmed zero stalls, zero model evictions, 98.9% expression verification, and a 3.4% probe skip rate, with no Enhanced-over-Placebo advantage yet due to `asserting` lock-in; a full 180-minute crossover is pending.

Ongoing write-up and pilot results: [ac1-tool-thought-crossover](ac1-tool-thought-crossover)

## Earlier work (December 2026)

AC1 instrumentation on two desktop agents, each with its own memory and state. The first result is negative: the self-state probe failed a validation test whose rules were locked in advance, so the planned six-hour run did not go ahead. This work is separate from the earlier papers.

Write-up, test lines, raw replies and scoring script: [ac1-self-state-validation](ac1-self-state-validation)

## Papers

- Wilson, G. (2026). *A Controlled Replication of a Self-Model Loop for Language-Model Agents: Controls, Confounds, and Finite-Horizon Path Dependence* (v1.1). [10.5281/zenodo.22236002](https://doi.org/10.5281/zenodo.22236002)
- Wilson, G. (2026). *A Controlled Replication of a Self-Model Loop for Language-Model Agents: Calibration, Causal Attribution, and Closed-Loop Hysteresis* (v1.0, archived). [10.5281/zenodo.22214088](https://doi.org/10.5281/zenodo.22214088)
- Wilson, G. (2026). *Instrumented Tool Agents Are Not a Different Kind of Mind*. [10.5281/zenodo.22947510](https://doi.org/10.5281/zenodo.22947510)
- Wilson, G. (2026). *Persistence Without Improvement: A Negative Result from Three Self-Modelling LLM Agents*. [10.5281/zenodo.24414455](https://doi.org/10.5281/zenodo.24414455)
- Wilson, G. (2026). *AC1 Self-State Probe: A Failed Validation* (v1.0). [10.5281/zenodo.25796862](https://doi.org/10.5281/zenodo.25796862)

Replication experiments (E1–E6, frozen): [reps9960/ac1-loop-replication](https://github.com/reps9960/ac1-loop-replication)

Rebuild kit for the instrumented-seats paper: [reps9960/instrumented-seats](https://github.com/reps9960/instrumented-seats)

The live three-seat box is not in either repository.

Not a consciousness claim. No Ψ* crossing, no Landauer accounting, no P3.
