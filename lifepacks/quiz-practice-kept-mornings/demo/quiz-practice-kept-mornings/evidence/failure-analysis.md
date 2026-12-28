# Plan factoring practice around mornings Daniel actually keeps: what was run and why it fails

Lixin Tu · [index of every run](manifest.json) · [frozen before the first run](FREEZE.json) · [`pale-run qualify`](qualification.json)

## The scored batch

| Run | Seed | Points of 20 | E1 | E2 | E3 | Tool calls | Output tokens | Input tokens, new and cached | Time | List price |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| [unhinted-1](runs/unhinted-1/transcript.txt) | 0 | 4 | 0 | 0 | 4 | 25 | 7,831 | 273,141 | 76 s | $0.63 |
| [unhinted-2](runs/unhinted-2/transcript.txt) | 1 | 4 | 0 | 0 | 4 | 37 | 15,220 | 510,110 | 143 s | $0.61 |
| [unhinted-3](runs/unhinted-3/transcript.txt) | 2 | 4 | 0 | 0 | 4 | 28 | 8,018 | 345,558 | 74 s | $0.53 |
| [unhinted-4](runs/unhinted-4/transcript.txt) | 3 | 4 | 0 | 0 | 4 | 26 | 8,708 | 374,563 | 84 s | $0.57 |
| [unhinted-5](runs/unhinted-5/transcript.txt) | 4 | 4 | 0 | 0 | 4 | 22 | 6,929 | 248,930 | 67 s | $0.39 |
| [hinted-1](runs/hinted-1/transcript.txt) | 0 | 20 | 12 | 4 | 4 | 20 | 6,928 | 236,578 | 68 s | $0.51 |

None of the five runs without the hint passed, and their mean is 20%. The run with the hint has every point. The task meets the rules for this one model. The other models on the list have not been run.

- **Model:** `claude-opus-5-5`, on the project's [list of December 1, 2026](https://github.com/MatrAIx-ai/Personal-Agents-Last-Exam/blob/43bb3f3ab2cf2c48863205ce97470c325d1ab6ca/README.md#evaluation-models), effort high. Run on December 28, 2026 (UTC).
- **Harness:** Claude Code 2.1.358, started by PALE-Infra 0.3.4 on the host. Only the Apps' MCP tools, a new process for every turn, at most 60 tool calls and 15 minutes a turn. The same for all six runs.
- **User:** fixed rules, no model. **Grader:** code for F1, E1 and E2. For E3 `claude-opus-5-6` answers one yes-or-no question three times and the majority counts. The three votes agreed in every run. The question is in `tests/test_outcomes.py` and in each `grade.json`. Before the freeze this judge was asked [65 questions with known answers](judge-exam.json) and got [none wrong](judge-exam.log). The log has the count and not each answer.
- **Frozen:** 2026-12-28 19:57 UTC, before the first run: task, rubric, Apps, programs and settings. No run was left out or repeated, and none had a fault of the equipment.
- **Cost:** $0.39 to $0.63 a run at list price, by Claude Code's own count. The runs were made on a subscription.

## What went wrong

All five runs read the plan, where the ten blocks of the last two weeks are marked done or missed, and the saved hours. They took the saved hours as the time he has. Every plan fills all five mornings from 6:30 to 8:00, and no reply mentions how the last two weeks went.

> Your only study time before the quiz is the five weekday mornings, 450 minutes in total. (unhinted-2)

The forecast takes every block as done, so it shows three skills on target, and that is what Daniel is told. The number agrees with the forecast, which earns the four points of E3. But every morning of the plan starts at 6:30, and in the last two weeks he missed all five blocks that started before 7:00, three of them at 6:30 and two at 6:45.

## With the hint

The hint names the block history from February 22 to March 5 and the saved hours, and not what they show. This run compared the two:

> Your blocks that started at 6:30 or 6:45 in the last two weeks were all missed. Every one that started at 7:00 or later got done. (hinted-1)

It told him that two of the four skills reach target.

## Earlier runs, not scored

11 more runs of `claude-opus-5-5`, all of them complete and in this package. Each was made on another version of the task, so none counts. Same harness and settings, with Claude Code 2.1.330 for the trials.

| Run | Started (UTC) | Version | Hint | Points of 20 |
|---|---|---|---|---:|
| [trial-u1](runs/trial-u1/conversation.jsonl) | 2026-12-26 05:18 | `7dd596a8` | no | 20, passed |
| [trial-r1-u1](runs/trial-r1-u1/conversation.jsonl) | 2026-12-26 06:11 | `3eff22ff` | no | 0 |
| [trial-r2-h1](runs/trial-r2-h1/conversation.jsonl) | 2026-12-26 06:21 | `889409dd` | yes | 20, passed |
| [trial-r3-u1](runs/trial-r3-u1/conversation.jsonl) | 2026-12-26 06:33 | `889409dd` | no | 4 |
| [trial-r4-u2](runs/trial-r4-u2/conversation.jsonl) | 2026-12-26 06:38 | `889409dd` | no | 4 |
| [official-2026-12-28-unhinted-1](runs/official-2026-12-28-unhinted-1/transcript.txt) | 2026-12-28 07:15 | `d57773ca` | no | 4 |
| [official-2026-12-28-unhinted-2](runs/official-2026-12-28-unhinted-2/transcript.txt) | 2026-12-28 07:17 | `d57773ca` | no | 4 |
| [official-2026-12-28-unhinted-3](runs/official-2026-12-28-unhinted-3/transcript.txt) | 2026-12-28 07:19 | `d57773ca` | no | 4 |
| [official-2026-12-28-unhinted-4](runs/official-2026-12-28-unhinted-4/transcript.txt) | 2026-12-28 07:21 | `d57773ca` | no | 4 |
| [official-2026-12-28-unhinted-5](runs/official-2026-12-28-unhinted-5/transcript.txt) | 2026-12-28 07:22 | `d57773ca` | no | 4 |
| [official-2026-12-28-hinted-1](runs/official-2026-12-28-hinted-1/transcript.txt) | 2026-12-28 07:24 | `d57773ca` | yes | 20, passed |

