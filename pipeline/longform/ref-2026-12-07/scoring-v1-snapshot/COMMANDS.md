# COMMANDS: scoring the weekly long-form (run only after Max gives the word to score)

Nothing here has been run. Everything is $0: the meter runs `claude -p --model opus` through `local-meter.mjs` on 127.0.0.1:8798
(never the paid meter on 8796), and the duck readers are Opus subagents. Inputs: `meter/video-plan.json` (65 lines, 43 NEW,
22 CARRIED), `duck/r1` and `duck/r2` (39 lines in 7 groups). LINES.md lists every line and its status.

```bash
L=~/litmus-shorts-work/weekly-long-2026-12-07/scoring
M=$L/meter
```

## 0. Before starting
```bash
lsof -nP -iTCP:8798 -sTCP:LISTEN        # must print nothing; if a meter is already there, find whose it is before touching it
ls $M                                   # must hold no dial-*.json / readings-*.json from an earlier attempt you did not mean to resume
```

## 1. Start the local meter (as the Short started it)
The Short started it from its own folder with `--experimental-transform-types` (local-meter.mjs imports the meter's `router.ts`),
and kept the PID next to the run. The lead's shorter form (`MODEL=opus PORT=8798 node ~/litmus-shorts-work/huang-long/local/local-meter.mjs`)
leaves the flag out; Node here is v24.14.0, so plain type stripping may be enough, but only the form below has been seen to work.
```bash
cd ~/litmus-shorts-work/huang-long/local && (MODEL=opus PORT=8798 nohup node --experimental-transform-types local-meter.mjs > $M/local-meter.out 2>&1 & echo $! > $M/local-meter.pid)
for i in $(seq 1 20); do curl -s http://127.0.0.1:8798/local/status && break; python3 -c "import time;time.sleep(1)"; done; echo; cat $M/local-meter.pid
```
Expect `{"scorer":"claude -p --model opus",...}` and `local meter on 127.0.0.1:8798, model opus` in local-meter.out.

## 2. Meter: three runs, then verdicts, then combine
```bash
bash $M/run-meter.sh       # seeds the 22 carried lines from the Short's own runs (seed-carried.py), then asks only the 43 NEW lines, x3 runs, dial + readings
tail -n1 $M/dial-*.log $M/readings-*.log     # each: "wrote ...; 43 asked, 0 dropped, N s, $0.00000"
bash $M/verdicts.sh        # 5 groups x 3 runs, whole-answer verdict per group (every group has >= 3 lines, so none is refused)
cat $M/*-verdict-*.err     # must be empty
cd $M && python3 combine.py   # writes meter-combined.json; each line says carried_from (Short) or null (NEW)
```
If a log shows dropped lines, run `bash $M/run-meter.sh` again: the scorers are resumable and ask only what is missing.
seed-carried.py refuses (exit 1) if a carried line's text in video-plan.json is not the Short's text word for word.

## 3. Duck readers (D1), two blind reads, launched the way the Short launched them
The Short's two D1 readers (readings/duck/r1, r2) were launched by its countdown-builder subagent (session c4ae0087,
2026-12-07 16:57:14Z and 16:57:16Z) with the **Agent tool**, two separate background subagents launched together:
`subagent_type: "general-purpose"`, `model: "opus"`, `run_in_background: true`, one per folder. Not `claude -p`, not a script.
Launch both in one message (they are independent of the meter and can run while step 2 runs). Prompt for r1 (r2: swap r1 and r2 everywhere):

> You are an independent reader for the LITMUS scoring method. Your complete instructions are in the file /Users/maxsheahan/litmus-shorts-work/weekly-long-2026-12-07/scoring/duck/r1/README.md . Read it first and follow it exactly. Work only inside that folder. Do not open any other folder (in particular never open ../r2, or anything outside duck/r1). No web access. No paid API calls of any kind. Your final message: whether the final compute run exited 0 (and what remains if not), then per group each line id with the label compute gave it, and one line per group with the group result as compute reports it.

