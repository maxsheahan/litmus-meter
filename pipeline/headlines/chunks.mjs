// Piece cache for the silent video: draw only the pieces whose picture changed since the last run.
// renderPieces({ N, FPS, CHUNK, baseKey, frameKey(f) -> string, draw(c0, c1, tmpFile) -> Promise, dir })
// A piece is [c0, c1) frames, named by its start and a hash of baseKey + every frameKey in it; a file that exists is reused.
// Returns { files, drawn, reused, pieces: [{ c0, c1, file, drawn }] } (render.json records pieces for checks.py).
//
// What a frame key covers (2026-12-18: a re-run after a one-beat fix reused 0 of 21 pieces). The key was the whole stage
// DOM, hidden items included, plus every byte of work/assets and layers/, so any text or asset change anywhere re-keyed
// every piece. Now a frame's key is only what is on screen: the outerHTML of each stage element that is not at opacity 0
// (shownHtml, run in the page), plus a content hash of each file those elements name (keyWithFiles).
import { createHash } from "node:crypto";
import { existsSync, mkdirSync, readFileSync, renameSync } from "node:fs";
import { join } from "node:path";
import { fileURLToPath } from "node:url";

export async function renderPieces({ N, FPS, CHUNK, baseKey, frameKey, draw, dir }) {
  mkdirSync(dir, { recursive: true });
  const per = CHUNK * FPS, files = [], drawn = [], reused = [], pieces = [];
  for (let c0 = 0; c0 < N; c0 += per) {
    const c1 = Math.min(N, c0 + per), h = createHash("sha1").update(baseKey).update(`${FPS}:${c0}:${c1}`);
    for (let f = c0; f < c1; f++) h.update(await frameKey(f));
    const file = join(dir, `${String(c0).padStart(6, "0")}-${h.digest("hex").slice(0, 16)}.mp4`); files.push(file);
    if (existsSync(file)) { reused.push(c0 / FPS); pieces.push({ c0, c1, file, drawn: false }); continue; }
    const tmp = file + ".part"; await draw(c0, c1, tmp); renameSync(tmp, file); drawn.push(c0 / FPS);
    pieces.push({ c0, c1, file, drawn: true });
  }
  return { files, drawn, reused, pieces };
}

// Runs in the page (p.evaluate(shownHtml, "root")): the stage elements that paint at this frame. Every child of #root is
// an item whose opacity frame() sets each frame (the captions box included), so opacity 0 means not drawn.
export function shownHtml(rootId) {
  return [...document.getElementById(rootId).children].filter((e) => parseFloat(e.style.opacity) !== 0).map((e) => e.outerHTML);
}

// The file:// URLs named in a serialized DOM or a stage page, as paths (sorted, unique).
export function fileRefs(s) {
  const out = new Set();
  for (const m of String(s).matchAll(/file:\/\/[^"'()\s&<>]+/g)) { try { out.add(fileURLToPath(m[0])); } catch {} }
  return [...out].sort();
}

// sha1 of a file's bytes, cached for the run (the files do not change while the video draws); "missing" when unreadable.
export function fileHasher() {
  const memo = new Map();
  return (p) => {
    if (!memo.has(p)) { let h = "missing"; try { h = createHash("sha1").update(readFileSync(p)).digest("hex"); } catch {} memo.set(p, h); }
    return memo.get(p);
  };
}

// A key for some markup: the markup itself plus the content hash of every file it names.
export function keyWithFiles(html, hashOf) {
  const s = Array.isArray(html) ? html.join("\n") : String(html);
  return s + "\n" + fileRefs(s).map((p) => `${p}=${hashOf(p)}`).join("\n");
}
