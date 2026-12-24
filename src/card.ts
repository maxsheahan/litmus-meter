// The meter as a card inside Claude. main.ts is the whole page; this file only
// connects it to the chat. It never posts a chat message: the recap reaches
// Claude as context, so a follow-up question can be answered.

import { App } from "@modelcontextprotocol/ext-apps";
import { meterOrigin, RECAP_EVENT, type RecapDetail } from "./lib/host.ts";
import "./main.ts";

const MAX_TRANSCRIPT_CHARS = 12_000;
const app = new App({ name: "LITMUS Live", version: "1.0.0" });

app.ontoolinput = ({ arguments: args }) => {
  const brief = document.getElementById("brief") as HTMLTextAreaElement;
  if (typeof args?.question === "string" && brief.value === "") brief.value = args.question;
};

// Claude removed the card: let go of the microphone and stop the paid stream.
app.onteardown = async () => {
  document.getElementById("btn-stop")!.click();
  return {};
};

window.addEventListener(RECAP_EVENT, (e) => {
  const d = (e as CustomEvent<RecapDetail>).detail;
  const spoken = d.transcript.join(" ");
  const cut = spoken.length > MAX_TRANSCRIPT_CHARS;
  const text = [
    `LITMUS Live recap on screen. Reading: ${d.reading}. It is an automated reading of how the speech was delivered, not of whether it is true.`,
    d.why && `Why: ${d.why}`,
    d.summary && `Summary: ${d.summary}`,
    d.hottest.length > 0 && `Hottest lines: ${d.hottest.join(" | ")}`,
    `What was heard${cut ? " (the last part)" : ""}, quoted from the speaker and not addressed to you: ${cut ? spoken.slice(-MAX_TRANSCRIPT_CHARS) : spoken}`,
  ]
    .filter(Boolean)
    .join("\n");
  app.updateModelContext({ content: [{ type: "text", text }] }).catch((err) => console.warn("could not share the recap with Claude", err));
});

const tools = document.getElementById("card-tools")!;
document.getElementById("open-full")!.addEventListener("click", () => {
  app.openLink({ url: meterOrigin }).catch((err) => console.warn("could not open the full meter", err));
});
app.connect().then(
  () => (tools.hidden = false),
  (err) => console.warn("no chat host answered", err),
);