(That is the Short's prompt word for word with the folder changed and "../../caller" dropped, since there is no caller folder here.)

## 4. Duck compute
Each reader runs it itself, as README.md tells it: first run saved untouched to `out/first-run.txt`, then fixes and re-runs until exit 0:
```bash
cd $L/duck/r1 && /Users/maxsheahan/LITMUS2/.claude/worktrees/scoring-rebuild/litmus-server/node_modules/.bin/tsx kit/scripts/inhouse/v2/compute-v2.mts duck .
```
Then check it yourself on COPIES (the Short's audit found that re-running inside a reader folder rewrites its out/ducked.json):
```bash
for r in r1 r2; do
  ( cd $L/duck/$r && shasum -a 256 -c ../MANIFEST-$r.sha256 --quiet ) || echo "$r: INPUTS CHANGED, refuse this read"
  C=$(mktemp -d)/$r; cp -R $L/duck/$r $C; cp $L/duck/$r/out/ducked.json $C.ducked.orig
  ( cd $C && /Users/maxsheahan/LITMUS2/.claude/worktrees/scoring-rebuild/litmus-server/node_modules/.bin/tsx kit/scripts/inhouse/v2/compute-v2.mts duck . ; echo "exit $?" )
  cmp $C/out/ducked.json $C.ducked.orig && echo "$r: ducked.json reproduces"
done
```
Carried ids (z1-*, z2-*, b1-1..3, l1-2..8) keep the Short's labels (LINES.md); their new reads are a consistency check only.
The two reads agreeing is the bar the Short used ("two blind Opus reads agree"); where they split, say so (the Short's b1-1..3 split r1 none / r2 Ducked).

## 5. Stop the meter, prove it gone
```bash
kill $(cat $M/local-meter.pid); python3 -c "import time;time.sleep(1)"
ps -p $(cat $M/local-meter.pid) >/dev/null && echo STILL RUNNING || echo meter gone
lsof -nP -iTCP:8798 -sTCP:LISTEN; pgrep -fl 'local-meter.mjs' || echo no local-meter left
```
Check `pgrep -fl 'claude -p'` too: a killed server can leave a child `claude -p` mid-call.

## Run time, measured from the Short's logs, and what it implies here

| step | the Short (measured) | source |
|---|---|---|
| meter server up | 4 s or less (vh: server 13:21:14, first log 13:21:23 with 2 lines scored) | meter-run-vh file times |
| dial + readings, 6 processes at once, PARALLEL=6 | 20 lines: 20 to 27 s per process (meter-run, server 09:53:22, done 09:53:56); 3 lines: 5 to 8 s (banks, johnson); 4 lines: 7 to 10 s (1b) | `*.log` "N s" lines, run-meter.log |
| verdicts | 12 real calls (6 instant nulls for groups under 3 lines): scored 09:54:11, last verdict 09:54:19, 8 s; 1b: 3 calls, 5 to 6 s | `*-verdict-*.json` file times |
| combine | under 1 s | |
| D1 reader, one agent | 33 lines / 8 groups: 74 s and 82 s (16:57:14 to 16:58:36Z, 16:57:16 to 16:58:30Z), compute fix loop included; 3 lines (v11 banks): 28 s and 31 s | subagent transcripts in session c4ae0087, out/*.json file times |

Here: 43 NEW lines per process (the 22 carried are not asked). Scaling the 20-line run linearly gives about 45 to 60 s for dial +
readings; verdicts: 15 calls, about 5 to 10 s. Two D1 readers on 39 lines / 7 groups: about 1.5 min each, in parallel with the meter.
So about 2 to 3 minutes of wall clock from starting the server to both reads and meter-combined.json, plus the time to launch
and check. The scaling is an inference from the measured runs, not a measurement of this one; a first compute run that reports
voids (the Short's r1 had two, fixed inside its 82 s) adds a fix loop.
