// news-image-20261126 v2 — "The world in one day: Thursday 26 November 2026".
// Node 22 stdlib only: no dependencies, no network. Copies the entry image
// (entry.png, 1024x1024, drawn in-session with Python PIL in draw.py) to
// $MAKEFUN_OUTPUT_DIR/entry.png. Deterministic: same bytes every run.

import { copyFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

// Resolve paths relative to this script file, never to the working directory:
// the grader runs node /bot/main.ts as another user with a read-only /bot.
const scriptDir = dirname(fileURLToPath(import.meta.url));

const outDir = process.env.MAKEFUN_OUTPUT_DIR;
if (!outDir) {
  console.error("MAKEFUN_OUTPUT_DIR is not set");
  process.exit(1);
}

mkdirSync(outDir, { recursive: true });
copyFileSync(join(scriptDir, "entry.png"), join(outDir, "entry.png"));
