// LITMUS Live as a card inside Claude: one tool opens the meter, and the card
// is the page itself (src/card.ts). The card talks straight to /api with a
// session token, so the passcode, the spend cap and the keys work as they do on
// the site. The tool itself spends nothing and returns no secret.

import { registerAppResource, registerAppTool, RESOURCE_MIME_TYPE } from "@modelcontextprotocol/ext-apps/server";
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { z } from "zod";

export const CARD_URI = "ui://litmus-live/meter.html";
export const MAX_QUESTION_CHARS = 1500;
const FONTS = ["https://fonts.googleapis.com", "https://fonts.gstatic.com"];
const DEEPGRAM = "wss://api.deepgram.com";

export function cardHtml(page: string, origin: string): string {
  const html = page.replace('name="meter-origin" content=""', `name="meter-origin" content="${origin}"`);
  if (html === page) throw new Error("the card page has no meter-origin tag");
  return html;
}

// `loadCard` returns the built card page (dist/card.html).
export function createServer(origin: string, loadCard: () => Promise<string>): McpServer {
  const server = new McpServer({ name: "LITMUS Live", version: "1.0.0" });

  registerAppTool(
    server,
    "open_live_meter",
    {
      title: "Open LITMUS Live",
      description:
        "Opens the LITMUS Live meter in the chat. It listens through the person's microphone to a speech, debate or broadcast and scores each sentence as it is said, from Proportionate to Hyperbolic, then writes a recap. Use it when the person wants to listen to something live. Pass the question or charge put to the speaker if the person gave one. Not for text the person has pasted, and not for a news article.",
      inputSchema: z.object({
        question: z.string().max(MAX_QUESTION_CHARS).optional().describe("The question or charge put to the speaker, in the person's words. Leave out if none was given."),
      }),
      annotations: { readOnlyHint: true },
      _meta: { ui: { resourceUri: CARD_URI } },
    },
    async ({ question }) => ({
      content: [
        {
          type: "text",
          text: "The LITMUS Live meter is open in the card. Nothing has been heard yet: the person presses Use microphone to start and Stop to finish. The recap reaches you when they stop. Readings are automated and describe how something was said, never whether it is true.",
        },
      ],
      structuredContent: { question: question ?? "" },
    }),
  );

  registerAppResource(server, "LITMUS Live meter", CARD_URI, { mimeType: RESOURCE_MIME_TYPE }, async () => ({
    contents: [
      {
        uri: CARD_URI,
        mimeType: RESOURCE_MIME_TYPE,
        text: cardHtml(await loadCard(), origin),
        _meta: {
          ui: {
            csp: { connectDomains: [origin, DEEPGRAM], resourceDomains: [origin, ...FONTS] },
            permissions: { microphone: {} },
            prefersBorder: false,
          },
        },
      },
    ],
  }));

  return server;
}

export function handleMcp(request: Request, loadCard: () => Promise<string>): Promise<Response> {
  const origin = new URL(request.url).origin;
  return createMcpHandler(() => createServer(origin, loadCard)).fetch(request);
}
