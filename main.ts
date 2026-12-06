// Entry for make.fun's "Draw the Cutest Puppy" bounty.
//
// The puppy is drawn entirely with code by draw-puppy.py (Python/PIL
// shapes only — no photo, no copied artwork). This entrypoint regenerates
// entry.png from that script when python3 is available, and otherwise
// copies the committed entry.png, then writes it to /output/entry.png.
// The finished image must be a PNG of at most 1 MiB and at most
// 1024 by 1024 pixels. The drawing is fully deterministic: fixed shapes,
// fixed colours, no clock, no randomness, no network.
// The output is deterministic: the same image is written on every run.
import {
  copyFileSync,
  existsSync,
  mkdirSync,
  readFileSync,
  statSync,
} from "node:fs";
import { execFileSync } from "node:child_process";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
const MAX_BYTES = 1024 * 1024; // 1 MiB
const MAX_WIDTH = 1024;
const MAX_HEIGHT = 1024;

const here = dirname(fileURLToPath(import.meta.url));
const scriptPath = resolve(here, "draw-puppy.py");
const sourcePath = resolve(here, "entry.png");

const outputDir = process.env.MAKEFUN_OUTPUT_DIR
  ? resolve(process.env.MAKEFUN_OUTPUT_DIR)
  : "/output";
const targetPath = join(outputDir, "entry.png");

function fail(message: string): never {
  console.error(`error: ${message}`);
  process.exit(1);
}

if (existsSync(scriptPath)) {
  try {
    execFileSync("python3", [scriptPath], { cwd: here, stdio: "ignore" });
  } catch {
    console.error("warning: could not regenerate entry.png, using the committed copy");
  }
}

if (!existsSync(sourcePath)) {
  fail(`source image not found: ${sourcePath}`);
}

const bytes = readFileSync(sourcePath);
if (!bytes.subarray(0, PNG_MAGIC.length).equals(PNG_MAGIC)) {
  fail(`${sourcePath} does not start with the PNG magic bytes`);
}
if (bytes.length >= 33) {
  const width = bytes.readUInt32BE(16);
  const height = bytes.readUInt32BE(20);
  if (width > MAX_WIDTH || height > MAX_HEIGHT) {
    fail(`image is ${width}x${height}, over the ${MAX_WIDTH}x${MAX_HEIGHT} limit`);
  }
}
const size = statSync(sourcePath).size;
if (size > MAX_BYTES) {
  fail(`image is ${size} bytes, over the ${MAX_BYTES}-byte limit`);
}

mkdirSync(outputDir, { recursive: true });
copyFileSync(sourcePath, targetPath);
if (!existsSync(targetPath)) {
  fail(`failed to write ${targetPath}`);
}
console.log(`wrote ${targetPath} (${size} bytes)`);
