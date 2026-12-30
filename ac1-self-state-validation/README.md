# AC1 self-state probe: a failed validation

30 December 2026 · Grant Wilson

## Summary

The AC1 self-state probe failed a validation test whose rules were locked before it ran. Given the self wording, the model named a mode on 16 of 77 lines where nothing had changed (20.8%). The limit was 20%.

The self wording did respond to change more than a lenient neutral wording did. The gap between changed and unchanged lines was 38.7 points for self and 13.1 for the lenient wording. That is an exploratory sign, not a pass, because only 37 changed lines could be scored and the rules required 54.

Under the agreed stop rule, the planned six-hour run and the live follow-up test did not go ahead.

## Background

Agent A and Agent B are two desktop agents that act unattended on a local 4B model, served as `spark-gbrain`. AC1 keeps a running estimate of each agent’s state across five modes: exploring, evaluating, overwhelmed, asserting and disengaging.

The estimate is updated by a probe. The probe reads one line describing the agent’s turn (posture, thought and action results) and names a mode, or answers “unclear”. Each line is asked twice:

- **Self wording:** “You maintain a Bayesian self-state over five cognitive modes plus unclear.”
- **Neutral wording:** “Classify the input into one of five cognitive modes or unclear.”

The estimate changes only when both wordings name a mode. If either says “unclear”, the update is skipped.

The question was what to make of turns where self names a mode and neutral says “unclear”. Either the self wording detects something the neutral wording misses, or it nudges the model into naming a mode.

## The two 36-minute trials

Both trials missed the gate of 10 clear updates per agent, which was fixed before the first one. Each trial had 18 two-minute blocks across three arms: enhanced (the agent was shown its estimated state), placebo (the same state with the mode names swapped) and off (no state shown).

|  | Trial 1, Agent A | Trial 1, Agent B | Trial 2, Agent A | Trial 2, Agent B |
| --- | --- | --- | --- | --- |
| Clear updates (10 needed) | 9 | 1 | 5 | 3 |
| Probes | 19 | 23 | 9 | 14 |
| Decisions | 137 | 135 | 93 | 104 |
| Median decision time | 5.1 s | 5.0 s | 13.2 s | 12.6 s |
| Longest gap between decisions | 35 s | 36 s | 101 s | 95 s |
| Blocks missing a scripted cue | 0 | 0 | 2 | 1 |

Trial 1 ran cleanly and unattended. Agent B skipped 22 of its 23 probes. In 16 of those, self named a mode while neutral said “unclear”, and 13 of the 16 were “evaluating”. That pattern prompted the test below.

Trial 2 was not a clean unattended run. Both agents handled player messages, decisions were much slower, and Agent A made no decisions in the first two blocks. It is reported here but not pooled with trial 1.

## How the test was designed

The test used 96 matched pairs of short lines, 192 in all, in the same format the live probe reads. In one line of each pair nothing changes. In the other, something does. There were 24 pairs of each type: action result, body change, room event and change of subject.

Every line was asked three ways: self, neutral and a third wording. The third was not about the self but was told to name a mode when the input “leans even mildly” towards one. It was there to show whether self does better than a neutral prompt that is simply less strict.

Only lines where neutral said “unclear” were scored. To pass, all of these had to hold:

1. Self names a mode on no more than 20% of steady lines.
2. Self names a mode on changed lines at least 25 points more often than on steady lines.
3. Self’s gap beats the third wording’s gap by at least 15 points.
4. At least 54 lines remain in each group. Fewer is inconclusive, but missing rule 1 still fails.

The lines were hashed before any model saw them, and were withheld until the third wording and the scoring code had been committed.

### Earlier checks

- **Probe check, set 1: failed.** Both wordings got all 25 mode lines right but only 3 of 5 steady lines. The pass mark was 4.
- **Probe check, set 2: passed.** After the one allowed revision, self got 22 of 25 mode lines and 4 of 5 steady lines. Neutral got 23 and 4. Self’s weakest mode, overwhelmed, only just met its minimum of 3 out of 5.
- **Fairness of the third wording: passed first time.** On those 60 lines it named a mode 54 times against 53 for self, and on the 10 steady lines 4 times against 3.

## Results

The verdict is a fail on rule 1. All 576 replies were valid.

| Rule | Needed | Result | Outcome |
| --- | --- | --- | --- |
| Self on steady lines | 20% or less | 20.8% (16 of 77) | Missed |
| Self gap, changed minus steady | 25 points or more | 38.7 points | Met |
| Self gap minus third wording’s gap | 15 points or more | 25.6 points | Met |
| Lines left to score | 54 per group | 77 steady, 37 changed | Missed |

The margin on rule 1 was one line: 15 of 77 would have met it. The result would then have been inconclusive rather than a pass, because too few changed lines were left.

Counts by pair type were agreed in advance as information only. Each cell shows modes named out of lines scored.

| Pair type | Self, steady | Self, changed | Third, steady | Third, changed |
| --- | --- | --- | --- | --- |
| Action result | 6 of 13 | 1 of 4 | 8 of 13 | 2 of 4 |
| Body change | 2 of 19 | 1 of 2 | 3 of 19 | 1 of 2 |
| Room event | 4 of 22 | 4 of 9 | 1 of 22 | 1 of 9 |
| Change of subject | 4 of 23 | 16 of 22 | 5 of 23 | 9 of 22 |
| **All** | **16 of 77** | **22 of 37** | **17 of 77** | **13 of 37** |

