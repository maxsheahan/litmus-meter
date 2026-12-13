#!/usr/bin/env python3
"""make_render23w2.py: render23w.mjs -> render23w2.mjs. Every edit is an exact, asserted, single replacement; never overwrites."""
import sys, pathlib
s = pathlib.Path(sys.argv[1]).read_text(); out = pathlib.Path(sys.argv[2]); assert not out.exists(), "never overwrite: " + str(out)
def sub(a, b):
    global s; assert s.count(a) == 1, (s.count(a), a[:70]); s = s.replace(a, b)
HEAD = """// render23w2 (2026-12-07, LITMUS weekly long-form, template-wide03 "Full-width band"): render23w with two edits (search "23w2"):
//  1. The footage box is read from the page: after setup(), T.voice.video = the .vbox element's frame rect (x, y, w, h, rounded; w and h
//     must be even and 16:9 within 1 px, else exit 2). render23w took it from the template script (wide02 (w1): 54,202 928x522), which
//     wide03 keeps byte for byte, so the box now lives in one place, the template's CSS. No crop (wide02 has none either).
//  2. Usage line names render23w2. Everything else, stills mode, guards, fills, fades, loudness, concat, is render23w's.
"""
sub("// render23w (2026-12-07, LITMUS weekly long-form)", HEAD + "// render23w (2026-12-07, LITMUS weekly long-form)")
sub('const USAGE = "usage: node render23w.mjs', 'const USAGE = "usage: node render23w2.mjs')   # 23w2 edit 2
sub('const T = await page.evaluate((s) => setup(s), spec);',
    'const T = await page.evaluate((s) => setup(s), spec);\n'
    'if (T.voice && T.voice.video) { const b = await page.evaluate(() => { const r = document.querySelector(".vbox").getBoundingClientRect(); return { x: Math.round(r.left), y: Math.round(r.top), w: Math.round(r.width), h: Math.round(r.height) }; });   // 23w2 edit 1\n'
    '  if (b.w % 2 || b.h % 2 || Math.abs(b.w * 9 / 16 - b.h) > 1) { console.error("footage box from .vbox is not even 16:9: " + JSON.stringify(b)); process.exit(2); }\n'
    '  T.voice.video = b; console.error("footage box (from .vbox): " + JSON.stringify(b)); }')
out.write_text(s); print("wrote", out)
