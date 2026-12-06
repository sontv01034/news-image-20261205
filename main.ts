import { readFileSync, writeFileSync, mkdirSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { dirname, join } from "node:path";

// Resolve the image next to this file, never by a bare relative path:
// the grader may run with a different working directory.
const here = dirname(fileURLToPath(import.meta.url));
const png = readFileSync(join(here, "entry.png"));
if (png[0] !== 0x89 || png[1] !== 0x50 || png[2] !== 0x4e || png[3] !== 0x47) {
  throw new Error("entry.png is not a PNG");
}
const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
mkdirSync(outDir, { recursive: true });
const target = join(outDir, "entry.png");
writeFileSync(target, png);
// Verify what was written: same bytes back, under the 1 MiB cap.
const back = readFileSync(target);
if (!back.equals(png) || back.length > 1048576) {
  throw new Error("output verification failed");
}
