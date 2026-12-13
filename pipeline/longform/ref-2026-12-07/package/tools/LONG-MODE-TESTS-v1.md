# LONG-MODE-TESTS-v1 (2026-12-07)

Script under test: `yt_publish_long-v1.py` (copy of plugin 0.1.11 `yt_publish.py`; plugin cache untouched). No upload, no network, no credential read: every run uses the new `--offline` flag, which runs the release gate and package validation and exits before any keychain or API call.

Fixtures (ffmpeg testsrc, in a temp folder, not kept): long16x9.mp4 1920x1080 540.0 s; vertical.mp4 1080x1920 60.0 s. Package: copy of PACKAGE-long-v2.md with fake chapter times 0:00, 1:10, 2:30, 3:50, 5:20, 6:40, 8:20 (original untouched), turned into package.json by the unmodified package_to_json.py (`--video` override, `--ai-voice yes`). Fake check JSON (PASS plus md5) and a fake AUDIT (`Overall: PASS`) satisfy the gate. Variants: TBD in chapter 3; first chapter 0:05; 6:40 chapter cut to 5 s; only 2 chapters.

Changes versus the original (diff): `--long` and `--offline` flags; `parse_chapters`/`chapter_problems`; `validate(..., long=False)` branches the size/length checks; state URL is /watch?v= under --long. Original lines changed: only the validate() signature, the two Shorts length/vertical checks (now in the else branch, identical text), the validate() call, and the state url line. Gate, private-only upload, audit, tags, banned words, credentials, upload code: untouched. Not carried: the funniest-week `--audit-waived` flag (audit gate stays exactly as the plugin has it).

Run log (script: run.sh in the temp folder):
```
## 1 long + good chapters

$ python3 yt_publish_long-v1.py out-good/package.json --long --offline --check check-long16x9.json --audit AUDIT-test.md
PASS   gate                           check PASS for md5 c032deebd09995b832e88878aca341b5; audit AUDIT-test.md Overall PASS
OFFLINE validation only: no credential read, no network call (--long mode)
[exit 0]
## 2 long + TBD chapter

$ python3 yt_publish_long-v1.py out-tbd/package.json --long --offline --check check-long16x9.json --audit AUDIT-test.md
PASS   gate                           check PASS for md5 c032deebd09995b832e88878aca341b5; audit AUDIT-test.md Overall PASS
FAIL   package                        chapter line 8 reads TBD: 'TBD No. 3. Speaker Mike Johnson, booed at the tree lighting'
[exit 1]
## 3 long + first chapter 0:05

$ python3 yt_publish_long-v1.py out-first5/package.json --long --offline --check check-long16x9.json --audit AUDIT-test.md
PASS   gate                           check PASS for md5 c032deebd09995b832e88878aca341b5; audit AUDIT-test.md Overall PASS
FAIL   package                        first chapter is 0:05, must be 0:00 (YouTube needs the list to start at 0:00)
[exit 1]
## 4 vertical file with --long

$ python3 yt_publish_long-v1.py out-vert/package.json --long --offline --check check-vertical.json --audit AUDIT-test.md
PASS   gate                           check PASS for md5 146aec8572ddbf219f5dc9691e176165; audit AUDIT-test.md Overall PASS
FAIL   package                        --long: video is 1080x1920, must be 1920x1080
FAIL   package                        chapter at 8:20 is -440.0 s, YouTube needs at least 10 s: '8:20 The report card'
FAIL   package                        last chapter starts at 500 s, at or after the end of the video (60.00 s)
[exit 1]
## 5a vertical without --long (new script)

$ python3 yt_publish_long-v1.py out-vert/package.json --offline --check check-vertical.json --audit AUDIT-test.md
PASS   gate                           check PASS for md5 146aec8572ddbf219f5dc9691e176165; audit AUDIT-test.md Overall PASS
OFFLINE validation only: no credential read, no network call
[exit 0]
## extra: chapter under 10 s

$ python3 yt_publish_long-v1.py out-short10/package.json --long --offline --check check-long16x9.json --audit AUDIT-test.md
PASS   gate                           check PASS for md5 c032deebd09995b832e88878aca341b5; audit AUDIT-test.md Overall PASS
FAIL   package                        chapter at 6:40 is 5.0 s, YouTube needs at least 10 s: '6:40 No. 1. President Trump, asked about Russia and Ukraine'
[exit 1]
## extra: only 2 chapters

$ python3 yt_publish_long-v1.py out-two/package.json --long --offline --check check-long16x9.json --audit AUDIT-test.md
PASS   gate                           check PASS for md5 c032deebd09995b832e88878aca341b5; audit AUDIT-test.md Overall PASS
FAIL   package                        2 chapter(s) found, YouTube needs at least 3
[exit 1]
## extra: 16:9 long file WITHOUT --long (Shorts checks refuse)

$ python3 yt_publish_long-v1.py out-good/package.json --offline --check check-long16x9.json --audit AUDIT-test.md
PASS   gate                           check PASS for md5 c032deebd09995b832e88878aca341b5; audit AUDIT-test.md Overall PASS
FAIL   package                        video is 540.00 s, over the 180 s Shorts limit
FAIL   package                        video is 1920x1080, not vertical
[exit 1]
## extra: audit gate still bites under --long (audit says FAIL)

$ python3 yt_publish_long-v1.py out-good/package.json --long --offline --check check-long16x9.json --audit AUDIT-fail.md
REFUSE gate                           AUDIT-fail.md says Overall FAIL, not PASS
REFUSED: nothing uploaded, no API call made (exit 2)
[exit 2]
```

Test 5, 'without --long behaves as before', proven by differential: validate() from the ORIGINAL plugin file and from the new file, same package.json, no --long:
```
out-vert original validate == new validate (no --long): True | problems: 0
out-good original validate == new validate (no --long): True | problems: 2
out-tbd original validate == new validate (no --long): True | problems: 2
out-first5 original validate == new validate (no --long): True | problems: 2
out-two original validate == new validate (no --long): True | problems: 2
out-short10 original validate == new validate (no --long): True | problems: 2
```
The vertical 60 s file passes the Shorts checks in both (0 problems), and the 16:9 file fails them in both (2 problems: over 180 s, not vertical). The original's own --dry-run cannot be run offline (it refreshes the token), so the original validate() was called directly.

Not covered: the live upload, token refresh, and --make-public/--verify paths (no network by instruction). Under --long, --make-public's oEmbed read-back still queries a /shorts/ URL (unchanged from the original); check it by eye on the first long upload. package_to_json.py needed no change, so there is no package_to_json-long copy.
