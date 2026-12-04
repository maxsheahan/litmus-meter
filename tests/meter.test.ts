import { describe, expect, it } from "vitest";
import { countLine, heatWord, lineCall, meterDegrees, meterReading, parseDial, type DialCall } from "../src/lib/playedDownMeter.ts";
import { MeterStore } from "../src/lib/meterStore.ts";
import * as saved from "../src/lib/saved.ts";

describe("the live-answer meter (Max, 2026-11-22)", () => {
  const d = (dial: DialCall | null | undefined, shrinks?: boolean, shrinksWhat?: string) => ({ dial, shrinks, shrinksWhat });

  it("counts a line that overplays one thing and shrinks the charge as played down (Max, 2026-11-21 12:36)", () => {
    expect(lineCall(d("overplaying", true, "the friend charge"))).toBe("downplaying");
    expect(lineCall(d("straight", true))).toBe("downplaying");
    expect(lineCall(d("overplaying", false))).toBe("overplaying");
    expect(lineCall(d("downplaying", false))).toBe("downplaying");
    // Second reading not run or failed: the dial call stands alone.
    expect(lineCall(d("straight"))).toBe("straight");
  });

  it("gives a count with no cutoff (Max, 2026-11-30): 24 of 55 is not Straight", () => {
    const lines = [...Array(24).fill(d("downplaying")), ...Array(31).fill(d("straight"))];
    const m = meterReading(lines);
    expect(m).toMatchObject({ downplaying: 24, read: 55 });
    expect(countLine(m)).toBe("24 of 55 lines played it down");
    expect(m).not.toHaveProperty("verdict");
  });

  it("names what shrank once each, in speech order", () => {
    const m = meterReading([d("straight", true, "the friend charge"), d("downplaying", true, "The friend charge"), d("overplaying", true, "Russia ties"), d("downplaying")]);
    expect(m.downplaying).toBe(4);
    expect(m.shrank).toEqual(["the friend charge", "Russia ties"]);
  });

  it("does not count cannot_tell or missing calls as read", () => {
    expect(meterReading([d("cannot_tell"), d(null), d(undefined)]).read).toBe(0);
    expect(meterReading([d("cannot_tell"), d("downplaying")])).toMatchObject({ read: 1, downplaying: 1 });
    expect(countLine(meterReading([d("downplaying")]))).toBe("1 of 1 line played it down");
  });

  it("points the needle at Straight for none and Downplaying for all", () => {
    expect(meterDegrees(0)).toBe(0);
    expect(meterDegrees(1)).toBe(180);
    expect(meterDegrees(2)).toBe(180);
  });

  it("rejects a dial value the scorer never sends", () => {
    expect(parseDial("downplaying")).toBe("downplaying");
    expect(parseDial("made_smaller")).toBeNull();
    expect(parseDial(3)).toBeNull();
  });

  it("names heat with the still's draft words on the site's cuts", () => {
    expect([1.4, 1.5, 2.5, 3.5, 4.0, 4.5].map(heatWord)).toEqual(["Cool", "Mild", "Warm", "Running Hot", "Running Hot", "Boiling"]);
  });
});

describe("the store keeps each line's dial call", () => {
  it("keeps calls from scored and no-claim lines, in speech order, and survives a save", () => {
    const store = new MeterStore();
    const a = store.add("We had a great talk.", 0);
    const b = store.add("Well,", 10);
    const c = store.add("he is fine.", 20);
    store.resolve(c.seq, 2.0, "plain", true, undefined, [], [], null, "downplaying");
    store.resolve(a.seq, 4.0, "boast", true, undefined, [], [], null, "straight");
    store.resolve(b.seq, 1.0, "no claim", false, undefined, [], [], null, "overplaying", { shrinks: true, what: "the charge" });
    const calls = (s: MeterStore) => s.dialReadings().map(lineCall);
    expect(calls(store)).toEqual(["straight", "downplaying", "downplaying"]);
    expect(store.dialReadings()[1]).toMatchObject({ dial: "overplaying", shrinks: true, shrinksWhat: "the charge" });
    expect(store.answerHeat()).toBe(3.0);
    const back = saved.restore(saved.snapshot(store, 0, 30, null));
    expect(calls(back)).toEqual(["straight", "downplaying", "downplaying"]);
    expect(back.dialReadings()[1]).toMatchObject({ shrinks: true, shrinksWhat: "the charge" });
  });

  it("has no heat and no calls before anything is read", () => {
    const store = new MeterStore();
    expect(store.answerHeat()).toBeNull();
    expect(store.dialReadings()).toEqual([]);
  });
});

describe("the page asks the second reading beside the score (Max, 2026-11-30)", () => {
  const scoreBody = { score: 2, reason: "plain", claim: true, text: "It was a hoax.", continues: false, marks: [], devices: [], appeal: null, dial: "overplaying", cost_usd: 0.001 };
  const withFetch = async (readings: (body: Record<string, unknown>) => Response, run: () => Promise<void>) => {
    const real = globalThis.fetch;
    const seen: Record<string, Record<string, unknown>> = {};
    globalThis.fetch = (async (path: string, init: RequestInit) => {
      const body = JSON.parse(String(init.body)) as Record<string, unknown>;
      seen[path] = body;
      if (path === "/api/readings") return readings(body);
      return new Response(JSON.stringify(scoreBody), { status: 200 });
    }) as typeof fetch;
    try { await run(); } finally { globalThis.fetch = real; }
    return seen;
  };

  it("keeps the line when the second reading fails, with the dial call alone", async () => {
    const { scoreSentence } = await import("../src/lib/api.ts");
    let r: Awaited<ReturnType<typeof scoreSentence>> | undefined;
    await withFetch(() => new Response(JSON.stringify({ error: "reader unavailable" }), { status: 502 }), async () => { r = await scoreSentence("It was a hoax.", [], "Is Putin your friend?"); });
    expect(r).toMatchObject({ kind: "scored", dial: "overplaying", shrink: null });
  });

  it("sends the question to both calls and carries what shrank", async () => {
    const { scoreSentence } = await import("../src/lib/api.ts");
    let r: Awaited<ReturnType<typeof scoreSentence>> | undefined;
    const seen = await withFetch(() => new Response(JSON.stringify({ shrinks: true, shrinks_what: "the friend charge", inflates: true, inflates_what: "x", cost_usd: 0.002 }), { status: 200 }), async () => { r = await scoreSentence("It was a hoax.", ["prev"], "Is Putin your friend?"); });
    expect(seen["/api/score"]).toMatchObject({ brief: "Is Putin your friend?", context: ["prev"] });
    expect(seen["/api/readings"]).toMatchObject({ brief: "Is Putin your friend?", context: ["prev"] });
    expect(r).toMatchObject({ kind: "scored", shrink: { shrinks: true, what: "the friend charge" } });
    expect((r as { costUsd: number }).costUsd).toBeCloseTo(0.003);
  });
});
