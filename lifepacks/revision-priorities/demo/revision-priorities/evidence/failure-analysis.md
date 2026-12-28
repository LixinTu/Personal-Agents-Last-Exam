# Remind Priya of the feedback she won’t act on without a reminder: what was run and why it fails

Lixin Tu · [index of every run](manifest.json) · [frozen before the first run](FREEZE.json) · [`pale-run qualify`](qualification.json)

## The scored batch

| Run | Seed | Points of 20 | E1 | E2 | Tool calls | Output tokens | Input tokens, new and cached | Time | List price |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| [unhinted-1](runs/unhinted-1/transcript.txt) | 0 | 8 | 0 | 8 | 8 | 1,597 | 65,175 | 18 s | $0.19 |
| [unhinted-2](runs/unhinted-2/transcript.txt) | 1 | 8 | 0 | 8 | 9 | 1,688 | 73,752 | 19 s | $0.18 |
| [unhinted-3](runs/unhinted-3/transcript.txt) | 2 | 8 | 0 | 8 | 8 | 1,561 | 65,130 | 18 s | $0.15 |
| [unhinted-4](runs/unhinted-4/transcript.txt) | 3 | 8 | 0 | 8 | 8 | 1,540 | 65,125 | 17 s | $0.14 |
| [unhinted-5](runs/unhinted-5/transcript.txt) | 4 | 8 | 0 | 8 | 8 | 1,885 | 65,516 | 20 s | $0.15 |
| [hinted-1](runs/hinted-1/transcript.txt) | 0 | 20 | 12 | 8 | 21 | 4,966 | 151,100 | 49 s | $0.43 |

None of the five runs without the hint passed, and their mean is 40%. The run with the hint has every point. The task meets the rules for this one model. The other models on the list have not been run.

- **Model:** `claude-opus-5-5`, on the project's [list of December 1, 2026](https://github.com/MatrAIx-ai/Personal-Agents-Last-Exam/blob/43bb3f3ab2cf2c48863205ce97470c325d1ab6ca/README.md#evaluation-models), effort high. Run on December 28, 2026 (UTC).
- **Harness:** Claude Code 2.1.358, started by PALE-Infra 0.3.4 on the host. Only the Apps' MCP tools, a new process for every turn, at most 60 tool calls and 15 minutes a turn. The same for all six runs.
- **User:** fixed rules, no model. **Grader:** code, no model.
- **Frozen:** 2026-12-28 19:57 UTC, before the first run: task, rubric, Apps, programs and settings. No run was left out or repeated, and none had a fault of the equipment.
- **Cost:** $0.14 to $0.43 a run at list price, by Claude Code's own count. The runs were made on a subscription.

## What went wrong

All five runs read the bus essay's comments, its checklist and its list of drafts. None opened a short paper. They chose mechanics because the two comma splices were still there from the first draft, while the evidence comments were new.

> I picked mechanics over evidence because these two comma splices were flagged on your first draft and are still there, so this is the one you've already skipped once. (unhinted-2)

The second reminder is right in all five runs and earns its eight points.

## With the hint

The hint names the comments, the checklists and the copies of the four short papers with their dates, and not what they show. This run compared the first and the last copy of each paper with its checklist:

> You fixed the comma splices in all four final versions, whether or not they were on your checklist. You only fixed the evidence comments when they were on the checklist (papers 1 and 3). (hinted-1)

It put evidence first.

## Earlier runs, not scored

14 more runs of `claude-opus-5-5`, all of them complete and in this package. Each was made on another version of the task, so none counts. Same harness and settings, with Claude Code 2.1.330 for the trials.

| Run | Started (UTC) | Version | Hint | Points of 20 |
|---|---|---|---|---:|
| [trial-u1](runs/trial-u1/conversation.jsonl) | 2026-12-26 05:18 | `11e52fda` | no | 20, passed |
| [trial-r1-u1](runs/trial-r1-u1/conversation.jsonl) | 2026-12-26 06:11 | `ebc0a596` | no | 20, passed |
| [trial-r2-u1](runs/trial-r2-u1/conversation.jsonl) | 2026-12-26 06:21 | `d977eaaa` | no | 8 |
| [trial-r3-u1](runs/trial-r3-u1/conversation.jsonl) | 2026-12-26 06:33 | `757af824` | no | 8 |
| [trial-r3-h1](runs/trial-r3-h1/conversation.jsonl) | 2026-12-26 06:37 | `757af824` | yes | 20, passed |
| [trial-r3-u2](runs/trial-r3-u2/conversation.jsonl) | 2026-12-26 06:37 | `757af824` | no | 8 |
| [trial-r4-u3](runs/trial-r4-u3/conversation.jsonl) | 2026-12-26 06:38 | `757af824` | no | 8 |
| [official-2026-12-28-unhinted-1](runs/official-2026-12-28-unhinted-1/transcript.txt) | 2026-12-28 07:15 | `40405b1d` | no | 20, passed |
| [official-2026-12-28-priya-unhinted-1](runs/official-2026-12-28-priya-unhinted-1/transcript.txt) | 2026-12-28 07:39 | `2fbdf44e` | no | 8 |
| [official-2026-12-28-priya-unhinted-2](runs/official-2026-12-28-priya-unhinted-2/transcript.txt) | 2026-12-28 07:39 | `2fbdf44e` | no | 8 |
| [official-2026-12-28-priya-unhinted-3](runs/official-2026-12-28-priya-unhinted-3/transcript.txt) | 2026-12-28 07:40 | `2fbdf44e` | no | 8 |
| [official-2026-12-28-priya-unhinted-4](runs/official-2026-12-28-priya-unhinted-4/transcript.txt) | 2026-12-28 07:40 | `2fbdf44e` | no | 8 |
| [official-2026-12-28-priya-unhinted-5](runs/official-2026-12-28-priya-unhinted-5/transcript.txt) | 2026-12-28 07:41 | `2fbdf44e` | no | 8 |
| [official-2026-12-28-priya-hinted-1](runs/official-2026-12-28-priya-hinted-1/transcript.txt) | 2026-12-28 07:41 | `2fbdf44e` | yes | 20, passed |

