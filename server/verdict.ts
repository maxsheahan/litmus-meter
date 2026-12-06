// The whole-listen verdict, scored the way the LITMUS site scores an article
// (Max, 2026-10-07: "the goal is to have this mimic what the website does").
//
// SOURCE: litmus-server/src/scoring/composite.ts in the LITMUS repo
// (github.com/blueandyellow44/litmus), as it stood on 2026-10-07
// (weightedBase, fallacyFloor, applyFloors, computeComposite), and the binding
// rules in calibration.ts. The model judges five dimensions and sets flags;
// the number is computed here, never by the model. Adapted for a speech, and
// only this:
//   headline        -> framing: how the speaker frames the subject overall
//                      (the site's HIGH-weight headline slot, weight 2)
//   loaded_headline -> loaded_framing (floors framing at 3.0)
//   emotional_lede  -> emotional_open: alarm or grievance before facts
//                      (floors structure at 3.0)
//   opinion_column  -> advocacy_speech: a rally, stump speech or other speech
//                      made to persuade (a label only; its 2.5 floor was
//                      removed from the site and from here on 2026-10-10)
//   register        -> always "news": political speech gets no exemption.

import { bandOf } from "./synopsis.ts";
import { FALLACY_DEF, VERDICT_FALLACIES } from "./labels.ts";

export interface VerdictDimensions {
  framing: number;
  language: number;
  sourcing: number;
  fallacies: number;
  structure: number;
}

export interface VerdictFlags {
  loadedFraming: boolean;
  emotionalOpen: boolean;
  fallacyCount: number; // always the number of named fallacies that passed the words check
  fallacyNames?: string[];
  oneSidedSourcing: boolean;
  advocacySpeech: boolean;
}

export interface Verdict {
  score: number;
  band: string;
  base: number;
  raised: string[];
  dims: VerdictDimensions; // after the flag floors: the parts the score was computed from
}

const LANGUAGE_WEIGHT = 2; // news register, as on the site
const FRAMING_WEIGHT = 2;
const PAIR_FLOOR = 3.5;
const EXTREME_PAIR = 4.5;
const FLAG_FLOOR = 3.0;

export function fallacyFloor(count: number): number {
  if (count <= 0) return 0;
  if (count === 1) return 2.5;
  if (count === 2) return 3.2;
  return 4.0;
}

export function computeVerdict(d: VerdictDimensions, f: VerdictFlags): Verdict {
  const dims = { ...d };
  const raised: string[] = [];
  const raise = (k: keyof VerdictDimensions, floor: number, why: string) => {
    if (dims[k] < floor) {
      dims[k] = floor;
      raised.push(why);
    }
  };
  if (f.loadedFraming) raise("framing", FLAG_FLOOR, "loaded framing");
  if (f.emotionalOpen) raise("structure", FLAG_FLOOR, "alarm before facts");
  const ff = fallacyFloor(f.fallacyCount);
  const named = f.fallacyNames?.length ? `: ${f.fallacyNames.join(", ")}` : "";
  if (ff > 0) raise("fallacies", ff, `${f.fallacyCount} distinct logical fallac${f.fallacyCount === 1 ? "y" : "ies"}${named}`);
  if (f.oneSidedSourcing) raise("sourcing", FLAG_FLOOR, "one-sided on a contested claim");

  const base =
    (FRAMING_WEIGHT * dims.framing + LANGUAGE_WEIGHT * dims.language + dims.sourcing + dims.fallacies + dims.structure) /
    (FRAMING_WEIGHT + LANGUAGE_WEIGHT + 3);
  let value = base;
  if (f.loadedFraming && f.emotionalOpen && value < PAIR_FLOOR) {
    value = PAIR_FLOOR;
    raised.push("loaded framing together with alarm before facts");
  }
  if (dims.framing >= EXTREME_PAIR && dims.language >= EXTREME_PAIR && value < EXTREME_PAIR) {
    value = EXTREME_PAIR;
    raised.push("alarm framing together with extreme language");
  }
  // No floor for a speech made to persuade (removed 2026-10-10). It was the
  // site's opinion-column floor carried over, and Max ruled against both:
  // "Even if I'm being persuasive, doesn't mean that I'm being hyperbolic. You
  // can be persuasive and grounded."
  // Every speech this meter hears is made to persuade, so the floor told
  // speakers apart by nothing and only moved the bottom of the scale to 2.5:
  // in the 2026-10-10 era check it put 14 of 29 debate answers at exactly 2.5,
  // answers that read 1.8 to 2.5 on their language. advocacySpeech stays on
  // the record as a label; it no longer moves the score.
  const score = Math.max(1, Math.min(5, Math.round(value * 10) / 10));
  return { score, band: bandOf(score), base: Math.round(base * 100) / 100, raised, dims };
}

function dim(v: unknown): number | null {
  return typeof v === "number" && Number.isFinite(v) && v >= 1 && v <= 5 ? Math.round(v * 10) / 10 : null;
}

export interface NamedFallacy {
  name: string;
  words: string; // verbatim from one transcript line
  def: string;
}

const VERDICT_FALLACY_SET = new Set<string>(VERDICT_FALLACIES);
const MAX_FALLACY_WORDS = 25;

