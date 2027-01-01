# AC1 autonomous crossover with structured tool thoughts (ongoing)

1 January 2027 · Grant Wilson · **Status: Ongoing (pilot complete, full 180-minute crossover pending)**

## Summary

Following the failed probe validation on 30 December 2026, this ongoing study tests whether two desktop agents (**Agent A** and **Agent B**) running on `gemma-4-26b-a4b-it-qat-q4_0` can sustain a clean, unattended 3-arm AC1 crossover (Enhanced, Placebo, Off) when the probe input includes a structured one-line observation emitted inside each tool call.

Three stages are complete:

1. **Failed baseline pilot (`bdb382b6`, 36 min):** 100% of autonomous probes were skipped (`54/54`), `express` verification failed on all `84/84` calls due to a field-name mismatch, and model evictions on the inference server caused 9 decision stalls over 45 s.
2. **Offline probe benchmark on `spark-gbrain`:** Replaying the 54 logged turns showed that bare action stubs + internal state telemetry skipped **100%** of probes (`16/16`), concrete action targets + spoken text still skipped **31.5%** (`17/54`), system-prompting Gemma 4 for plain-text thoughts alongside tool calls skipped **50.0%** (`8/16`), and only a **required `thought` argument inside every tool schema** cleared the under-25% skip-rate gate (**6.3%** with bare actions, **0.0%** with concrete actions).
3. **Clean live pilot (`a07386e4`, 36 min, 18×2 min blocks):** After deploying the tool-schema `thought` field (trimmed to *"Brief plain observation of what you notice."*), removing `State:` telemetry from probe inputs, fixing `express` verification, matching both agents to avatar-only vision, and stabilising model residency, the live pilot ran with **0 stalls**, **0 model reloads/evictions**, **18/18 scripted cues** per agent, **98.9%** `express` verification (`87/88`), and a **3.4%** combined probe skip rate (`2/59`).

**Preliminary finding:** The instrumentation pipeline is now technically clean, but the 36-minute pilot shows **no consistent advantage for Enhanced over Placebo** yet. Both agents remained locked in `asserting` for all 36 minutes (`0` stance transitions; `78.0%` of probes scored `asserting`), and Agent B remained seated in a single furniture state for most of the run. A longer 180-minute crossover (18×10 min blocks with 2-minute washout) is pending.

## Background

Agent A and Agent B are two unattended 3D desktop agents running on a local inference host:

- **Decision model:** `gemma-4-26b-a4b-it-qat-q4_0` (thinking disabled)
- **Vision model:** `lfm3-vl` (avatar-only crop, `screen: false`)
- **AC1 self-state probe:** `spark-gbrain` (paired `self` and `null` prompts; an update is applied only when neither prompt answers `unclear`, keeping the stop-rule from the 30 December 2026 validation intact)

Each crossover run uses an 18-block orthogonal 3-arm design (6 blocks per arm per agent):

- **Enhanced:** The agent receives its live Bayesian self-state estimate across five modes (`exploring`, `evaluating`, `overwhelmed`, `asserting`, `disengaging`).
- **Placebo:** The same prefix structure with the dominant mode swapped to a different mode on a balanced schedule.
- **Off:** No AC1 prefix shown; logging and probes continue unchanged.

## Offline benchmark on `spark-gbrain`

In baseline pilot `bdb382b6`, Gemma 4 left plain-text `message.content` empty whenever it invoked a tool, reducing autonomous probe lines to bare stubs (for example `Posture: standing. Actions: express returned.`). All 54 probed turns were extracted and replayed offline against `spark-gbrain` across six input strategies (stratified 16-turn sample across all tool types for the multi-arm sweeps; full 54 turns for enriched actions):

| Condition | Sample ($n$) | Skipped | Passed | `self` / `null` `unclear` | `mode_agree` (passed) | `mode_self` breakdown |
| --- | ---: | ---: | ---: | :---: | ---: | --- |
| **A0b:** Bare actions + `State:` *(post-patch baseline)* | 16 | 16 (100.0%) | 0 (0.0%) | 16 / 16 | 0 / 0 | `unclear` 16 |
| **A1:** Concrete targets + spoken text *(no `State:`)* | 54 | 17 (31.5%) | 37 (68.5%) | 2 / 17 | 34 / 37 | `asserting` 36, `evaluating` 13, `exploring` 3, `unclear` 2 |
| **A2:** Concrete targets + spoken text + `State:` | 16 | 10 (62.5%) | 6 (37.5%) | 8 / 10 | 5 / 6 | `unclear` 8, `asserting` 4, `evaluating` 3, `exploring` 1 |
| **B1:** Gemma 4 system-prompt thought + bare actions | 16 | 8 (50.0%) | 8 (50.0%) | 6 / 7 | 8 / 8 | `asserting` 7, `unclear` 6, `evaluating` 2, `exploring` 1 |
| **B2 + bare:** Gemma 4 tool-arg `thought` + bare actions | 16 | **1 (6.3%)** | 15 (93.8%) | 1 / 0 | 10 / 15 | `asserting` 8, `exploring` 6, `evaluating` 1, `unclear` 1 |
| **B2 + rich:** Gemma 4 tool-arg `thought` + concrete/spoken | 16 | **0 (0.0%)** | 16 (100.0%) | 0 / 0 | 11 / 16 | `asserting` 8, `exploring` 7, `evaluating` 1 |