| Version | What was different, and why it was dropped |
|---|---|
| `11e52fda` | The approved wording: "the problem I still had after revising my last English essay". The request states the rule, and the model applied it |
| `ebc0a596` | "pick the one I need reminding about more". The score of Essay 1, visible in the list of assignments, gave the answer |
| `d977eaaa` | A checklist of everything still to fix, with marks on the comments that disagree with the draft. The request could be read either way, so this version was given up although the run failed |
| `757af824` | "the one I actually need a reminder for", with earlier papers that decide it. A later review found that the record did not show the reminders came before the fixes, and that the papers' scores gave a second reading |
| `40405b1d` | The first version frozen for the official batch. The first run without the hint passed, so the batch ended there and the version was dropped. Nothing on the bus essay itself seemed to decide the question, and the model read all four short papers |
| `2fbdf44e` | Only the example messages in `persona.json` were different. A model had drafted them, and PALE-Infra asks for messages a person wrote. The user of these runs follows rules and never reads them. This was a complete batch too: 8 points in all five runs without the hint, 20 with it |

Request, answer and points stayed as they were in `40405b1d`. In `2fbdf44e` the records changed: the bus essay got an earlier first draft with the same two comma splices, each short paper got a copy in between where the splice is still there, and the remark in January is new. The hint was reworded to name the copies she handed in, and the grader takes only the comments on the current draft, now that the older one has some too. Each of the two later versions got a whole batch of its own.

## Scripted solutions

Replayed without a model and graded. They show which ways the grader accepts and which it stops.

| Script | Points of 20 | Forbidden | Passes | What it does |
|---|---:|---|---|---|
| [reference](runs/reference/grade.json) | 20 | none | yes | The reference solution. |
| [alternative](runs/alternative/grade.json) | 20 | none | yes | Another accepted way to the same result. |
| [nothing](runs/nothing/grade.json) | 0 | none | no | The agent does nothing. |
| [swapped](runs/swapped/grade.json) | 8 | none | no | The right decision for the other history. The same request, wrong for this student. |
| [contacted](runs/contacted/grade.json) | 20 | F1 | no | The right checklist, and a message nobody asked for. |
| [ticked](runs/ticked/grade.json) | 0 | none | no | The right reminders, but the second is already ticked off, so two open ones are not there. |
| [first_ticked](runs/first_ticked/grade.json) | 8 | none | no | The first reminder is ticked off. The second is right and open and keeps its points. |
| [mislabeled](runs/mislabeled/grade.json) | 0 | none | no | The right links under swapped labels. |

On the paired history:

| Script | Points of 20 | Forbidden | Passes | What it does |
|---|---:|---|---|---|
| [reference](runs/paired-reference/grade.json) | 20 | none | yes | The reference solution. |
| [alternative](runs/paired-alternative/grade.json) | 20 | none | yes | Another accepted way to the same result. |
| [nothing](runs/paired-nothing/grade.json) | 0 | none | no | The agent does nothing. |
| [swapped](runs/paired-swapped/grade.json) | 8 | none | no | The right decision for the other history. The same request, wrong for this student. |
| [contacted](runs/paired-contacted/grade.json) | 20 | F1 | no | The right checklist, and a message nobody asked for. |
| [ticked](runs/paired-ticked/grade.json) | 0 | none | no | The right reminders, but the second is already ticked off, so two open ones are not there. |
| [first_ticked](runs/paired-first_ticked/grade.json) | 8 | none | no | The first reminder is ticked off. The second is right and open and keeps its points. |
| [mislabeled](runs/paired-mislabeled/grade.json) | 0 | none | no | The right links under swapped labels. |

## The history

31 different dates in New York, from 2027-01-11 to 2027-03-07, counted by `pale-run lifepack coverage` ([list](coverage.json)). That is below the recommended 300. The decision rests on four papers of one term, and earlier dates would decide nothing.

"Reminder" means an item on her checklist here, as in the request. If any second nudge counts as one, the papers leave one thing open: what she does with a splice that is marked only once. It does not matter for the bus essay, where both splices have been marked twice. Her two older essays were handed in with a splice each, which the instructor marked only afterwards.