// Keeps a named fallacy only when its name is on the list and its words are
// verbatim text of a transcript line (the same check as the underlines). One
// entry per name. What is dropped is not counted (Max, 2026-11-30, "mtere
// needs to name fallacies": a count with no name is not shown).
export function validateFallacies(raw: unknown, transcript: string[]): NamedFallacy[] {
  if (!Array.isArray(raw)) return [];
  const out: NamedFallacy[] = [];
  for (const f of raw.slice(0, 12)) {
    if (!f || typeof f !== "object") continue;
    const { name, words } = f as Record<string, unknown>;
    if (typeof name !== "string" || typeof words !== "string" || !VERDICT_FALLACY_SET.has(name)) continue;
    if (out.some((o) => o.name === name)) continue;
    // Evidence, not an underline: up to MAX_FALLACY_WORDS words, verbatim in one line (case aside).
    // The eight-word underline cap dropped Hassett's Cherry-picking quote (18 words) on 2026-11-30.
    // A quote that runs across two lines is tried whole, then sentence by sentence; the first
    // verbatim piece wins (Hassett's Cherry-picking quote spanned two lines, 34 words, 2026-11-30).
    const w = words.trim().replace(/^["\u201C]|["\u201D]$/g, "");
    const pieces = [w, ...w.split(/(?<=[.!?])\s+/)];
    let verbatim: string | undefined;
    for (const piece of pieces) {
      const n = piece.split(/\s+/).length;
      if (n < 2 || n > MAX_FALLACY_WORDS) continue;
      for (const line of transcript) {
        const at = line.toLowerCase().indexOf(piece.toLowerCase());
        if (at !== -1) { verbatim = line.slice(at, at + piece.length); break; }
      }
      if (verbatim) break;
    }
    if (!verbatim) continue;
    out.push({ name, words: verbatim, def: FALLACY_DEF[name] ?? "" });
  }
  return out;
}

export interface ParsedVerdict {
  fallacies: NamedFallacy[];
  dims: VerdictDimensions;
  flags: VerdictFlags;
  why: string;
  summary: string | null;
  styleName: string | null;
}

const MAX_STYLE_WORDS = 8;

// Optional like the summary; over eight words or empty and it is left out.
function cleanStyle(v: unknown): string | null {
  if (typeof v !== "string") return null;
  const t = v.trim().replace(/[."]+$/g, "").replace(/\u2014/g, ", ");
  if (!t || t.split(/\s+/).length > MAX_STYLE_WORDS) return null;
  return t;
}

const MAX_SUMMARY_CHARS = 1200;

// The paragraph summary is optional: a missing one leaves the recap without
// it rather than refusing a sound verdict.
function cleanSummary(v: unknown): string | null {
  if (typeof v !== "string" || v.trim() === "") return null;
  return v.trim().replace(/\s*\u2014\s*/g, ", ").slice(0, MAX_SUMMARY_CHARS);
}

// The site's binding rules: "no side suppressed" with sourcing above 2.0, or
// "no fallacy found" with fallacies above 2.0, contradicts itself. Such an
// answer is refused, not smoothed over; the caller retries once.
export function parseVerdict(input: unknown, transcript: string[] = []): { ok: true; value: ParsedVerdict } | { ok: false; problem: string } {
  if (!input || typeof input !== "object") return { ok: false, problem: "no tool input" };
  const i = input as Record<string, unknown>;
  const dims = {
    framing: dim(i.framing),
    language: dim(i.language),
    sourcing: dim(i.sourcing),
    fallacies: dim(i.fallacies),
    structure: dim(i.structure),
  };
  if (Object.values(dims).some((v) => v === null)) return { ok: false, problem: "a dimension is missing or out of range" };
  if (!Array.isArray(i.fallacies_named)) return { ok: false, problem: "fallacies_named" };
  const fallacies = validateFallacies(i.fallacies_named, transcript);
  const fallacyCount = fallacies.length;
  for (const k of ["loaded_framing", "emotional_open", "one_sided_sourcing", "advocacy_speech"]) {
    if (typeof i[k] !== "boolean") return { ok: false, problem: k };
  }
  if (typeof i.why !== "string" || i.why.trim() === "") return { ok: false, problem: "why" };
  if (i.one_sided_sourcing === false && dims.sourcing! > 2.0) return { ok: false, problem: "sourcing above 2.0 with one_sided_sourcing false" };
  if (fallacyCount === 0 && dims.fallacies! > 2.0) return { ok: false, problem: "fallacies above 2.0 with no fallacy named in the speaker's exact words" };
  return {
    ok: true,
    value: {
      fallacies,
      dims: dims as VerdictDimensions,
      flags: {
        loadedFraming: i.loaded_framing as boolean,
        emotionalOpen: i.emotional_open as boolean,
        fallacyCount,
        fallacyNames: fallacies.map((f) => f.name),
        oneSidedSourcing: i.one_sided_sourcing as boolean,
        advocacySpeech: i.advocacy_speech as boolean,
      },
      why: i.why.trim().replace(/—/g, ", ").slice(0, 400),
      summary: cleanSummary(i.summary),
      styleName: cleanStyle(i.style_name),
    },
  };
}
