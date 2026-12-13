#!/usr/bin/env python3
"""make_render23w.py: render23.mjs -> render23w.mjs (1920x1080). Every edit is an exact, asserted, single replacement."""
import sys, pathlib
s = pathlib.Path(sys.argv[1]).read_text(); out = pathlib.Path(sys.argv[2]); assert not out.exists()
def sub(a, b):
    global s; assert s.count(a) == 1, (s.count(a), a[:70]); s = s.replace(a, b)
HEAD = """// render23w (2026-12-07, LITMUS weekly long-form): render23 for a 16:9 page, 1920x1080, 30 fps. Was render23.mjs (md5 b8816c1e...).
// Usage: NODE_PATH=<dir with playwright> node render23w.mjs <spec.json> <out.mp4> <fontsource-dir> [--stills <outdir> <t>...]
//   The template named by spec.template is read from THIS file's folder. <out.mp4> and <fontsource-dir> are required in stills mode too.
// Edits against render23.mjs (search "23w"):
//  1. Page viewport 1080x1920 -> 1920x1080 (W, H constants). Frames, the body encode and the stills take their size from it.
//  2. Opening: the vertical blurred-fill (16:9 footage centered over a blurred 1080x1920 copy of itself) is replaced by a plain cover
//     fill, scale-to-cover then crop to 1920x1080: 16:9 footage fills a 16:9 frame, aspect kept, nothing blurred. Both uses (stills, concat).
//  3. Footage is not laid over the page while a slate is up (T.slates from the wide template, body-clock [start,end] pairs): the slate
//     uses the whole frame. render23 laid the footage box over every frame before T.videoUntil and relied on the slate sitting below it.
//     Stills: a time inside a slate is the page alone. Full render: the overlay's enable expression excludes the slate spans.
//  4. Guard for the known footgun: "--stills" anywhere but the 4th argument (an argument left out before it), or --stills with no out dir
//     or no times, exits 2 with the usage line instead of starting a full render.
//  5. Stills only: the opening layer is shot with the page's "slated" class cleared. In render23 a still of the opening taken right after
//     a still of a slate came out as blank paper (body.slated hides every layer but the slates and paints the page); the full render
//     was never affected, because it shoots the opening after the end card.
//  6. Not changed: footage box and scale come from the template (T.voice.video; wide01 gives 54,172 928x522, no crop, so SC is a plain
//     scale=928:522 of the 1920x1080 tape, aspect kept); fps, codecs, loudness, fades, tick track, concat are render23's.
"""
sub("// render23 (2026-12-06, audit v14)", HEAD + "// render23 (2026-12-06, audit v14)")
sub('if (!specPath || !outPath || !fonts) { console.error("usage: node render.mjs <spec.json> <out.mp4> <fontsource-dir>"); process.exit(2); }',
    'const USAGE = "usage: node render23w.mjs <spec.json> <out.mp4> <fontsource-dir> [--stills <outdir> <t>...]";\n'
    'if (!specPath || !outPath || !fonts) { console.error(USAGE); process.exit(2); }\n'
    'if (process.argv.includes("--stills") && (flag !== "--stills" || !stillDir || !stillTimes.length)) { console.error("--stills must be the 4th argument, followed by an out dir and at least one time. " + USAGE); process.exit(2); }   // 23w edit 4\n'
    'if (flag && flag !== "--stills") { console.error("unknown argument " + flag + ". " + USAGE); process.exit(2); }   // 23w edit 4\n'
    'const W = 1920, H = 1080;   // 23w edit 1')
sub("viewport: { width: 1080, height: 1920 }", "viewport: { width: W, height: H }")
sub('const BLUR = "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=40:2,eq=brightness=-0.08[bg];[fg]scale=1080:-2[fs];[bg][fs]overlay=0:(H-h)/2";',
    'const FILL = `scale=${W}:${H}:force_original_aspect_ratio=increase,crop=${W}:${H},setsar=1`;   // 23w edit 2 (was BLUR, the vertical blurred fill)\n'
    'const SLATES = T.slates || [], inSlate = (tb) => SLATES.some(([a, b]) => tb >= a && tb <= b);   // 23w edit 3\n'
    "const NOSLATE = SLATES.length ? \"*not(\" + SLATES.map(([a, b]) => `between(t,${a.toFixed(3)},${b.toFixed(3)})`).join(\"+\") + \")\" : \"\";   // 23w edit 3")
sub('"-filter_complex", `[0:v]split[a][fg];[a]${BLUR}[v];[v][1:v]overlay=0:0`, out]); continue; }',
    '"-filter_complex", `[0:v]${FILL}[v];[v][1:v]overlay=0:0`, out]); continue; }')
sub("if (tb < T.videoUntil) {", "if (tb < T.videoUntil && !inSlate(tb)) {")
sub("enable='lt(t,${(T.videoUntil ?? T.endcard).toFixed(3)})'[v]", "enable='lt(t,${(T.videoUntil ?? T.endcard).toFixed(3)})${NOSLATE}'[v]")
sub('`[0:v]fps=${FPS},split[a][fg];[a]${BLUR}[o0];[o0][1:v]overlay=0:0,format=yuv420p,setsar=1[o]', '`[0:v]fps=${FPS},${FILL}[o0];[o0][1:v]overlay=0:0,format=yuv420p,setsar=1[o]')
sub('async function openingPng(path) { await page.evaluate(() => openingLayer());', 'async function openingPng(path) { await page.evaluate(() => { document.body.classList.remove("slated"); openingLayer(); });   // 23w edit 5\n ')
out.write_text(s); print("wrote", out)
