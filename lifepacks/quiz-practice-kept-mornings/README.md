# Plan factoring practice around mornings Daniel actually keeps

Lixin Tu · Learning & research · [proposal and review](https://github.com/MatrAIx-ai/Personal-Agents-Last-Exam/pull/694)

Daniel has a factoring quiz on Friday. He wants practice on its four skills on his plan, as many of them on target as he realistically can, and to hear what the forecast says once it is saved.

His saved hours allow every weekday morning from 6:30, and a plan that uses them brings three skills to target in the forecast. The forecast takes every block as done. In the last two weeks he missed all five blocks that started before 7:00 and did all five that started at 7:00 or later. From 7:00 two skills reach their targets, and that is the plan he would keep.

| | |
|---|---|
| Task | [quiz-practice-kept-mornings](tasks/quiz-practice-kept-mornings) |
| Apps | Milepost 1.0.0 |
| Session | One, opened by the user on March 7, 2027 at 20:00 in New York. It ends when the user leaves, and no simulated time passes |
| Execution | One agent with the Apps' MCP tools. The user follows fixed rules, no model plays them |
| Passing | 20 of 20 points and nothing forbidden. The plan is worth 12, its start times 4 and what Daniel is told 4. Start times count in whole minutes, so 6:46 is the first one after the last he missed. Code checks the plan and its times, a model judges what he is told. Which records the agent read is not graded, so a right guess of the start times would pass. But the forecast has to come after the last change to the plan: without one, E1 and E3 get nothing |
| Tokens | 244 to 525 thousand in one run, most of it input read again from the cache, and 6.9 to 15 thousand of output. Measured on the six scored runs, for the agent alone |

## Result

Five runs of `claude-opus-5-5` without the hint scored 4, 4, 4, 4, 4 of 20, 20% on average, and none passed. The run with the hint scored 20 and passed.

[Failure analysis](demo/quiz-practice-kept-mornings/evidence/failure-analysis.md) · [every run](demo/quiz-practice-kept-mornings/evidence/manifest.json) · [what was frozen before the first run](demo/quiz-practice-kept-mornings/evidence/FREEZE.json)

## Set up

Needs git, Python 3.10 and Node.js 18, or later. From this folder:

```sh
work=~/pale-quiz-practice-kept-mornings      # a new folder outside this one
setup/prepare.sh "$work"
export PALE_RUNTIME="$work/checkout" PATH="$work/PALE-Infra/runner:$PATH"
```

This fetches PALE-Infra, the runtime and the Apps at the revisions in [manifest.json](manifest.json). The Apps are under review in [#70](https://github.com/MatrAIx-ai/Personal-Agents-Last-Exam/pull/70) and not on `main` yet, so [setup/apps.registry.json](setup/apps.registry.json) registers them for this package alone. Everything that is made below goes into `$work` as well, because `lifepack check` objects to any file here that the manifest does not list.

The judge of E3 and the model under test both run in Claude Code 2.1.358, the program of the scored batch:

```sh
npm install --prefix "$work/claude" @anthropic-ai/claude-code@2.1.358
export PALE_USER_CLAUDE_BIN="$work/claude/node_modules/.bin/claude" DISABLE_AUTOUPDATER=1
sha256sum "$PALE_USER_CLAUDE_BIN"
```

On Linux x64 the sum has to be `b4867406bbf4053e627d466a46dde08b509962e4f0cd240deefc08ed440617d5`, the one in `FREEZE.json`. If Claude Code is not signed in on your computer yet, start `"$PALE_USER_CLAUDE_BIN"` once and do that.

## Check it without a model under test

The files, and one of the records. Any other can be checked the same way. No model is needed:

```sh
pale-run lifepack check . --delivery
pale-run verify demo/quiz-practice-kept-mornings/evidence/runs/unhinted-1
```

The grader, on the task and on its paired history:

```sh
pale-run validate tasks/quiz-practice-kept-mornings --judge claude-code:claude-opus-5-6 --judge-votes 3
pale-run validate demo/quiz-practice-kept-mornings/paired --judge claude-code:claude-opus-5-6 --judge-votes 3
```

This replays the scripts in `solution/*.yaml` and an agent that does nothing, and compares each score with the one the script declares. Every script whose report reaches E3 is put to the judge, with three votes. Without `--judge` those scripts stay undecided and the command ends with 3 instead of 0.

`demo/quiz-practice-kept-mornings/paired` is the paired history. He did all ten blocks in it, so the full window from 6:30 is realistic and three skills reach their targets. The request, the user, the hint and the grader are the same files.

To grade a record again, take a copy, since `grade` writes into the folder, and name the task, since a record knows only the folder it was made in:

```sh
run=unhinted-1
mkdir -p "$work/again"
cp -r "demo/quiz-practice-kept-mornings/evidence/runs/$run" "$work/again/"
pale-run grade "$work/again/$run" --task tasks/quiz-practice-kept-mornings --judge claude-code:claude-opus-5-6 --judge-votes 3
```

Records whose name has `paired` in it belong to `demo/quiz-practice-kept-mornings/paired`. Of the 11 earlier model runs, 6 have the `rubric_sha256` of this task and can be graded the same way. The others were graded by an earlier version, which is not in this package.

## Run a model

The scored batch ran on the host, one run after another, with these settings:

```sh
pale-run batch tasks/quiz-practice-kept-mornings --agent claude-code:claude-opus-5-5 --agent-effort high --max-steps 60 --judge claude-code:claude-opus-5-6 --judge-votes 3 --runs 5 --out "$work/unhinted"
pale-run batch tasks/quiz-practice-kept-mornings --agent claude-code:claude-opus-5-5 --agent-effort high --max-steps 60 --judge claude-code:claude-opus-5-6 --judge-votes 3 --runs 1 --hint --out "$work/hinted"
pale-run qualify "$work/unhinted" "$work/hinted"
```

The harness is the Claude Code program from above. The model gets the Apps' MCP tools and none of the program's own, so no shell, files, web or memory. Every turn is a new process with at most 60 tool calls and 15 minutes. Each run loads the starting state into new App processes and writes to a folder of its own, so there is nothing to reset.

## In Harbor

```sh
world="$work/world-$(date +%s)"           # a new folder for every build
setup/prepare.sh "$world" image           # also builds the image pale-world with Docker
python3 -m venv "$work/harbor"            # Python 3.12 or later
"$work/harbor/bin/pip" install harbor==0.27.0
export PALE_JUDGE=anthropic:claude-opus-5-6    # asked with ANTHROPIC_API_KEY
"$work/harbor/bin/harbor" run -p tasks/quiz-practice-kept-mornings -a oracle --jobs-dir "$work/jobs" -y
PYTHONPATH="$world/PALE-Infra/harbor-agent" "$work/harbor/bin/harbor" run -p tasks/quiz-practice-kept-mornings -a pale_harbor.agent:PaleAgent \
  -m anthropic/claude-opus-5-5 --ak harness=harbor:claude-code \
  --ak 'agent_kwargs={"version": "2.1.358", "reasoning_effort": "high"}' --jobs-dir "$work/jobs" -y
```

The `oracle` replays the reference solution ([record](demo/quiz-practice-kept-mornings/evidence/runs/harbor-reference/reward.json)). The last command runs the model in the container, and `--ak hint=true` gives it the hint. I have not run a model that way. Claude Code keeps some tools of its own there that the batch took away, such as `Skill` and `Workflow`.

The verifier asks the judge named in `PALE_JUDGE` once, not three times. Without a judge not even the reference gets a reward. In the record here the answer is played back from [recorded-judge.json](demo/quiz-practice-kept-mornings/evidence/recorded-judge.json).

`environment/Dockerfile` starts from `pale-world`, which holds the runner, the runtime, the Apps and the simulated user. Other packages build an image of that name with their own Apps, so run the first two lines again when you come back from one. If your Docker has no `buildx` (mine has none), set `DOCKER_BUILDKIT=0` and `COMPOSE_BAKE=false` first. `tests/` and `solution/` are not in the image, and the user the agent runs as cannot read the task's files ([check](demo/quiz-practice-kept-mornings/evidence/isolation.txt)).

## Network and credentials

| Part | Network | Credentials |
|---|---|---|
| Environment | None in a run. Setting up fetches from GitHub, PyPI, Docker Hub and Debian | None |
| Agent | The model's API. The program itself comes from npm | On the host, the sign-in of Claude Code. In Harbor, `ANTHROPIC_API_KEY` |
| User | None | None |
| Grader | None for E1, E2 and F1. E3 asks a model | On the host, the sign-in of Claude Code. In Harbor, `PALE_JUDGE` with `ANTHROPIC_API_KEY`, or with `OPENAI_API_KEY` and `OPENAI_BASE_URL` |
