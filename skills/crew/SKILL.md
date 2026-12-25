---
name: crew
description: "Hand a task to a crew of agents in Rex panes: a cheap Claude lead plans and checks, Claude Code agents write and review the code, and OpenAI agents do the research. Claude Code only, started by the user with /crew."
argument-hint: "<task>"
disable-model-invocation: true
context: fork
agent: crew-lead
allowed-tools: mcp__crew__code, mcp__crew__review, mcp__crew__research
---

Lead the crew on the task below.

- If you don't have the `mcp__crew__code` tool, don't attempt the task. Reply that the crew's tools did not start: `/crew` only works in Claude Code and needs the `crew` script, which `skill-sync` downloads. Suggest running `skill-sync` and then starting a new Claude session. Details are in `agent-crew/README.md` in the ai-setup repository.
- If the task is empty, reply by asking for one.

Task:

$ARGUMENTS
