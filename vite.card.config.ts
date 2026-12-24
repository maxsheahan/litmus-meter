// Builds the same page as one self-contained file for the card inside Claude.
// Runs after the site build and adds dist/card.html to it.

import { defineConfig, type Plugin } from "vite";
import { viteSingleFile } from "vite-plugin-singlefile";

const SITE_ENTRY = "/src/main.ts";

const cardPage: Plugin = {
  name: "card-page",
  transformIndexHtml: {
    order: "pre",
    handler(html) {
      if (!html.includes(SITE_ENTRY)) throw new Error("index.html no longer loads /src/main.ts");
      return html.replace(SITE_ENTRY, "/src/card.ts").replace(/\s*<link rel="icon"[^>]*>/, "");
    },
  },
  generateBundle: {
    order: "post",
    handler(_options, bundle) {
      const page = bundle["index.html"];
      if (!page) throw new Error("the card build made no page");
      page.fileName = "card.html";
    },
  },
};

export default defineConfig({
  plugins: [viteSingleFile(), cardPage],
  publicDir: false,
  build: { outDir: "dist", emptyOutDir: false },
});
