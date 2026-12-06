// Entry program: copy the pre-rendered front page to the output directory.
// Stdlib only, no network. Deterministic: same input bytes -> same output bytes.
import { copyFileSync, mkdirSync, readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const src = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "out";
const dst = join(outDir, "entry.png");

const buf = readFileSync(src);

// Validate: PNG signature + IHDR dimensions (gate: <= 1024x1024, <= 1 MiB).
const PNG_SIG = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (buf.length < 33 || !buf.subarray(0, 8).equals(PNG_SIG)) {
  throw new Error("entry.png is not a valid PNG");
}
if (buf.toString("latin1", 12, 16) !== "IHDR") {
  throw new Error("entry.png has no IHDR chunk");
}
const width = buf.readUInt32BE(16);
const height = buf.readUInt32BE(20);
if (width > 1024 || height > 1024) {
  throw new Error(`entry.png is ${width}x${height}, over the 1024x1024 cap`);
}
if (buf.length > 1048576) {
  throw new Error(`entry.png is ${buf.length} bytes, over the 1 MiB cap`);
}

mkdirSync(outDir, { recursive: true });
copyFileSync(src, dst);
// Re-read to confirm the copy is byte-identical.
const check = readFileSync(dst);
if (!check.equals(buf)) {
  throw new Error("output copy differs from entry.png");
}
console.log(`wrote ${dst} (${width}x${height}, ${buf.length} bytes)`);
