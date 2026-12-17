import { describe, it, expect } from "vitest";

// Max, 2026-12-17: waving an allegation off as "fake news" is PLAYED DOWN, however loud. The scorer is a model, so what a test
// can pin deterministically is that the ruling and its worked example are in the prompt the scorer is given.
describe("a loud dismissal is downplaying (Max, 2026-12-17)", () => {
  it("the scoring prompt carries the dismissal ruling and the fake-news example", async () => {
    const { SYSTEM_PROMPT } = await import("../server/rubric.ts");
    expect(SYSTEM_PROMPT).toContain("DISMISSAL IS DOWNPLAYING");
    expect(SYSTEM_PROMPT).toContain("Stop quoting fake news.");
    expect(SYSTEM_PROMPT).toMatch(/fake news, a hoax, a witch hunt/);
    expect(SYSTEM_PROMPT).toMatch(/never overplaying/);
  });
});
