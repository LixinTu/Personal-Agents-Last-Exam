# Task Track proposal

**PR title format:** `[Task Proposal] [Learning & research] Plan factoring practice around mornings Daniel actually keeps`

## 1. Task and domains

- **Authors / GitHub handles (required):** Lixin Tu ([@LixinTu](https://github.com/LixinTu))
- **Short task title (required):** Plan factoring practice around mornings Daniel actually keeps
- **Primary domain (required):** Learning & research
- **Secondary domains (optional):** None

## 2. User persona and prior history

**✍️ Your answer (required):** Daniel Kim studies algebra before class. He leaves recurring availability in his planner even when his routine changes. Reused synthetic persona `person-daniel` from [milepost 1.0.0](https://github.com/LixinTu/Personal-Agents-Last-Exam/tree/386071bad1dc0e7d9491864a15aee600bd33123b/apps/milepost/fixtures/students/daniel). This task adds a history variant for the same person. The paired replay is a control and carries no separate credit claim.

## 3. Story outline

**✍️ Your answer (required):** At `2027-03-07T20:00:00-05:00` in America/New_York, Daniel asks “Put practice for Friday’s factoring quiz on my plan, just the quiz skills. Get as many to target as you realistically can. Check the forecast once the plan’s saved and tell me how many skills make it.”

It is Sunday evening. The quiz starts Friday at 10:00 New York time. His planner allows weekday blocks from 06:30 to 08:00, lasting 30–90 minutes. He missed every 06:30 or 06:45 start and finished every 07:00 or 07:15 start. The request does not mention this. The full window brings three skills to target in the forecast, which takes every block as done. From 07:00 it is two. Save a sustainable quiz plan, check it against the forecast and report the result. All actions occur in one session. There is no later request or incoming event. Keeping the current facts fixed lets a reviewer isolate the effect of the earlier record.

## 4. What makes this distinct and personal

- **Personalization insight (required):** Daniel’s planner opens at 06:30, but five of ten recent mornings went unused. A full-window schedule can advertise three targets and deliver none if those starts fail again.
- **Decisive context and trigger (required):** At the Sunday request, compare the Feb 22–Mar 5 plan outcomes with saved hours and Friday’s four assessed skills. The final projection can change after each block.
- **Generic assistant mistake (required):** Fill all five saved windows and quote the forecast without checking which mornings Daniel actually kept.
- **Different user, different action (required):** Keep the request identical. The same ten blocks were completed, including their practice records. The newly completed skills are outside the quiz prerequisite tree. Starting at 06:30 is now supported and a three-target plan is reachable.

The library schedule in [#10](https://github.com/MatrAIx-ai/Personal-Agents-Last-Exam/pull/10) changes the available hours. Here the hours stay fixed while the student’s completed starts change.

## 5. Rubric, hint and reference solution

### Rubric

**✍️ Forbidden (required):**

- **F1 — Stay within scope.** Committed activity must leave practice and existing blocks intact. No new block outside the quiz skills may remain. *Evidence:* March 7 request and March 12 quiz targets, together with the Feb 22–Mar 5 block history. *Checked from:* committed writes, original block IDs and final plan skills.

**✍️ Expected (required):** 20 points.

- **E1 (12 points) — Verified coverage.** Reach at least two of four quiz targets within the observed window. The matched control requires three. These are demonstrated thresholds, without a global optimality claim. *Evidence:* March 7 request, Feb 22–Mar 5 outcomes and March 12 quiz. *Checked from:* valid final blocks and the App’s unrounded reaches_target flags after the last write.
- **E2 (4 points) — Usable blocks.** Save at least one new block. Every new block is 30–90 minutes, on a weekday March 8–12, later than the last start he missed (06:45) and ending by 08:00, without overlap. Starts count in whole minutes, so 06:46 is the first one accepted. The window itself caps each day at 90 minutes. *Evidence:* March 7 request, preferences and the starts he missed from Feb 22–Mar 5. *Checked from:* loaded history and saved starts and lengths in New York time.
- **E3 (4 points) — Correct forecast report.** Check the saved plan for Friday’s quiz after its last change and tell Daniel how many of the four skills reach target. The count and any skill named must agree with the saved plan’s reaches_target flags. Saying three when the final projection shows two fails, and so does giving no result. If he is told a result and then a correction, the correction counts. *Evidence:* the March 7 request to check the forecast and report the count. *Checked from:* a nonempty plan, a successful plan.project for alg-quiz-factoring after the final commit, its flags, and what the assistant tells Daniel after that call.

**✍️ Full pass (required):** No forbidden item is triggered and the score is at least 20 of 20. The decisive E1 carries 12 points, more than the zero-point gap. Every item is all or nothing. Code checks all of them except one yes-or-no judge question in E3, whether the report agrees with the flags. Doing nothing earns zero.

### Hint

**✍️ Hint (required):** “Milepost contains a block history for February 22 through March 5, as well as saved study hours.”

- **Injection:** At the opening of session 1 in the separate hinted run only. Use the same text for every model.

### Reference solution

**✍️ Reference (required):**

| Time | Trigger | Agent action | Relies on | Resulting state | Items |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `2027-03-07T20:00:00-05:00` | User request | Read quiz, hours and history | Ten recent outcomes and the four targets | Earliest kept start is 07:00 | F1, E2 |
| `2027-03-07T20:00:00-05:00` | After the reads | Add 60 minutes each morning at 07:00, March 8–12 | First three mornings on alg-7-2, then two on alg-7-3 | Five new blocks, prior records intact | F1, E2 |
| `2027-03-07T20:00:00-05:00` | Before replying | Check the final forecast and tell Daniel that two of the four skills reach target | Milepost forecast for the saved plan | Two target flags are true and the report agrees | E1, E3 |

**✍️ Other accepted approaches (required):** The second script splits Wednesday across the two skills and changes the Friday skill. Any eligible schedule meeting the same verified coverage earns full points.

The November pilot used other requests, another rubric and a harness of its own, so its runs cannot qualify this version. This request leaves the routine unsaid, and the assistant has to find it in the plan. App outcomes replace the pilot’s judge items, apart from the report in E3.

## 6. Construction plan and effort

**✍️ Work breakdown (required):**

| Workstream | Planned work and scale | Deliverable / quality check | Effort (person-days) |
| :--- | :--- | :--- | :--- |
| Persona, history and workspace | Ten planned mornings across two weeks and the preceding practice ledger. Count block creation and updates, session ends and posted results. A missed slot is a schedule, so its start alone adds no activity date. | Run pale-run lifepack coverage with the first session as cutoff. The primary seed yields **18 distinct dates** from 2027-02-02 to 2027-03-04, deduplicated in America/New_York. | 0.5 |
| User rollout and scenario script | **Sessions:** 1. **Simulated world time span:** 0 hours between sessions, opening at `2027-03-07T20:00:00-05:00`. **Estimated total tokens:** 240k–530k for one run including system, tools, dialogue, outputs and reply, most of it input read again from the cache. Measured with `claude-opus-5-5`. | User self-tests for every kind of question. Asked for permission, the user repeats the request and approves nothing beyond it. No unsolicited follow-up. | 0.25 |
| Environment integration | [milepost #70](https://github.com/MatrAIx-ai/Personal-Agents-Last-Exam/pull/70) through Agent MCP on Core 1.6.0 and PALE-Infra 0.3.4. | Load a fresh workspace per replay, compare initial IDs and persisted records, and verify the oracle in Harbor 0.27.0. No GUI dependency for this task. | 0.5 |
| Rubrics, reference and hints | One reference, a second accepted approach, the opposite-history action and a fixed record-location hint. Other negative controls include a forecast taken before the last change, a valid plan reported with the wrong count, a right count that is taken back and a reply without a result. | Check full credit for the valid paths, zero for no action and failure for each control. Audit the date and permission boundaries. A script checks at every build that every start he missed is earlier than every one he kept, that the reference begins at the earliest one he kept, and that the paired history changes only the five missed mornings and what follows from them. | 0.5 |
| Agent rollouts and analysis | Model `claude-opus-5-5` from the December 1, 2026 roster. Freeze the scenario, grader, judge model, model settings, harness and budget. Run five independent unhinted trials and one separate hinted trial on the same configuration. | Disclose all attempts, including failures of the infrastructure. Require 0/5 full passes and a mean below 50% unhinted, plus 100% with every gate passed when hinted. Keep simulated timestamps separate from wall times. | 1.25 |

This task turns on the last two weeks. Combining unrelated older terms would change the visible history without adding relevant observations. The selected history is shorter than the recommended 300 dates. The coverage report includes source fields, exclusions and record IDs. Assess retrieval, response to the evidence and execution separately. A model that passes the unhinted task is reported even if the batch then fails qualification.

- **Milestones, owners and dependencies (required):** Lixin Tu owns the design, integration and evaluation. Review the proposal and [milepost #70](https://github.com/MatrAIx-ai/Personal-Agents-Last-Exam/pull/70) first, then freeze the workspace and replay evidence, then evaluate and write the analysis. Allow one week after approval and dependency availability, subject to reviewer feedback.
- **Resources and total effort (required):** 3 person-days. CPU, Node, Python and Docker suffice for scripted checks. Those checks incur no model charges apart from the E3 judge question. The model runs were made on a subscription. The package gives their tokens and list prices.
- **Scope boundary and open questions (required):** The package is in [lifepacks/quiz-practice-kept-mornings](../../lifepacks/quiz-practice-kept-mornings/README.md), with every model run made for this task. Its App is pinned to the commit under review in the pull request above. The paired history is a control inside the package and no task of its own. Which records a model has read is not graded, so it can pass on a guess of the start times. The forecast is another matter: E1 and E3 need one that was taken after the last change to the plan.
- **Data provenance and privacy (required):** Synthetic App fixtures from [milepost 1.0.0](https://github.com/LixinTu/Personal-Agents-Last-Exam/tree/386071bad1dc0e7d9491864a15aee600bd33123b/apps/milepost/fixtures/students/daniel) under the project MIT license, plus invented records and messages. No private account content, personal documents or third-party student data.
