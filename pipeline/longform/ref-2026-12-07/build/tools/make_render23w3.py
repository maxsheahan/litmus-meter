#!/usr/bin/env python3
"""make_render23w3.py: render23w2.mjs -> render23w3.mjs (footage under the page). Exact, asserted, single replacements; never overwrites."""
import sys, pathlib
s = pathlib.Path(sys.argv[1]).read_text(); out = pathlib.Path(sys.argv[2]); assert not out.exists(), "never overwrite: " + str(out)
def sub(a, b):
    global s; assert s.count(a) == 1, (s.count(a), a[:70]); s = s.replace(a, b)
HEAD = """// render23w3 (2026-12-07, LITMUS weekly long-form, template-wide04: footage full frame, page overlays on top). render23w2 plus (search "23w3"):
//  1. Layer order flipped: paper, then the footage, then the page. render23/23w laid the footage OVER an opaque page screenshot, which
//     would cover every overlay of a full-frame layout. The page is now shot with a transparent background (omitBackground; wide04's body
//     is transparent except its band paper) and laid over the footage; the base under both is a paper (#F1F0ED) color source. Where no
//     footage is up (slates, end card) the page is opaque, as before. Stills and the full render both.
//  2. Full render: page frames go to ffmpeg as PNG (alpha kept) instead of JPEG; one filter graph builds paper + footage + page.
//  3. Usage line names render23w3. Footage box still from .vbox (23w2 edit 1); wide04 gives 0,0 1920x1080.
"""
sub("// render23w2 (2026-12-07", HEAD + "// render23w2 (2026-12-07")
sub('const USAGE = "usage: node render23w2.mjs', 'const USAGE = "usage: node render23w3.mjs')
sub('const FPS = 30;', 'const FPS = 30;\nconst BG = `color=c=0xF1F0ED:s=1920x1080:r=${FPS}`;   // 23w3 edit 1: the paper under footage and page')
sub('const tb = t - OPEN; await page.evaluate((x) => frame(x), tb); await page.screenshot({ path: pg });',
    'const tb = t - OPEN; await page.evaluate((x) => frame(x), tb); await page.screenshot({ path: pg, omitBackground: true });   // 23w3 edit 1')
sub('run(["-i", pg, "-ss", String(at), "-i", resolve(specDir, spec.voice.video), "-frames:v", "1", "-filter_complex", `[1:v]${SC(b)}[f];[0:v][f]overlay=${b.x}:${b.y}`, out]); }',
    'run(["-i", pg, "-ss", String(at), "-i", resolve(specDir, spec.voice.video), "-frames:v", "1", "-filter_complex", `${BG}[bg];[1:v]${SC(b)}[f];[bg][f]overlay=${b.x}:${b.y}:shortest=1[b];[b][0:v]overlay=0:0`, out]); }   // 23w3 edit 1')
sub('else run(["-i", pg, "-frames:v", "1", out]); }',
    'else run(["-i", pg, "-frames:v", "1", "-filter_complex", `${BG}[bg];[bg][0:v]overlay=0:0:shortest=1`, out]); }   // 23w3 edit 1')
sub("[f];[0:v][f]overlay=${b.x}:${b.y}:enable='lt(t,${(T.videoUntil ?? T.endcard).toFixed(3)})${NOSLATE}'[v]`",
    "[f];${BG}[bg];[bg][f]overlay=${b.x}:${b.y}:enable='lt(t,${(T.videoUntil ?? T.endcard).toFixed(3)})${NOSLATE}'[b];[b][0:v]overlay=0:0[v]`")   # 23w3 edit 2
sub('})() : [];', '})() : ["-filter_complex", `${BG}[bg];[bg][0:v]overlay=0:0:shortest=1[v]`, "-map", "[v]", "-map", "1:a"];   // 23w3 edit 2')
sub('"-c:v", "mjpeg", "-i", "-"', '"-c:v", "png", "-i", "-"')   # 23w3 edit 2
sub('const buf = await page.screenshot({ type: "jpeg", quality: 95 });', 'const buf = await page.screenshot({ type: "png", omitBackground: true });   // 23w3 edit 2')
out.write_text(s); print("wrote", out)