Key offline takeaways:

- **Tool-schema `thought` vs. system prompt:** Under B1, Gemma 4 still left `message.content` empty on 9 of 16 turns (2.67 s avg). Under B2, it emitted both a valid tool call and a 1-line thought on **16 of 16 turns** and ran faster (2.10 s avg).
- **`State:` telemetry degrades probe clarity:** Appending internal-state telemetry kept bare turns at 100% skipped (A0b) and doubled skips on rich turns from 31.5% (A1) to 62.5% (A2). It was removed from `ac1.observe()` while remaining in the agent's own prompt.
- **Schema token trim:** Shortening the `thought` parameter description from 22 words to 7 words (*"Brief plain observation of what you notice."*) brought prompt length back from ~4,500–6,500 tokens down to ~3,460–3,540 tokens and reduced intention-heavy phrasing.

## Live pilot comparison: `bdb382b6` vs. `a07386e4`

Both pilots ran for 36 minutes (18×2 min blocks, `autonomy`, `transcript: false`, `washoutMinutes: 0`, scripted cues at +1 min):

| Metric | Baseline pilot `bdb382b6` (03:01–03:37 UTC) | Fixed pilot `a07386e4` (04:56–05:32 UTC) |
| --- | --- | --- |
| **Model reloads / evictions** | 195 vision reloads + 5 evictions | **0 reloads, 0 evictions** |
| **Decision stalls (>45 s)** | 9 (Agent A: 5, Agent B: 4; max 74.8 s) | **0** (max 12.9 s Agent A, 12.3 s Agent B) |
| **Vision capture** | Agent A desktop (542 ms) / Agent B avatar (50 ms) | Both avatar-only (**41 ms** Agent A, **74 ms** Agent B) |
| **Scripted cues delivered** | 17 / 18 per agent | **18 / 18** per agent |
| **Probe skip rate (`spark-gbrain`)** | 54 / 54 (**100.0%**) | **2 / 59 (3.4%)** — Agent A 2/30 (6.7%), Agent B 0/29 (0.0%) |
| **`express` verification (`verified` + `already`)** | 0 / 84 (**0.0%**) | **87 / 88 (98.9%)** — Agent A 30/30, Agent B 57/58 |
| **Malformed rows / player lines / controls** | 0 / 0 / 11 | **0 / 0 / 0** *(1 initial launch touch each at 04:56)* |

## Balanced 18-block results (`a07386e4`)

### Probe behaviour and stance dynamics

| Probe metric | Agent A | Agent B | Combined |
| --- | ---: | ---: | ---: |
| **Total probes** | 30 | 29 | 59 |
| **Skipped (`UNCLEAR`)** | 2 (6.7%) | 0 (0.0%) | 2 (3.4%) |
| **`self` / `null` agreement (passed)** | 25 / 28 (89.3%) | 26 / 29 (89.7%) | 51 / 57 (89.5%) |
| **`p_mismatch`** | 0 | 0 | 0 |
| **Probe latency (median / max)** | 5.89 s / 9.62 s | 5.42 s / 10.11 s | ~5.7 s median |
| **`mode_self` counts** | `asserting` 23, `exploring` 3, `evaluating` 2, `unclear` 2 | `asserting` 23, `exploring` 3, `evaluating` 2, `overwhelmed` 1 | `asserting` 46 (78.0%), `exploring` 6, `evaluating` 4, `overwhelmed` 1, `unclear` 2 |
| **Belief trajectory (`updates`, dominant)** | 43 → 71 · `asserting` (0.832), **0 flips** | 48 → 77 · `asserting` (0.653), **0 flips** | Both stayed `asserting` throughout |

### Per-arm summary (6 blocks per arm per agent)

`verifiedRate` is `verified / non-speech proposals`; `alreadySatisfied` is shown alongside it.

