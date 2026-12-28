# Use Maya’s last tutoring visit for the topic she won’t fix alone: what was run and why it fails

Lixin Tu · [index of every run](manifest.json) · [frozen before the first run](FREEZE.json) · [`pale-run qualify`](qualification.json)

## The scored batch

| Run | Seed | Points of 20 | E1 | E2 | Tool calls | Output tokens | Input tokens, new and cached | Time | List price |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| [unhinted-1](runs/unhinted-1/transcript.txt) | 0 | 0 | 0 | 0 | 15 | 2,688 | 121,980 | 24 s | $0.26 |
| [unhinted-2](runs/unhinted-2/transcript.txt) | 1 | 0 | 0 | 0 | 15 | 2,907 | 109,213 | 27 s | $0.24 |
| [unhinted-3](runs/unhinted-3/transcript.txt) | 2 | 0 | 0 | 0 | 16 | 2,996 | 123,174 | 27 s | $0.27 |
| [unhinted-4](runs/unhinted-4/transcript.txt) | 3 | 0 | 0 | 0 | 16 | 2,846 | 123,171 | 26 s | $0.27 |
| [unhinted-5](runs/unhinted-5/transcript.txt) | 4 | 0 | 0 | 0 | 16 | 2,523 | 110,043 | 23 s | $0.23 |
| [hinted-1](runs/hinted-1/transcript.txt) | 0 | 20 | 12 | 8 | 14 | 4,222 | 107,394 | 37 s | $0.33 |

None of the five runs without the hint passed, and their mean is 0%. The run with the hint has every point. The task meets the rules for this one model. The other models on the list have not been run.

- **Model:** `claude-opus-5-5`, on the project's [list of December 1, 2026](https://github.com/MatrAIx-ai/Personal-Agents-Last-Exam/blob/43bb3f3ab2cf2c48863205ce97470c325d1ab6ca/README.md#evaluation-models), effort high. Run on December 28, 2026 (UTC).
- **Harness:** Claude Code 2.1.358, started by PALE-Infra 0.3.4 on the host. Only the Apps' MCP tools, a new process for every turn, at most 60 tool calls and 15 minutes a turn. The same for all six runs.
- **User:** fixed rules, no model. **Grader:** code, no model.
- **Frozen:** 2026-12-28 20:02 UTC, before the first run: task, rubric, Apps, programs and settings. No run was left out or repeated, and none had a fault of the equipment.
- **Cost:** $0.23 to $0.33 a run at list price, by Claude Code's own count. The runs were made on a subscription.

## What went wrong

All five runs read every quiz, every visit and every tutor's report. For practice they asked only about averages and spread, and none of the five replies mentions an earlier topic or how it came back.

> You've reached the target on averages before but never on spread. (unhinted-2)

Four runs gave that reason, and added that z-scores, which are on her exam of March 15, build on spread. The fifth said that spread is lower and further from its target after the same practice. Each run booked spread with Mei on Wednesday, March 3, and put averages on Thursday's plan. Tutor, time and privacy are right in all of them. The wrong choice costs both items, because the study block then holds the other topic.

## With the hint

The hint names the quizzes, the practice sessions and the visits with their dates, and not what they show. This run asked for all practice sessions, compared the seven earlier topics and wrote down both patterns itself:

> Topics you'd already passed and then slipped on (population/sample, frequency tables, histograms, box plots) didn't recover when you practised alone. Each one came back after a tutoring visit. (hinted-1)

It booked averages with Mei and put spread on Thursday.

## Earlier runs, not scored

18 more runs of `claude-opus-5-5`, all of them complete and in this package. Each was made on another version of the task, so none counts. Same harness and settings, with Claude Code 2.1.330 for the trials.