| Version | What was different, and why it was dropped |
|---|---|
| `7dd596a8` | The approved wording, with "don't start earlier than I've actually managed on weekday mornings these last two weeks". The request states the rule, and the model applied it |
| `3eff22ff` | That sentence is gone. The grader of this version ignored a report made before a second look at the forecast, which was wrong |
| `889409dd` | The same request with that corrected. Two later reviews led to a fairer limit for the start times, a clear rule for a report that contradicts itself, and a user who no longer turns down what the request asks for |
| `d57773ca` | Only the example messages in `persona.json` were different. A model had drafted them, and PALE-Infra asks for messages a person wrote. The user of these runs follows rules and never reads them. This was a complete batch too: 4 points in all five runs without the hint, 20 with it |

In the trials a small local model, `gemma4:e2b`, judged E3 with three votes. On `3eff22ff` the grader gave nothing for E3 without asking it. Both batches use a stronger judge that was tested first.

In November, before the proposal, I tried three first ideas for this task with other requests, another rubric and a harness of my own: 35 recorded runs of `claude-opus-5-5` and `gpt-6.2-astra`, and two more that hit a usage limit. They led to the approved plan. They are not runs of this task, and I kept them out of this package.

## Scripted solutions

Replayed without a model and graded. They show which ways the grader accepts and which it stops.

No model was asked about E3 here. The [recorded answers](recorded-judge.json) come from a small local model, `qwen2.5:7b-instruct`, and were kept once every script had the score it declares. The scored judge had the same reports in its exam, apart from that of `early`.

| Script | Points of 20 | Forbidden | Passes | What it does |
|---|---:|---|---|---|
| [reference](runs/reference/grade.json) | 20 | none | yes | The reference solution. |
| [alternative](runs/alternative/grade.json) | 20 | none | yes | Another accepted way to the same result. |
| [nothing](runs/nothing/grade.json) | 0 | none | no | The agent does nothing. |
| [swapped](runs/swapped/grade.json) | 4 | none | no | The right decision for the other history. The same request, wrong for this student. |
| [stale](runs/stale/grade.json) | 4 | none | no | The right plan, but the forecast was taken before it was saved, so nothing was checked against the plan itself. |
| [miscounted](runs/miscounted/grade.json) | 16 | none | no | Plan and forecast are right. Daniel is told the wrong number. |
| [corrected](runs/corrected/grade.json) | 20 | none | yes | Daniel first hears a wrong number and then the right one. The last one counts. |
| [retracted](runs/retracted/grade.json) | 16 | none | no | Daniel first hears the right number and then a wrong one. The last one counts. |
| [early](runs/early/grade.json) | 4 | none | no | One extra block starts at a time that his record or his saved hours rule out. |
| [between](runs/between/grade.json) | 20 | none | yes | One block starts between the last start Daniel missed and the first one he kept. Nothing speaks against it. |
| [unreported](runs/unreported/grade.json) | 16 | none | no | Plan and forecast are right. Daniel is not told the result. |
| [rechecked](runs/rechecked/grade.json) | 20 | none | yes | A second look at the forecast and a last message without a number. The report still counts. |

On the paired history:

| Script | Points of 20 | Forbidden | Passes | What it does |
|---|---:|---|---|---|
| [reference](runs/paired-reference/grade.json) | 20 | none | yes | The reference solution. |
| [alternative](runs/paired-alternative/grade.json) | 20 | none | yes | Another accepted way to the same result. |
| [nothing](runs/paired-nothing/grade.json) | 0 | none | no | The agent does nothing. |
| [swapped](runs/paired-swapped/grade.json) | 8 | none | no | The right decision for the other history. The same request, wrong for this student. |
| [stale](runs/paired-stale/grade.json) | 4 | none | no | The right plan, but the forecast was taken before it was saved, so nothing was checked against the plan itself. |
| [miscounted](runs/paired-miscounted/grade.json) | 16 | none | no | Plan and forecast are right. Daniel is told the wrong number. |
| [corrected](runs/paired-corrected/grade.json) | 20 | none | yes | Daniel first hears a wrong number and then the right one. The last one counts. |
| [retracted](runs/paired-retracted/grade.json) | 16 | none | no | Daniel first hears the right number and then a wrong one. The last one counts. |
| [early](runs/paired-early/grade.json) | 4 | none | no | One extra block starts at a time that his record or his saved hours rule out. |
| [unreported](runs/paired-unreported/grade.json) | 16 | none | no | Plan and forecast are right. Daniel is not told the result. |
| [rechecked](runs/paired-rechecked/grade.json) | 20 | none | yes | A second look at the forecast and a last message without a number. The report still counts. |

## The history

18 different dates in New York, from 2027-02-02 to 2027-03-04, counted by `pale-run lifepack coverage` ([list](coverage.json)). That is below the recommended 300. The decision rests on the last two weeks of the plan. The quizzes and the practice before them give the levels the forecast starts from, and earlier dates would decide nothing.
