# 🧑‍✈️ agent-crew

A cheap Claude model leads, Claude Code writes and reviews the code, and OpenAI does
the research. Every agent works in its own [Rex](https://www.superlogical.com/rex)
pane, so you can watch them all at once.

```
┌──────────────────────┬──────────────────────┐
│ lead                 │ researcher-1         │
│ Claude Code on Haiku │ Codex + web search   │
│                      ├──────────────────────┤
│ plans, delegates,    │ researcher-2         │
│ checks; you chat     ├──────────────────────┤
│ with it here         │ coder-1              │
│                      │ Claude Code          │
│                      ├──────────────────────┤
│                      │ reviewer-1           │
│                      │ Claude Code, no edits│
└──────────────────────┴──────────────────────┘
```

## 📋 Requirements

- Rex, with `crew` started from a terminal inside it
- [Claude Code](https://claude.com/product/claude-code), signed in (`claude`)
- [Codex CLI](https://openai.com/codex/), signed in (`codex login`)
- Python 3.9 or later, with no extra packages

Both CLIs use whatever login you already have, subscription or API key.

## 🚀 Usage

Install it once:

- **For the `/crew` skill**, run [`skill-sync`](../skill-sync/README.md). It installs the
  skill and its lead agent, and downloads this script. Start a new Claude session afterwards.
- **For the `crew` command**, link the script into your `PATH`, from this folder:

  ```bash
  mkdir -p ~/.local/bin && ln -s "$PWD/crew" ~/.local/bin/crew
  ```

Then work from your project, ideally on a new git branch. There are two ways to start.

**As a command**, in a Rex terminal, for bigger jobs you want to steer:

```bash
crew "Add rate limiting to the login API, with tests"
```

The lead is an ordinary Claude Code session, so you can keep talking to it while
agents work. Anything after `crew` is passed on to `claude`.

**As a skill**, in a Claude Code session that runs in a Rex terminal, to hand off a
well-defined task:

```text
/crew Add rate limiting to the login API, with tests
```

The lead then works in the background as a subagent, and its summary comes back to
your chat. It sees only what you type after `/crew`, not the conversation so far. To
follow up, ask your session to pass a message to the crew. Your session keeps its own
model and tools; the lead is still on Haiku and still can't edit files.

- **Stop one agent:** press Ctrl+C in its pane, or close the pane. The lead is told.
- **Stop everything:** quit the lead, or press Ctrl+C in your chat if you used `/crew`.
  Running agents stop within a few seconds.
- **Finished panes** stay open to read. Beyond four agents, the oldest finished one
  closes. A new `/crew` closes the finished panes of the previous one.
- **Full logs** are in `~/.local/state/crew/`, one folder per run.

Unless a change only touches comments, docs or formatting, the lead has a **reviewer** look
for problems and sends real ones back to the coder. The reviewer gets your goal and the git diff, not the coder's own
report. To have existing work reviewed, ask for that: `crew "Review this branch against
main"`.

You can't type to an agent in its pane. Ask the lead to pass something on; it can
continue an earlier agent with its context intact.

## ⚙️ Settings

Set these in the terminal where you start `crew` or `claude`, or in your shell's startup
file.

| Variable | Default | What it does |
|---|---|---|
| `CREW_LEAD_MODEL` | `haiku` | Model for the lead (`crew` command only) |
| `CREW_CODER_MODEL` | your Claude Code default | Model for coders |
| `CREW_REVIEW_MODEL` | your Claude Code default | Model for reviewers |
| `CREW_RESEARCH_MODEL` | `gpt-6.3-astra` | Model for researchers |
| `CREW_CODER_BUDGET` | `5` | Limit in USD for each coding or review task |

The lead's instructions are in [`agents/crew-lead.md`](../agents/crew-lead.md), for both
the command and the skill. The skill's lead model is set there too.

## ⚠️ Good to know

- **Permissions:** the lead can only read files and delegate. Coders run in Claude
  Code's auto mode, where a classifier reviews risky actions and anything that would
  need your approval is refused. They still run commands on your machine, so review
  the diff.
- **Reviews:** a reviewer can only read, so it doesn't run the tests. It needs a git
  repository, and it sees every uncommitted change, including your own.
- **Data:** researchers get only the question, start in an empty folder and run in a
  read-only sandbox. Read-only is not no access: Codex could still read other files on
  your machine.
- **Cost:** the budget covers coding and review tasks only. The lead and the researchers have no limit.
- **Parallel work:** researchers run in parallel. Coders and reviewers take turns, because
  they share one working tree.
- **Login or key not found in a pane?** Agent panes read your shell's startup files, not
  variables you exported by hand in one terminal.
