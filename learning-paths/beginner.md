# Beginner — your first handoff + pickup cycle

## Mindset shifts

1. **Sessions end.** Treat them as a finite resource. Context clears. Plan for it.
2. **Future-you is a stranger.** Write for them, not for status-report aesthetics.
3. **Verify-still-done is mandatory.** State drifts between sessions; what was done may not be done.
4. **One next step.** Not three. One. The next session knows what to start.

## Walk

1. Work on something for 30+ minutes with state to preserve
2. Run `/handoff` — answer the gap question honestly
3. Read the draft; add what's missing; save
4. End the session (clear, exit, sleep, switch machines)
5. Come back — run `/pickup`
6. Read what comes back; verify; continue

Do this 3-5 times. The habit becomes invisible.

## Common newcomer mistakes

- Writing a status report instead of a handoff
- Skipping verify commands ("I'll remember")
- Vague "next step" — "continue the work"
- Treating HANDOFF.md as a journal — it's a baton pass

## Next to Claude Code's own memory and resume

Claude Code already keeps two things between sessions: the conversation, and auto memory. The plugins replace neither. They add a file a person can read, and a pass you start yourself.

| You want to | Built into Claude Code | This pack |
|---|---|---|
| Go on with earlier work | `claude --continue` reopens the most recent conversation in the current directory. `claude --resume` reopens one by session ID or name, or lets you pick from a list. Both bring the stored conversation back with its history, from the transcript on this machine. | `/handoff` writes a short `HANDOFF.md`: what is done, what is not, how to verify it, one next step. `/pickup` reads it in a fresh session, re-runs the verify commands and marks each item still done, drifted or not checkable. |
| Keep what was learned | Auto memory: notes Claude writes itself as it works, in `~/.claude/projects/<project>/memory/`. The first 200 lines or 25KB of `MEMORY.md`, whichever comes first, load at session start. | `/absorb` is a pass you invoke. It writes topic files and keeps `MEMORY.md` a one-line-per-entry index. With no setup it writes into that same auto memory folder, so its notes load the same way. |

The limits and the folder are from the Claude Code docs: https://code.claude.com/docs/en/memory

When to use which:

- **Same machine, same task, and you want the conversation back**: `claude --continue`, or `claude --resume` to pick an older one.
- **A fresh session, another machine, or a teammate**: `/handoff` before you stop, `/pickup` when you start. The file sits in the project (`./HANDOFF.md` by default), so it goes where the project goes; a stored conversation stays on the machine that wrote it.
- **You are not sure the work is still in the state you left it**: `/pickup`. A reopened conversation shows what was said; it does not re-run the verify commands.
- **No command at all**: auto memory. While it is on, Claude saves notes on its own.
- **The session taught something that should outlive the task** (a decision and its reason, a rule of the domain, a preference): `/absorb` at the end. `/absorb @dry` shows the plan without writing.
- **Task state** (what is half done, the next step) goes in `HANDOFF.md`, not in memory.

## Next: [Intermediate](intermediate.md)
