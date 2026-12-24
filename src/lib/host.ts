// Where the page is running: on its own site, or as a card inside Claude.
// The server writes the meter's address into the card (server/mcp.ts); on the
// site the tag is empty and every address stays relative.

export const meterOrigin = globalThis.document?.querySelector<HTMLMetaElement>('meta[name="meter-origin"]')?.content ?? "";
export const inCard = meterOrigin !== "";

// Sent when a recap is on screen, so the card can tell Claude what it shows.
export const RECAP_EVENT = "meter:recap";
export interface RecapDetail {
  reading: string;
  why: string;
  summary: string;
  hottest: string[];
  transcript: string[];
}
