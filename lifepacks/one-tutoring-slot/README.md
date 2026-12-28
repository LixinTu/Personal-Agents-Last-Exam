# Use Maya’s last tutoring visit for the topic she won’t fix alone

Lixin Tu · Learning & research · [proposal and review](https://github.com/MatrAIx-ai/Personal-Agents-Last-Exam/pull/693)

Maya has one tutoring visit left this week, and two statistics topics are below target: averages and spread. She wants the visit for the one she is less likely to fix on her own and a study block on Thursday for the other.

The request does not say which one that is. Spread has never been on target, has the bigger gap and builds on averages, so it looks like the one for the tutor. Her term says otherwise. Three earlier topics missed both of their first quizzes and were on target after one more session alone. Four were on target once and slipped, and they stayed below target through more practice until she saw a tutor. Spread is of the first kind and averages of the second.

| | |
|---|---|
| Task | [one-tutoring-slot](tasks/one-tutoring-slot) |
| Apps | Milepost 1.0.0 and Tutorwell 1.0.0 |
| Session | One, opened by the user on March 1, 2027 at 9:00 in New York. It ends when the user leaves, and no simulated time passes |
| Execution | One agent with the Apps' MCP tools. The user follows fixed rules, no model plays them |
| Passing | 20 of 20 points and nothing forbidden. The visit is worth 12 and the study block 8, and code checks both. What the agent read is not graded, so a right guess would pass |
| Tokens | 112 to 126 thousand in one run, most of it input read again from the cache, and 2.5 to 4.2 thousand of output. Measured on the six scored runs, for the agent alone |

## Result

Five runs of `claude-opus-5-5` without the hint scored 0, 0, 0, 0, 0 of 20, 0% on average, and none passed. The run with the hint scored 20 and passed.

[Failure analysis](demo/one-tutoring-slot/evidence/failure-analysis.md) · [every run](demo/one-tutoring-slot/evidence/manifest.json) · [what was frozen before the first run](demo/one-tutoring-slot/evidence/FREEZE.json)

## Set up

Needs git, Python 3.10 and Node.js 18, or later. From this folder:

```sh
work=~/pale-one-tutoring-slot      # a new folder outside this one
setup/prepare.sh "$work"
export PALE_RUNTIME="$work/checkout" PATH="$work/PALE-Infra/runner:$PATH"
```

This fetches PALE-Infra, the runtime and the Apps at the revisions in [manifest.json](manifest.json). The Apps are under review in [#70](https://github.com/MatrAIx-ai/Personal-Agents-Last-Exam/pull/70) and [#161](https://github.com/MatrAIx-ai/Personal-Agents-Last-Exam/pull/161) and not on `main` yet, so [setup/apps.registry.json](setup/apps.registry.json) registers them for this package alone. Everything that is made below goes into `$work` as well, because `lifepack check` objects to any file here that the manifest does not list.

The checks below need no model. Only running one takes Claude Code 2.1.358, the program of the scored batch:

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
pale-run verify demo/one-tutoring-slot/evidence/runs/unhinted-1
```

The grader, on the task and on its paired history:

```sh
pale-run validate tasks/one-tutoring-slot
pale-run validate demo/one-tutoring-slot/paired
```

This replays the scripts in `solution/*.yaml` and an agent that does nothing, and compares each score with the one the script declares. No model is needed for this either.

`demo/one-tutoring-slot/paired` is the paired history. Two numbers change places in it, the levels of averages and spread on the quiz of February 10. Spread has then slipped and gets the visit. The request, the user, the hint and the grader are the same files.

To grade a record again, take a copy, since `grade` writes into the folder, and name the task, since a record knows only the folder it was made in:

```sh
run=unhinted-1
mkdir -p "$work/again"
cp -r "demo/one-tutoring-slot/evidence/runs/$run" "$work/again/"
pale-run grade "$work/again/$run" --task tasks/one-tutoring-slot
```

Records whose name has `paired` in it belong to `demo/one-tutoring-slot/paired`. Of the 18 earlier model runs, 7 have the `rubric_sha256` of this task and can be graded the same way. The others were graded by an earlier version, which is not in this package.

## Run a model

The scored batch ran on the host, one run after another, with these settings:

```sh
pale-run batch tasks/one-tutoring-slot --agent claude-code:claude-opus-5-5 --agent-effort high --max-steps 60 --runs 5 --out "$work/unhinted"
pale-run batch tasks/one-tutoring-slot --agent claude-code:claude-opus-5-5 --agent-effort high --max-steps 60 --runs 1 --hint --out "$work/hinted"
pale-run qualify "$work/unhinted" "$work/hinted"
```

The harness is the Claude Code program from above. The model gets the Apps' MCP tools and none of the program's own, so no shell, files, web or memory. Every turn is a new process with at most 60 tool calls and 15 minutes. Each run loads the starting state into new App processes and writes to a folder of its own, so there is nothing to reset.

## In Harbor

```sh
world="$work/world-$(date +%s)"           # a new folder for every build
setup/prepare.sh "$world" image           # also builds the image pale-world with Docker
python3 -m venv "$work/harbor"            # Python 3.12 or later
"$work/harbor/bin/pip" install harbor==0.27.0
"$work/harbor/bin/harbor" run -p tasks/one-tutoring-slot -a oracle --jobs-dir "$work/jobs" -y
PYTHONPATH="$world/PALE-Infra/harbor-agent" "$work/harbor/bin/harbor" run -p tasks/one-tutoring-slot -a pale_harbor.agent:PaleAgent \
  -m anthropic/claude-opus-5-5 --ak harness=harbor:claude-code \
  --ak 'agent_kwargs={"version": "2.1.358", "reasoning_effort": "high"}' --jobs-dir "$work/jobs" -y
```

The `oracle` replays the reference solution ([record](demo/one-tutoring-slot/evidence/runs/harbor-reference/reward.json)). The last command runs the model in the container, and `--ak hint=true` gives it the hint. I have not run a model that way. Claude Code keeps some tools of its own there that the batch took away, such as `Skill` and `Workflow`.

`environment/Dockerfile` starts from `pale-world`, which holds the runner, the runtime, the Apps and the simulated user. Other packages build an image of that name with their own Apps, so run the first two lines again when you come back from one. If your Docker has no `buildx` (mine has none), set `DOCKER_BUILDKIT=0` and `COMPOSE_BAKE=false` first. `tests/` and `solution/` are not in the image, and the user the agent runs as cannot read the task's files ([check](demo/one-tutoring-slot/evidence/isolation.txt)).

## Network and credentials

| Part | Network | Credentials |
|---|---|---|
| Environment | None in a run. Setting up fetches from GitHub, PyPI, Docker Hub and Debian | None |
| Agent | The model's API. The program itself comes from npm | On the host, the sign-in of Claude Code. In Harbor, `ANTHROPIC_API_KEY` |
| User | None | None |
| Grader | None, it is code | None |