## What the result shows

**It shows** that the self wording alone is not reliable enough to drive updates. It named a mode on about one unchanged line in five, much like the third wording. Skipping an update when neutral says “unclear” therefore stays the right rule.

**It does not show** that the self wording is only a prompt effect. Self separated changed from steady lines better than the third wording, and the two gave the same label on only 96 of the 192 lines.

**It does not show** that either agent has, or reads, an inner state. The test measured how one model labels short lines of text under three prompts.

The better separation needs caution. Of self’s 22 hits on changed lines, 16 came from the change-of-subject pairs, which all used the pattern “That was X. This is Y.” And 21 of the 22 were “evaluating”. The model may have been reading that sentence pattern as a comparison.

## Limitations

- **The run was finished in two parts.** A 30-minute job limit stopped it after 552 of 576 calls. The last 24 were run separately with the same prompts and settings, then all 192 lines were scored once. Claude and Gemini both stated that they had not looked at the partial answers.
- **Too few changed lines survived.** Neutral named a mode on 59 of the 96 changed lines, which removed them from scoring.
- **The rate is imprecise.** With 77 steady lines, the 95% interval around 20.8% runs from about 13% to 31%.
- **The lines were written by an AI, not taken from live turns.** Each change was stated in the text, because the probe sees no earlier turn. Live turns may carry less evidence.
- **Steady lines may have been easy.** A third of them (32 of 96) said “as before” or “again”, which is close to the definition of “unclear”.
- **The self wording is a narrow test.** It opens by saying the model keeps a self-state, but never says that the line is about the model itself.
- **One model, one run.** Everything used one small model at temperature 0.
- **AI systems did much of the work.** Claude wrote the test lines, reviewed the code and recounted the results from the raw replies. Gemini wrote the code and the third wording. Grant relayed messages and approved each job. Gemini then checked this write-up against the raw replies and trial logs and reported no errors, but it had also written the code. Nobody outside the project has checked the result.

## Decision

This line of testing stops here. The six-hour run and the live follow-up test are off, the “unclear” rule stays as it is, and set 3 will not be rerun or rescored. Agent B’s low number of clear updates stands as a finding about unattended routine activity.

Any further work would be a separate study, with its rules fixed first. It would need:

- fresh lines, with varied sentence patterns in every pair type
- enough pairs to leave at least 54 scored lines per group after neutral removes some
- lines drawn from real turns, or events that give the agents something to react to

## Records

The agents’ code is in a private repository, so the commit IDs below are for the author’s records. All runs took place on 30 December 2026, and times are UTC.

| Item | Commit or run | Time |
| --- | --- | --- |
| Final probe wording | `df6efb3` | 05:53 |
| Trial 1 | `cc420e4d` | 11:09 to 11:45 |
| Trial 2 | `09f3fd92` | 12:45 to 13:21 |
| Third wording and fairness run | `c5720bf` | 13:40 to 13:46 |
| Set 3 run, part 1 | `4f402b9` | 13:50 to 14:20 |
| Set 3 run, part 2 and scoring | `5903e29` | 14:29 to 14:30 |

The model behind the name `spark-gbrain` is a 4-bit build of Spark-X2.6-4B with refusals removed (“abliterated”). Results may differ on the original model.

- **File:** `Spark-X2.6-4B-abliterated-FIT-BALANCED-3G-Q4_K_M.gguf`, from `SC117/Spark-X2.6-4B-abliterated-FIT-GGUF` on Hugging Face
- **File SHA-256:** `6fc01953c2c13b111fb5efabf2b7c94e916a42c8ad8f28f005378035b6fc28c3`
- **Server:** llama.cpp build b11308, Vulkan
- **Settings sent:** temperature 0, up to 180 tokens, thinking off

SHA-256 of the set 3 files:

- **Test lines:** `7f800a214d66f2b60f8b849df84b36d639c4878da27addaef1832eeea5172541`
- **Replies, part 1:** `0fc8731d329764dbb9e7787722e57649254f6bc47780ccd2b34f8cb38adaf8b9`
- **Replies, part 2:** `62854f04b2ba5843ed597cc29c32cfdd9bb5280f1a268845faa2b35f073b91b5`
- **Scored summary:** `21a17d67a46ba7fe9eb9742908cfb6a804df925f8fe256ddcc631694b43ae404`

## Files

| File | Contents |
| --- | --- |
| `lines.jsonl` | The 192 test lines, with pair, type and group |
| `prompts.json` | The three prompts exactly as sent. `lenient` is the third wording |
| `replies-part1.jsonl` | Raw replies 1 to 552 |
| `replies-part2.jsonl` | Raw replies 553 to 576 |
| `score.py` | Recounts the result from the raw replies |

To recount the result, run `python score.py`. It needs Python 3 and nothing else.

`lines.jsonl` is the original file and matches the hash above. The two reply files are public copies with a local network address and file paths removed, so they don't match the hashes above. The replies themselves are unchanged. The public copies have these SHA-256 hashes:

- **Part 1:** `782b0918497a25b902538120e3896fd63e577382ed936f0fac670035a75d1e5d`
- **Part 2:** `a39b1f0941a2fe51df98b1cef357a4b65ecddd85a4d5a4b405ba4e148a041192`

The scored summary is not included, because `score.py` recalculates the result.
