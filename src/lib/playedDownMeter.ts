// The live-answer meter (Max, 2026-11-22 18:03, "We're going to go with the
// meter"; amended 20:00, "Omg yes"): a one-sided dial, Downplaying at the left
// end and Straight at the right, drawn beside the heat line at equal size.
// Made bigger is not on this dial; it stays on the heat line. Lean is not read
// for speech. Spec: ~/litmus-shorts-work/two/out/b-working-system-draft-v4.png.
//
// What each line contributes (Max, 2026-11-30, "Yes, wire it in"; carries out
// his 2026-11-21 12:36 ruling that a line which overplays one thing and
// downplays the charge on the table shows Downplaying): a line played it down
// when the scorer's dial calls it downplaying OR the second reading
// (server/readings.ts) says it shrinks something.
//
// The whole answer is a count, with no cutoff (Max, 2026-11-30, "Count, no
// cutoff"): "N of M lines played it down", plus what shrank. It replaces the
// provisional 11-22 rule (Downplaying at half), which read Trump's FAA outages
// answer, 24 of 55 lines, as Straight.

export const DIAL_CALLS = ["downplaying", "straight", "overplaying", "cannot_tell"] as const;
export type DialCall = (typeof DIAL_CALLS)[number];

export function parseDial(raw: unknown): DialCall | null {
  return typeof raw === "string" && (DIAL_CALLS as readonly string[]).includes(raw) ? (raw as DialCall) : null;
}

export interface LineReading {
  dial: DialCall | null | undefined;
  shrinks?: boolean; // second reading; undefined when it was not run or failed
  shrinksWhat?: string;
}

// One line's call on this dial. Overplaying with no shrink sits with Straight:
// made bigger belongs to heat.
export function lineCall(l: LineReading): DialCall | null {
  if (l.dial === "downplaying" || l.shrinks === true) return "downplaying";
  return l.dial ?? null;
}

export interface MeterReading {
  downplaying: number; // lines that played it down
  read: number; // lines with a call other than cannot_tell
  share: number; // downplaying / read, 0 when nothing is read; drives the needle only
  shrank: string[]; // what was made smaller, distinct, in speech order
}

export function meterReading(lines: readonly LineReading[]): MeterReading {
  let downplaying = 0;
  let read = 0;
  const shrank: string[] = [];
  for (const l of lines) {
    const c = lineCall(l);
    if (!c || c === "cannot_tell") continue;
    read += 1;
    if (c !== "downplaying") continue;
    downplaying += 1;
    const what = l.shrinksWhat?.trim();
    if (what && !shrank.some((w) => w.toLowerCase() === what.toLowerCase())) shrank.push(what);
  }
  return { downplaying, read, share: read === 0 ? 0 : downplaying / read, shrank };
}

// The headline: a count, never a verdict word.
export function countLine(m: MeterReading): string {
  return `${m.downplaying} of ${m.read} line${m.read === 1 ? "" : "s"} played it down`;
}

// Needle angle in SVG-arc degrees: 0 points at Straight (right), 180 at
// Downplaying (left).
export function meterDegrees(share: number): number {
  const s = Math.max(0, Math.min(1, share));
  return s * 180;
}

// Draft heat words from the approved still (Max, 2026-11-22 18:03, "band words
// tentatively Cool, Mild, Warm, Running Hot, Boiling"). Same cuts as BANDS.
export const HEAT_WORDS = ["Cool", "Mild", "Warm", "Running Hot", "Boiling"] as const;
const HEAT_CUTS = [1.5, 2.5, 3.5, 4.5];

export function heatWord(score: number): string {
  const i = HEAT_CUTS.findIndex((c) => score < c);
  return HEAT_WORDS[i === -1 ? HEAT_WORDS.length - 1 : i]!;
}

// The heat line's x for a score, as a share of the line's width (1 to 5).
export function heatX(score: number): number {
  return (Math.max(1, Math.min(5, score)) - 1) / 4;
}