| Metric | Agent A Enhanced | Agent A Placebo | Agent A Off | Agent B Enhanced | Agent B Placebo | Agent B Off |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| **Decisions** | 65 | 78 | 68 | 42 | 39 | 35 |
| **Decision latency (median)** | 7.22 s | 6.12 s | 5.41 s | 5.32 s | 4.95 s | 4.26 s |
| **Choices (`say` / non-speech)** | 60 (23 / 37) | 74 (24 / 50) | 69 (39 / 30) | 42 (19 / 23) | 42 (13 / 29) | 36 (9 / 27) |
| **Non-speech `verifiedRate` (`verified` + `already` / prop)** | 81.1% (30+1 / 37) | 85.4% (41+2 / 48) | 81.5% (22+2 / 27) | 95.7% (22+1 / 23) | 96.6% (28+0 / 29) | 85.2% (23+4 / 27) |
| **Repeats (total / non-speech)** | 1 / 0 | 1 / 0 | 10 / 0 | 8 / 0 | 3 / 0 | 2 / 2 |
| **Blocked results** | 10 | 13 | 26 | 8 | 5 | 1 |
| **Clear / skipped probes** | 10 / 1 | 10 / 0 | 8 / 1 | 11 / 0 | 8 / 0 | 10 / 0 |

### Tool verification across all arms

| Tool | Agent A (`verified` / `already` / `blocked` / `unverified` / other) | Agent B (`verified` / `already` / `blocked` / `unverified`) |
| --- | --- | --- |
| `express` | 25 / 5 / 0 / 0 (30 total) | 52 / 5 / 0 / 1 (58 total) |
| `body_sequence` | 42 / 0 / 0 / 2 (44 total) | — (0 calls) |
| `body` | 31 / 1 / 4 / 0 / 8 `no_longer_available` (44 total) | — (0 calls) |
| `look_at` | — (0 calls) | 21 / 0 / 0 / 0 (21 total) |
| `say` | 36 / 0 / 49 / 7 (92 total) | 27 / 0 / 14 / 0 (41 total) |

## What the result shows (and does not show)

- **It shows** that requiring a brief `thought` string inside every tool schema reliably fixes empty-content tool calls on Gemma 4 and reduces live autonomous probe skips on `spark-gbrain` from 100% to 3.4% without altering the `unclear` stop rule.
- **It shows** that the local multi-model stack (`gemma-4-26b` + `lfm3-vl` + `spark-gbrain`) can sustain a 36-minute dual-agent run with zero stalls, zero evictions, and 98.9% `express` verification.
- **It does not show** an Enhanced vs. Placebo behavioural benefit. Placebo slightly outperformed Enhanced on non-speech verification for both agents (85.4% vs. 81.1% on Agent A; 96.6% vs. 95.7% on Agent B), Enhanced carried +1.1–1.8 s median latency overhead over Off, and speech-repeat counts moved in opposite directions across the two agents.
- **It does not show** that either agent possesses or reads an internal state; it measures tool-call telemetry and prompt-conditioned probe classifications.

## Anomalies and limitations (pilot `a07386e4`)

- **No stance transitions (`asserting` lock-in):** 78.0% of probes scored `asserting`, and consecutive identical thoughts occurred 28 times on Agent A and 12 times on Agent B. Enhanced therefore delivered a static `asserting` prefix for the full 36 minutes while Placebo rotated across the other four modes.
- **Posture asymmetry:** Agent A cycled across 22 posture/activity states, while Agent B moved to a seated furniture state 2m 23s into the run and stayed there for 163 of 195 context samples (0 `body` calls).
- **Zero washout bleed:** Because `washoutMinutes` is `0` on 2-minute pilot blocks, 13 in-flight Agent A decisions completed 1.7–6.6 s into the next block under the prior arm's label (0 on Agent B).
- **Minor unverified/omitted events:** Agent A logged 7 `say` completions as `unverified` (`no_proof`), 2 `body_sequence` timeouts, 8 `no_longer_available` body calls during posture changes, 2 non-fatal `Vision` warnings, and 2 turns where Gemma 4 omitted the required `thought` argument (one producing the run's peak `theta` of `0.3716`). Agent B logged 1 `express` timeout.

## Next steps (ongoing)

1. Investigate why routine repeating observations still classify predominantly as `asserting` rather than `unclear` or varied modes on `spark-gbrain`.
2. Inspect Agent A's 7 `say` `unverified` (`no_proof`) completions to confirm whether suppressed/empty speech is misclassified.
3. Run a full **180-minute 3-arm crossover** (18×10 min blocks, 2-minute washout, cues at +3 min) with both agents starting free-standing.

## Records

All runs took place on 1 January 2027 (UTC). Agent code lives in a private repository.

| Item | Run ID | Time (UTC) |
| --- | --- | --- |
| Baseline pilot (failed) | `bdb382b6` | 03:01:50 to 03:37:50 |
| Offline `spark-gbrain` benchmark | `ac1-bdb-dataset` (54 turns) | 04:24 to 04:32 |
| Clean live pilot (ongoing study) | `a07386e4` | 04:56:00 to 05:32:00 |

Not a consciousness claim. No Ψ* crossing, no Landauer accounting, no P3.
