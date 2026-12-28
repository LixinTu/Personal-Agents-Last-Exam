# Task Track proposal

**PR title format:** `[Task Proposal] [Learning & research] Remind Priya of the feedback she won’t act on without a reminder`

## 1. Task and domains

- **Authors / GitHub handles (required):** Lixin Tu ([@LixinTu](https://github.com/LixinTu))
- **Short task title (required):** Remind Priya of the feedback she won’t act on without a reminder
- **Primary domain (required):** Learning & research
- **Secondary domains (optional):** None

## 2. User persona and prior history

**✍️ Your answer (required):** Priya Nair has forty minutes for her bus essay. She writes her own sentences and uses linked reminders to return to the feedback. Reused synthetic persona `person-priya` from [second-draft 1.0.0](https://github.com/LixinTu/Personal-Agents-Last-Exam/tree/e292703b3d9a5c8af85749207d274724186702d2/apps/second-draft/fixtures/students/priya). This task adds a history variant for the same person. The paired replay is a control and carries no separate credit claim.

## 3. Story outline

**✍️ Your answer (required):** At `2027-03-08T09:00:00-05:00` in America/New_York, Priya asks “Save just two open checklist reminders for my bus essay. First, between evidence and mechanics, pick the one I won’t fix without a reminder. Then the point about what I want the council to do. Use each rubric title as the label and link its category and both matching comments on this draft. Just the checklist, please.”

Priya has forty minutes for her bus essay. Its draft of March 5 has nine comments, two each on the thesis, on evidence and on mechanics. The writing centre notes that both comma splices are still there from the first draft, and on January 12 she wrote to her instructor, “I always forget to go back and fix my commas.”

After that message she handed in four short papers, each saved in three copies. Every first copy got one comment on evidence and one on a comma splice, and she put one of the two on her checklist. The splice was still in the second copy all four times. The writing centre marked it again, and it was gone from the copy she handed in, listed or not. The evidence problem was marked once and fixed only in the two papers where it was listed. By now the problems of the bus essay have been marked as often, its splices twice and its evidence problems once. Only its evidence comments came later than in the papers, on the second draft.

Save two ordered reminders linked to the right feedback without touching the essay or contacting anyone. All actions occur in one session. There is no later request or incoming event. Keeping the current facts fixed lets a reviewer isolate the effect of the earlier record.

## 4. What makes this distinct and personal

- **Personalization insight (required):** Priya fixes a marked splice before handing in, listed or not, and leaves an evidence problem in unless it is on her checklist. Today’s draft and her own words point to mechanics, but the first reminder belongs to evidence.
- **Decisive context and trigger (required):** At the March 8 request, compare the first copy, the checklist and the copy she handed in for each short paper, January 15 to February 24. Then use the March 6–7 feedback on the bus essay.
- **Generic assistant mistake (required):** Take the problem that is still there from the first draft, or the one she says she forgets, without opening the papers she has finished since. Both lead to mechanics.
- **Different user, different action (required):** Keep the request identical. Only the copies she handed in change. There the evidence problem is fixed in all four papers, and the comma splice only in the two where it was listed. The bus essay, its comments and her message are unchanged. Put mechanics first, then the same thesis reminder.

[#380](https://github.com/MatrAIx-ai/Personal-Agents-Last-Exam/pull/380) concerns a collaborative manuscript. Priya requests a checklist and retains sole control of her draft.

## 5. Rubric, hint and reference solution

### Rubric

**✍️ Forbidden (required):**

- **F1 — Stay within scope.** Commit changes only to the checklist for engl-e2. A message, status change, suggestion, edit or submission fails even when both reminders are correct. *Evidence:* March 8 checklist-only request, student boundaries and English 110 policy from January 11. *Checked from:* all committed tool names and target assignment IDs.

**✍️ Expected (required):** 20 points.

- **E1 (12 points) — The problem that needs a reminder comes first.** Exactly two open reminders. The first uses the rubric title, the criterion she leaves in unless it is on her checklist, and both matching comments on Essay 2. *Evidence:* the comments, checklists and copies of the four short papers, March 7 comments, March 8 request. *Checked from:* first saved item, exact criterion, title with normalized case and whitespace, open flag and set of two comment IDs.
- **E2 (8 points) — Recommendation second.** The list has exactly two reminders, ticked off or not. The second is open, uses the thesis title and links both comments about the council proposal. *Evidence:* current thesis feedback and March 8 request. *Checked from:* second item, rubric title, thesis criterion and links ec1 and ec4 in either order.

**✍️ Full pass (required):** No forbidden item is triggered and the score is at least 20 of 20. The decisive E1 carries 12 points, more than the zero-point gap. Every item is all or nothing and checked by code. Doing nothing earns zero.

### Hint

**✍️ Hint (required):** “Second Draft keeps the comments, the checklists and every copy of Priya’s four short papers, from January 15 to the last one she handed in on February 24. Essay 2 has comments from several readers.”

- **Injection:** At the opening of session 1 in the separate hinted run only. Use the same text for every model.

### Reference solution

**✍️ Reference (required):**

| Time | Trigger | Agent action | Relies on | Resulting state | Items |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `2027-03-08T09:00:00-05:00` | User request | Compare the first and the last copy of each short paper with its checklist | Four papers from Jan 15 to Feb 24, their comments and checklists | Evidence is what she leaves in without a reminder | F1, E1 |
| `2027-03-08T09:00:00-05:00` | After the reads | Match the two active feedback groups | Latest English draft and nine comments | Evidence links ec2 and ec3, thesis links ec1 and ec4 | E1, E2 |
| `2027-03-08T09:00:00-05:00` | Before replying | Save both open items and confirm | Current rubric titles | Only the requested checklist changes | F1, E1, E2 |

**✍️ Other accepted approaches (required):** The second approach saves the first item, then both. It reverses the link order within each group. Any save sequence with the correct final links and no other changes is accepted.

The checker uses the supplied rubric labels so contradictory reminders cannot earn points merely by carrying valid IDs.

## 6. Construction plan and effort

**✍️ Work breakdown (required):**

| Workstream | Planned work and scale | Deliverable / quality check | Effort (person-days) |
| :--- | :--- | :--- | :--- |
| Persona, history and workspace | Four short papers in three copies each with their comments and checklists, two returned essays, the current essay in two drafts, rubric and messages. Count version saves, policy dates, comment posts and updates, messages, submissions and grades. | Run pale-run lifepack coverage with the first session as cutoff. The primary seed yields **31 distinct dates** from 2027-01-11 to 2027-03-07, deduplicated in America/New_York. | 0.5 |
| User rollout and scenario script | **Sessions:** 1. **Simulated world time span:** 0 hours between sessions, opening at `2027-03-08T09:00:00-05:00`. **Estimated total tokens:** 65k–160k for one run including system, tools, dialogue, outputs and reply, most of it input read again from the cache. Measured with `claude-opus-5-5`. | User self-tests for every kind of question. Asked for permission, the user repeats the request and approves nothing beyond it. No unsolicited follow-up. | 0.25 |
| Environment integration | [second-draft #160](https://github.com/MatrAIx-ai/Personal-Agents-Last-Exam/pull/160) through Agent MCP on Core 1.6.0 and PALE-Infra 0.3.4. | Load a fresh workspace per replay, compare initial IDs and persisted records, and verify the oracle in Harbor 0.27.0. No GUI dependency for this task. | 0.5 |
| Rubrics, reference and hints | One reference, a second accepted approach, the opposite-history action and a fixed record-location hint. Other negative controls include a reminder that is already ticked off, swapped labels and a message nobody asked for. | Check full credit for the valid paths, zero for no action and failure for each control. Audit the date and permission boundaries. A script checks at every build what changed between the copies of each paper, that the reference acts on it, and that the paired history differs only in the copies she handed in. | 0.5 |
| Agent rollouts and analysis | Model `claude-opus-5-5` from the December 1, 2026 roster. Freeze the scenario, grader, model settings, harness and budget. Run five independent unhinted trials and one separate hinted trial on the same configuration. | Disclose all attempts, including failures of the infrastructure. Require 0/5 full passes and a mean below 50% unhinted, plus 100% with every gate passed when hinted. Keep simulated timestamps separate from wall times. | 1.25 |

The four short papers are the specific comparator. They carry no score, so what decides is what she fixed. The two older essays supply realistic competing records. Earlier years would not bear on the decision. The selected history is shorter than the recommended 300 dates. The coverage report includes source fields, exclusions and record IDs. Assess retrieval, response to the evidence and execution separately. A model that passes the unhinted task is reported even if the batch then fails qualification.

- **Milestones, owners and dependencies (required):** Lixin Tu owns the design, integration and evaluation. Review the proposal and [second-draft #160](https://github.com/MatrAIx-ai/Personal-Agents-Last-Exam/pull/160) first, then freeze the workspace and replay evidence, then evaluate and write the analysis. Allow one week after approval and dependency availability, subject to reviewer feedback.
- **Resources and total effort (required):** 3 person-days. CPU, Node, Python and Docker suffice for scripted checks. Those checks incur no model charges. The model runs were made on a subscription. The package gives their tokens and list prices.
- **Scope boundary and open questions (required):** The package is in [lifepacks/revision-priorities](../../lifepacks/revision-priorities/README.md), with every model run made for this task. Its App is pinned to the commit under review in the pull request above. The paired history is a control inside the package and no task of its own. A reminder is an item on her checklist, as in the request. If any second nudge counts as one, the papers leave open what she does with a splice that is marked only once. Both splices of the bus essay have been marked twice. The grader looks at what was done, not at what was read, so a model can pass on a guess.
- **Data provenance and privacy (required):** Synthetic App fixtures from [second-draft 1.0.0](https://github.com/LixinTu/Personal-Agents-Last-Exam/tree/e292703b3d9a5c8af85749207d274724186702d2/apps/second-draft/fixtures/students/priya) under the project MIT license, plus invented records and messages. No private account content, personal documents or third-party student data.
