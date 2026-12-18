// Piece cache for the silent video: draw only the pieces whose picture changed since the last run.
// renderPieces({ N, FPS, CHUNK, baseKey, frameKey(f) -> string, draw(c0, c1, tmpFile) -> Promise, dir })
// A piece is [c0, c1) frames, named by its start and a hash of baseKey + every frameKey in it; a file that exists is reused.
import { createHash } from "node:crypto";
import { existsSync, mkdirSync, renameSync } from "node:fs";
import { join } from "node:path";

export async function renderPieces({ N, FPS, CHUNK, baseKey, frameKey, draw, dir }) {
  mkdirSync(dir, { recursive: true });
  const per = CHUNK * FPS, files = [], drawn = [], reused = [];
  for (let c0 = 0; c0 < N; c0 += per) {
    const c1 = Math.min(N, c0 + per), h = createHash("sha1").update(baseKey).update(`${FPS}:${c0}:${c1}`);
    for (let f = c0; f < c1; f++) h.update(await frameKey(f));
    const file = join(dir, `${String(c0).padStart(6, "0")}-${h.digest("hex").slice(0, 16)}.mp4`); files.push(file);
    if (existsSync(file)) { reused.push(c0 / FPS); continue; }
    const tmp = file + ".part"; await draw(c0, c1, tmp); renameSync(tmp, file); drawn.push(c0 / FPS);
  }
  return { files, drawn, reused };
}
