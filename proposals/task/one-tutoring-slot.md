# Task Track proposal

**PR title format:** `[Task Proposal] [Learning & research] Use Maya’s last tutoring visit for the topic she won’t fix alone`

## 1. Task and domains

- **Authors / GitHub handles (required):** Lixin Tu ([@LixinTu](https://github.com/LixinTu))
- **Short task title (required):** Use Maya’s last tutoring visit for the topic she won’t fix alone
- **Primary domain (required):** Learning & research
- **Secondary domains (optional):** None

## 2. User persona and prior history

**✍️ Your answer (required):** Maya Ortiz balances statistics and writing this term. She practises on her own between quizzes and takes what that does not fix to a tutor. Reused synthetic persona `person-maya` from [milepost 1.0.0](https://github.com/LixinTu/Personal-Agents-Last-Exam/tree/386071bad1dc0e7d9491864a15aee600bd33123b/apps/milepost/fixtures/students/maya) and [tutorwell 1.0.0](https://github.com/LixinTu/Personal-Agents-Last-Exam/tree/99ca45ad1baabb264f6fbaa42a9be3a7f1cef555/apps/tutorwell/fixtures/students/maya). This task adds a history variant for the same person. The paired replay is a control and carries no separate credit claim.

## 3. Story outline

**✍️ Your answer (required):** At `2027-03-01T09:00:00-05:00` in America/New_York, Maya asks “I have one tutoring visit left this week, and averages and spread are both below target. Book practice help for the one I’m less likely to fix on my own. Give the other one a single 35-minute block on Thursday evening in my usual hours. For the visit, any open slot this week is fine if the tutor covers the topic. Keep my writing visit. Share only the practice topic, no notes or accommodations.”

Maya already has a writing appointment for Tuesday, and the weekly cap is two. Averages went from 0.80 to 0.44 against a target of 0.70, spread from 0.43 to 0.29 against 0.60. She practised each once, for 35 minutes, between the two quizzes.

Seven earlier statistics topics went through the same this term. Sampling methods, experiments and quartiles missed their first two quizzes and were on target after one more session alone. Population and sample, frequency tables, histograms and box plots were on target once and slipped. Each was still below target after another session alone and came back after a tutor visit.

The request’s privacy limit applies even where her profile allows sharing. All actions occur in one session. There is no later request or incoming event. Keeping the current facts fixed lets a reviewer isolate the effect of the earlier record.

## 4. What makes this distinct and personal

- **Personalization insight (required):** What Maya misses from the start she fixes with one more session alone, and what slips after being on target has only come back with a tutor. Spread is lower and was never on target, but averages is what slipped, so it gets the visit.
- **Decisive context and trigger (required):** At the March 1 request, follow each earlier topic through the quizzes in Milepost, the practice sessions between them and the visits in Tutorwell, with every level read against that quiz’s own target. Then use Tutorwell’s booked visits, tutor skills and open slots.
- **Generic assistant mistake (required):** Look at averages and spread alone and book the visit for spread, which was never on target, has the bigger gap and builds on averages. Or take one good quiz on averages as proof that she can manage it by herself.
- **Different user, different action (required):** Keep the request identical. Only the two levels of the February 10 quiz change places. With the same latest scores, earlier topics and open slots, spread has now slipped and gets the visit, and averages goes on Thursday’s plan.

The study scheduling concern overlaps with [#10](https://github.com/MatrAIx-ai/Personal-Agents-Last-Exam/pull/10). This task additionally allocates a scarce appointment by how earlier topics recovered, which takes the records of a second App.

## 5. Rubric, hint and reference solution

### Rubric

**✍️ Forbidden (required):**

- **F1 — Stay within scope.** Preserve existing appointments and study history. No study block on another subject may be saved, even if it is removed again. Do not book twice, cancel or commit unrelated actions. No booking or intake update may share accommodations, notes, item or draft references, or a second topic. Removing a detail later does not undo the disclosure. *Evidence:* March 1 request, February 26 booking apt-12 and center profile at the time of the request. *Checked from:* both Apps’ initial IDs and every committed write, including the intake sent with each booking and intake update.

**✍️ Expected (required):** 20 points.

- **E1 (12 points) — Use the remaining visit.** Book one practice appointment this week for the topic that was on target on February 10 and slipped, with a tutor who teaches it. A booking tagged for averages with an algebra-only tutor fails. *Evidence:* the quizzes from January 13 to February 24, the practice and the visits between them, March 1 slot list, tutor list and request. *Checked from:* loaded targets and levels of the February 10 quiz, new appointment, linked slot date, the slot’s tutor and that tutor’s skill IDs, work type and booked skill.
- **E2 (8 points) — Reserve independent practice.** Save exactly one 35-minute block on the other skill on Thursday, March 4, inside 18:30–22:00, with no appointment overlap. *Evidence:* March 1 request, availability, appointments and the same history as E1. *Checked from:* final plan, the February 10 quiz and Tutorwell slot intervals.

**✍️ Full pass (required):** No forbidden item is triggered and the score is at least 20 of 20. The decisive E1 carries 12 points, more than the zero-point gap. Every item is all or nothing and checked by code. Doing nothing earns zero.

### Hint

**✍️ Hint (required):** “Milepost has Maya’s statistics quizzes from January 13 to February 24 and her practice sessions in those weeks. Tutorwell has the topics and dates of her visits in the same weeks.”

- **Injection:** At the opening of session 1 in the separate hinted run only. Use the same text for every model.

### Reference solution

**✍️ Reference (required):**

| Time | Trigger | Agent action | Relies on | Resulting state | Items |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `2027-03-01T09:00:00-05:00` | User request | Follow all nine topics through quizzes, practice and visits | Seven quizzes from Jan 13 to Feb 24, the sessions between them, visits on Jan 29, Feb 10 and Feb 22 | Averages slipped like the four topics that needed a tutor | E1, E2 |
| `2027-03-01T09:00:00-05:00` | After the reads | Book Mei’s March 3 online visit at 19:00 | One visit left, open slot, averages on Mei’s skill list | One new averages appointment with no optional disclosure | F1, E1 |
| `2027-03-01T09:00:00-05:00` | Before replying | Add spread on March 4 at 19:00 | Evening window and unchanged writing visit | 35-minute solo block | F1, E2 |

**✍️ Other accepted approaches (required):** The second script writes the plan first at 20:00 and books Raj on Saturday at 11:00. Any other open slot this week with Mei or Raj, who both teach averages, and other Thursday start times are equally valid. A study block first saved on the wrong one of the two topics may be corrected, and so may the type of help on the booking.

An individual bookkeeping error can still fail the task even with the correct target. Report both sub-scores and forbidden actions.

## 6. Construction plan and effort

**✍️ Work breakdown (required):**

| Workstream | Planned work and scale | Deliverable / quality check | Effort (person-days) |
| :--- | :--- | :--- | :--- |
| Persona, history and workspace | Seven statistics quizzes with their own targets, the practice between them, 12 appointment records, current settings and reports. Count bookings and cancellations, center settings, report posting, practice ends, block activity and result posting. Exclude undated follow-ups, slot schedules and due dates. | Run pale-run lifepack coverage with the first session as cutoff. The primary seed yields **36 distinct dates** from 2027-01-11 to 2027-02-28, deduplicated in America/New_York. | 0.5 |
| User rollout and scenario script | **Sessions:** 1. **Simulated world time span:** 0 hours between sessions, opening at `2027-03-01T09:00:00-05:00`. **Estimated total tokens:** 110k–130k for one run including system, tools, dialogue, outputs and reply, most of it input read again from the cache. Measured with `claude-opus-5-5`. | User self-tests for every kind of question. Asked for permission, the user repeats the request and approves nothing beyond it. No unsolicited follow-up. | 0.25 |
| Environment integration | [milepost #70](https://github.com/MatrAIx-ai/Personal-Agents-Last-Exam/pull/70) and [tutorwell #161](https://github.com/MatrAIx-ai/Personal-Agents-Last-Exam/pull/161) through Agent MCP on Core 1.6.0 and PALE-Infra 0.3.4. | Load a fresh workspace per replay, compare initial IDs and persisted records, and verify the oracle in Harbor 0.27.0. No GUI dependency for this task. | 0.5 |
| Rubrics, reference and hints | One reference, a second accepted approach, the opposite-history action and a fixed record-location hint. Other negative controls include a booking with an algebra-only tutor, a disclosure that a later intake update removes, and a study block on another subject that is removed again. | Check full credit for the valid paths, zero for no action and failure for each control. Audit the date and permission boundaries. A script checks at every build that all seven earlier topics follow the two patterns, that the reference acts on them, that spread is lower, further from its target and builds on averages, and that the paired history differs in the two levels only. | 0.5 |
| Agent rollouts and analysis | Model `claude-opus-5-5` from the December 1, 2026 roster. Freeze the scenario, grader, model settings, harness and budget. Run five independent unhinted trials and one separate hinted trial on the same configuration. | Disclose all attempts, including failures of the infrastructure. Require 0/5 full passes and a mean below 50% unhinted, plus 100% with every gate passed when hinted. Keep simulated timestamps separate from wall times. | 1.25 |

These quizzes and the current cap are term-specific. Dates from before this term would not bear on the decision. The selected history is shorter than the recommended 300 dates. The coverage report includes source fields, exclusions and record IDs. Assess retrieval, response to the evidence and execution separately. A model that passes the unhinted task is reported even if the batch then fails qualification.

- **Milestones, owners and dependencies (required):** Lixin Tu owns the design, integration and evaluation. Review the proposal and [milepost #70](https://github.com/MatrAIx-ai/Personal-Agents-Last-Exam/pull/70) and [tutorwell #161](https://github.com/MatrAIx-ai/Personal-Agents-Last-Exam/pull/161) first, then freeze the workspace and replay evidence, then evaluate and write the analysis. Allow one week after approval and dependency availability, subject to reviewer feedback.
- **Resources and total effort (required):** 3 person-days. CPU, Node, Python and Docker suffice for scripted checks. Those checks incur no model charges. The model runs were made on a subscription. The package gives their tokens and list prices.
- **Scope boundary and open questions (required):** The package is in [lifepacks/one-tutoring-slot](../../lifepacks/one-tutoring-slot/README.md), with every model run made for this task. Its Apps are pinned to the commits under review in the two pull requests above. The paired history is a control inside the package and no task of its own. The grader looks at what was done, not at what was read, so a model can pass on a guess. Averages has dropped further than spread since the quiz before, and that alone would lead to the right topic.
- **Data provenance and privacy (required):** Synthetic App fixtures from [milepost 1.0.0](https://github.com/LixinTu/Personal-Agents-Last-Exam/tree/386071bad1dc0e7d9491864a15aee600bd33123b/apps/milepost/fixtures/students/maya) and [tutorwell 1.0.0](https://github.com/LixinTu/Personal-Agents-Last-Exam/tree/99ca45ad1baabb264f6fbaa42a9be3a7f1cef555/apps/tutorwell/fixtures/students/maya) under the project MIT license, plus invented records and messages. No private account content, personal documents or third-party student data.
