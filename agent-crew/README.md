# 🧑‍✈️ agent-crew

A cheap Claude model leads, Claude Code writes the code, and OpenAI does the
research. Every agent works in its own [Rex](https://www.superlogical.com/rex)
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
└──────────────────────┴──────────────────────┘
```

## 📋 Requirements

- Rex, with `crew` started from a terminal inside it
- [Claude Code](https://claude.com/product/claude-code), signed in (`claude`)
- [Codex CLI](https://openai.com/codex/), signed in (`codex login`)
- Python 3.9 or later, with no extra packages

Both CLIs use whatever login you already have, subscription or API key.

## 🚀 Usage

Put `crew` on your `PATH` once, from this folder:

```bash
mkdir -p ~/.local/bin && ln -s "$PWD/crew" ~/.local/bin/crew
```

Then, in a Rex terminal, from your project (ideally on a new git branch):

```bash
crew "Add rate limiting to the login API, with tests"
```

The lead is an ordinary Claude Code session, so you can keep talking to it while
agents work. Anything after `crew` is passed on to `claude`.

- **Stop one agent:** press Ctrl+C in its pane, or close the pane. The lead is told.
- **Stop everything:** quit the lead. Running agents stop within a few seconds.
- **Finished panes** stay open to read. Beyond four agents, the oldest finished one closes.
- **Full logs** are in `~/.local/state/crew/`, one folder per run.

You can't type to an agent in its pane. Ask the lead to pass something on; it can
continue an earlier agent with its context intact.

## ⚙️ Settings

Set these in the terminal where you start `crew`, or in your shell's startup file.

| Variable | Default | What it does |
|---|---|---|
| `CREW_LEAD_MODEL` | `haiku` | Model for the lead |
| `CREW_CODER_MODEL` | your Claude Code default | Model for coders |
| `CREW_RESEARCH_MODEL` | `gpt-6.3-astra` | Model for researchers |
| `CREW_CODER_BUDGET` | `5` | Limit in USD for each coding task |

To change how the lead behaves, edit [`lead.md`](lead.md).

## ⚠️ Good to know

- **Permissions:** the lead can only read files and delegate. Coders run in Claude
  Code's auto mode, where a classifier reviews risky actions and anything that would
  need your approval is refused. They still run commands on your machine, so review
  the diff.
- **Data:** researchers get only the question, start in an empty folder and run in a
  read-only sandbox. Read-only is not no access: Codex could still read other files on
  your machine.
- **Cost:** the budget covers coding tasks only. The lead and the researchers have no limit.
- **Parallel work:** researchers run in parallel. Coders take turns, because they share
  one working tree.
- **Login or key not found in a pane?** Agent panes read your shell's startup files, not
  variables you exported by hand in one terminal.
