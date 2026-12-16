#!/usr/bin/env python3
"""Dashboard v2 helpers for the Producer (producer.md step 5-dash2).

  dash2_mode.py probe            prints `direct` when `$LITMUS_CLAUDE_BIN -p` answers (scheduled cloud tasks), else `queue`
                                 (the model calls then go through claude-queue.py and the task session answers them with
                                 subagents, pipeline/reference/queue-scoring.md). Exit 0 either way.
  dash2_mode.py alert <REPORT.md> <reason>
                                 puts `ALERT: dashboard v2 NOT used: <reason>` as the first line of REPORT.md and prints it.
                                 The Producer runs it whenever it falls back to the old dashboard; a fallback is never silent
                                 (Max 2026-12-16: "just update whatever that funnel is to use the new dashboard").
"""
import os
import subprocess
import sys


def probe(binp=None, timeout=90):
    binp = binp or os.environ.get("LITMUS_CLAUDE_BIN", "claude")
    if os.path.basename(binp).startswith("claude-queue"):
        return "queue"
    try:
        p = subprocess.run([binp, "-p", "--model", "haiku", "--tools", "", "--no-session-persistence"], input="Reply with the single word ok.",
                           capture_output=True, text=True, timeout=timeout)
    except (OSError, subprocess.TimeoutExpired):
        return "queue"
    return "direct" if p.returncode == 0 and p.stdout.strip() else "queue"


def alert(report, reason):
    line = "ALERT: dashboard v2 NOT used: " + " ".join(reason.split())
    old = open(report).read() if os.path.exists(report) else ""
    with open(report, "w") as f:
        f.write(line + "\n\n" + old)
    return line


if __name__ == "__main__":
    if len(sys.argv) >= 2 and sys.argv[1] == "probe":
        print(probe())
    elif len(sys.argv) >= 4 and sys.argv[1] == "alert":
        print(alert(sys.argv[2], " ".join(sys.argv[3:])))
    else:
        sys.exit(__doc__)
