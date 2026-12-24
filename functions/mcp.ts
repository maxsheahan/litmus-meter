// Pages Functions entry for /mcp, the address added to Claude as a connector.

import { handleMcp } from "../server/mcp.ts";

export const onRequest: PagesFunction<{ ASSETS: Fetcher }> = ({ request, env }) =>
  handleMcp(request, async () => {
    // Pages serves dist/card.html at /card.
    const res = await env.ASSETS.fetch(new URL("/card", request.url));
    if (!res.ok) throw new Error(`card page missing (${res.status})`);
    return res.text();
  });