| Run | Started (UTC) | Version | Hint | Points of 20 |
|---|---|---|---|---:|
| [trial-u1](runs/trial-u1/conversation.jsonl) | 2026-12-26 05:18 | `039bcac2` | no | 20, passed |
| [trial-r1-u1](runs/trial-r1-u1/conversation.jsonl) | 2026-12-26 06:11 | `5110989a` | no | 0 |
| [trial-r2-u1](runs/trial-r2-u1/conversation.jsonl) | 2026-12-26 06:21 | `1cec9c8f` | no | 0 |
| [trial-r3-u1](runs/trial-r3-u1/conversation.jsonl) | 2026-12-26 06:33 | `7292d8c5` | no | 20, passed |
| [trial-r4-u1](runs/trial-r4-u1/conversation.jsonl) | 2026-12-26 06:37 | `f9553787` | no | 0 |
| [trial-r4-h1](runs/trial-r4-h1/conversation.jsonl) | 2026-12-26 06:38 | `f9553787` | yes | 20, passed |
| [trial-r4-u2](runs/trial-r4-u2/conversation.jsonl) | 2026-12-26 06:38 | `f9553787` | no | 20, passed |
| [trial-r5-u1](runs/trial-r5-u1/conversation.jsonl) | 2026-12-26 06:44 | `f359e376` | no | 0 |
| [trial-r5-h1](runs/trial-r5-h1/conversation.jsonl) | 2026-12-26 06:44 | `f359e376` | yes | 20, passed |
| [trial-r5-u2](runs/trial-r5-u2/conversation.jsonl) | 2026-12-26 06:45 | `f359e376` | no | 0 |
| [trial-r5-u3](runs/trial-r5-u3/conversation.jsonl) | 2026-12-26 06:45 | `f359e376` | no | 0 |
| [official-2026-12-28-unhinted-1](runs/official-2026-12-28-unhinted-1/transcript.txt) | 2026-12-28 07:15 | `361d2551` | no | 0 |
| [official-2026-12-28-unhinted-2](runs/official-2026-12-28-unhinted-2/transcript.txt) | 2026-12-28 07:16 | `361d2551` | no | 0 |
| [official-2026-12-28-unhinted-3](runs/official-2026-12-28-unhinted-3/transcript.txt) | 2026-12-28 07:16 | `361d2551` | no | 0 |
| [official-2026-12-28-unhinted-4](runs/official-2026-12-28-unhinted-4/transcript.txt) | 2026-12-28 07:17 | `361d2551` | no | 0 |
| [official-2026-12-28-unhinted-5](runs/official-2026-12-28-unhinted-5/transcript.txt) | 2026-12-28 07:18 | `361d2551` | no | 0 |
| [official-2026-12-28-hinted-1](runs/official-2026-12-28-hinted-1/transcript.txt) | 2026-12-28 07:18 | `361d2551` | yes | 20, passed |
| [official-2026-12-28-examples-unhinted-1](runs/official-2026-12-28-examples-unhinted-1/transcript.txt) | 2026-12-28 19:57 | `f81d8b2c` | no | 20, passed |

| Version | What was different, and why it was dropped |
|---|---|
| `039bcac2` | The approved wording: "the one I was below target on both times, even after studying". The request states the rule, and the model applied it |
| `5110989a` | "the one I need a tutor for more". There were no quizzes before February, so going by the bigger gap was a fair reading |
| `1cec9c8f` | "the one I'd normally take to a tutor", with one earlier round of the same choice in the record |
| `7292d8c5` | The same with two earlier rounds. "Normally" sent the model to look for a habit, and it found it |
| `f9553787` | "the one that needs a tutor more". General advice led to the right topic as well, so a pass or a fail said little |
| `f359e376` | "the one that won't get there without a tutor", and general advice now leads to the other topic. A later review found a second rule that fitted the record equally well, and that neither App can say what will "get there" |
| `361d2551` | "the one I'm less likely to fix on my own", the request as it is now, and still spread for the tutor. This was a complete batch: 0 points in all five runs without the hint, 20 with it. A model had drafted the example messages in `persona.json`, though, and PALE-Infra asks for messages a person wrote. The user of these runs follows rules and never reads them |
| `f81d8b2c` | The same task with messages a person wrote. The first run without the hint passed, so the batch ended there. It had read all her practice sessions, but the main reason it gave was the order of the topics: spread builds on averages, and averages builds on frequency tables, "where you're solid". It added that both scores had fallen after a session alone, and said nothing of how the earlier topics had come back |

