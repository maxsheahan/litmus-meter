// The meter as a card inside Claude: another origin, no cookie, one MCP tool.
import { Client } from "@modelcontextprotocol/client";
import { InMemoryTransport } from "@modelcontextprotocol/server";
import { describe, expect, it } from "vitest";
import { SESSION_TTL_SECONDS } from "../server/auth.ts";
import { CARD_URI, cardHtml, createServer } from "../server/mcp.ts";
import { handle } from "../server/router.ts";
import { downsampler, SAMPLE_RATE } from "../src/lib/audio.ts";
import { env, makeDeps, MemoryStore, NOW, PASSCODE, req } from "./helpers.ts";

const ORIGIN = "https://meter.example";
const PAGE = '<head><meta name="meter-origin" content="" /></head>';

async function login(body: unknown, now = NOW) {
  const store = new MemoryStore();
  const { deps } = makeDeps(store, { now: () => now });
  return { store, res: await handle(req("/api/login", { method: "POST", body: JSON.stringify(body) }), env(store), deps) };
}

async function sessionWith(authorization: string, now = NOW): Promise<number> {
  const store = new MemoryStore();
  const { deps } = makeDeps(store, { now: () => now });
  return (await handle(req("/api/session", { headers: { authorization } }), env(store), deps)).status;
}

describe("card session", () => {
  it("gives the card a token that works as a bearer and expires with the session", async () => {
    const { res } = await login({ passcode: PASSCODE, want: "token" });
    const { token } = (await res.json()) as { token: string };
    expect(await sessionWith(`Bearer ${token}`)).toBe(200);
    expect(await sessionWith(`Bearer ${token}`, NOW + SESSION_TTL_SECONDS * 1000)).toBe(401);
  });

  it("refuses a wrong passcode, a forged token and a bare token", async () => {
    const { res } = await login({ passcode: "nope", want: "token" });
    expect(res.status).toBe(401);
    expect(await res.json()).not.toHaveProperty("token");
    expect(await sessionWith("Bearer 9999999999999.deadbeef")).toBe(401);
    const { res: ok } = await login({ passcode: PASSCODE, want: "token" });
    const { token } = (await ok.json()) as { token: string };
    expect(await sessionWith(token)).toBe(401);
  });

  it("never shows the token to the site's own page, which keeps its HttpOnly cookie", async () => {
    const { res } = await login({ passcode: PASSCODE });
    expect(await res.json()).toEqual({ ok: true });
    expect(res.headers.get("set-cookie")).toContain("HttpOnly");
  });
});

describe("cross-origin calls", () => {
  it("answers a preflight without a session and allows the authorization header", async () => {
    const store = new MemoryStore();
    const res = await handle(req("/api/score", { method: "OPTIONS" }), env(store), makeDeps(store).deps);
    expect(res.status).toBe(204);
    expect(res.headers.get("access-control-allow-headers")).toContain("authorization");
  });

  it("is readable from another origin but never with cookies, refusals included", async () => {
    const store = new MemoryStore();
    const res = await handle(req("/api/session"), env(store), makeDeps(store).deps);
    expect(res.status).toBe(401);
    expect(res.headers.get("access-control-allow-origin")).toBe("*");
    expect(res.headers.get("access-control-allow-credentials")).toBeNull();
  });
});

describe("connector", () => {
  async function connect() {
    const [a, b] = InMemoryTransport.createLinkedPair();
    const client = new Client({ name: "test", version: "1" });
    await Promise.all([createServer(ORIGIN, async () => PAGE).connect(b), client.connect(a)]);
    return client;
  }

  it("offers one tool that opens the card and passes the question on", async () => {
    const client = await connect();
    const { tools } = await client.listTools();
    expect(tools.map((t) => t.name)).toEqual(["open_live_meter"]);
    expect((tools[0]!._meta as { ui: { resourceUri: string } }).ui.resourceUri).toBe(CARD_URI);
    const r = await client.callTool({ name: "open_live_meter", arguments: { question: "Did you know?" } });
    expect(r.structuredContent).toEqual({ question: "Did you know?" });
  });

  it("asks for the microphone and declares only the meter, Deepgram and the fonts", async () => {
    const client = await connect();
    const { contents } = await client.readResource({ uri: CARD_URI });
    const ui = (contents[0]!._meta as { ui: { permissions: object; csp: { connectDomains: string[]; resourceDomains: string[] } } }).ui;
    expect(ui.permissions).toEqual({ microphone: {} });
    expect(ui.csp.connectDomains).toEqual([ORIGIN, "wss://api.deepgram.com"]);
    expect(ui.csp.resourceDomains).toEqual([ORIGIN, "https://fonts.googleapis.com", "https://fonts.gstatic.com"]);
    expect((contents[0] as { text: string }).text).toContain(`content="${ORIGIN}"`);
  });

  it("fails loudly if the page lost its meter-origin tag", () => {
    expect(() => cardHtml("<head></head>", ORIGIN)).toThrow();
  });
});

describe("downsampler (when the worklet cannot load)", () => {
  it("keeps one second of 48 kHz sound one second long across buffers, at full level", () => {
    const toPcm = downsampler(48_000);
    let samples = 0;
    let peak = 0;
    for (let i = 0; i < 48_000; i += 4096) {
      const out = new Int16Array(toPcm(new Float32Array(Math.min(4096, 48_000 - i)).fill(0.5)));
      samples += out.length;
      peak = Math.max(peak, ...out);
    }
    expect(samples).toBe(SAMPLE_RATE);
    expect(peak).toBe(Math.trunc(0.5 * 0x7fff));
  });
});
