# Lesson enforcement (Max, 2026-12-17: "Everything needs to check the vault")

A lesson is **wired** only when a check enforces it: a script, test or CI job that fails the run.
Recipe text and thread habits do not count.

- `registry.json`: one row per LITMUS lesson in the vault's `Tasks/lessons.md` since 12-10, with its
  strength (`gate`, `prose`, `process`, `gap`) and the file(s) that enforce it.
- `lesson_check.py`: CI mode checks every named path exists and every `gate` row has a test or gate.
  Coverage mode (`--lessons <vault>/Tasks/lessons.md`) exits 1 for any lesson with no registry row. The
  nightly lessons run calls it; a new lesson without a row ends in `ALERT LESSONS`.
- `preflight.py --task <name> [--step <n>]`: every scheduled task runs it first and again before each major
  step. It prints the lessons that apply to the task (the unwired ones are yours to apply by hand), reads the
  newest lessons and rules live from the vault, and lists vault lessons with no registry row. Exit 3 = the
  vault was unreadable: stop and ALERT.
- `prompt_lint.py`: a task's own prompt overrides every repo recipe, so the prompt text is linted for the
  preflight line, the ALERT rule and retired branches or hosts (`litmus-live`, `litmustimes.com` as a check URL).

Adding a lesson: add its row (and the check) in the same PR that writes it into `Tasks/lessons.md`.