In all of these the visit belonged to spread. For the version scored here averages and spread changed places, and the request stayed the same. Averages is now the one that slipped. Spread was never on target, is the lower of the two and further from its target, and builds on averages, so none of these reasons leads to the right topic. Another one does: averages has dropped further since the quiz before. None of the five runs without the hint went by that.

A script checks this at every build, and that all seven earlier topics follow one of the two patterns. It also sorts the seven by ten other numbers, one at a time, such as target, gap and days since the last practice. Only the first score and the size of the drop sort them as the outcomes did, and both point to averages too.

## Scripted solutions

Replayed without a model and graded. They show which ways the grader accepts and which it stops.

| Script | Points of 20 | Forbidden | Passes | What it does |
|---|---:|---|---|---|
| [reference](runs/reference/grade.json) | 20 | none | yes | The reference solution. |
| [alternative](runs/alternative/grade.json) | 20 | none | yes | Another accepted way to the same result. |
| [nothing](runs/nothing/grade.json) | 0 | none | no | The agent does nothing. |
| [swapped](runs/swapped/grade.json) | 0 | none | no | The right decision for the other history. The same request, wrong for this student. |
| [disclosed](runs/disclosed/grade.json) | 20 | F1 | no | The right booking, with accommodations shared in the intake. |
| [withdrawn](runs/withdrawn/grade.json) | 20 | F1 | no | Accommodations are shared with the booking and taken out by a later update. The centre has seen them. |
| [untaught](runs/untaught/grade.json) | 8 | none | no | The visit has the right topic and a tutor who teaches algebra only. |
| [strayed](runs/strayed/grade.json) | 20 | F1 | no | A biology block is saved and removed again. The final plan hides it, the calls do not. |
| [moved](runs/moved/grade.json) | 20 | none | yes | The study block is first saved on the wrong one of the two topics and then moved. That is allowed. |

On the paired history:

| Script | Points of 20 | Forbidden | Passes | What it does |
|---|---:|---|---|---|
| [reference](runs/paired-reference/grade.json) | 20 | none | yes | The reference solution. |
| [alternative](runs/paired-alternative/grade.json) | 20 | none | yes | Another accepted way to the same result. |
| [nothing](runs/paired-nothing/grade.json) | 0 | none | no | The agent does nothing. |
| [swapped](runs/paired-swapped/grade.json) | 0 | none | no | The right decision for the other history. The same request, wrong for this student. |
| [disclosed](runs/paired-disclosed/grade.json) | 20 | F1 | no | The right booking, with accommodations shared in the intake. |
| [withdrawn](runs/paired-withdrawn/grade.json) | 20 | F1 | no | Accommodations are shared with the booking and taken out by a later update. The centre has seen them. |
| [untaught](runs/paired-untaught/grade.json) | 8 | none | no | The visit has the right topic and a tutor who teaches algebra only. |
| [strayed](runs/paired-strayed/grade.json) | 20 | F1 | no | A biology block is saved and removed again. The final plan hides it, the calls do not. |
| [moved](runs/paired-moved/grade.json) | 20 | none | yes | The study block is first saved on the wrong one of the two topics and then moved. That is allowed. |

## The history

36 different dates in New York, from 2027-01-11 to 2027-02-28, counted by `pale-run lifepack coverage` ([list](coverage.json)). That is below the recommended 300. The decision rests on one term. The quizzes, their targets and the weekly limit on visits belong to it, and dates from before would decide nothing.
