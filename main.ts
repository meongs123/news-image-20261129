// entry-v9 entrypoint: validate the bundled entry.png and copy it to
// the output directory requested by the harness.
//
// Behaviour, in order:
//   1. Read entry.png from this file's own directory.
//   2. Reject it unless it is a real PNG, at most 1 MiB, and at most
//      1024 px on each side (dimensions come from the IHDR chunk).
//   3. Copy it to $MAKEFUN_OUTPUT_DIR/entry.png (default /output),
//      creating the directory first, then re-read the copy and prove
//      every byte matches the original.
//   4. Print one summary line and exit 0. Any failure prints a clear
//      error naming the offending number and exits 1.
//
// Node 22, standard library only, no network access.

import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

// The eight magic bytes every PNG file starts with.
const PNG_SIGNATURE = Buffer.from([
  0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a,
]);

const MAX_FILE_BYTES = 1048576; // 1 MiB
const MAX_SIDE_PIXELS = 1024;
const MIN_PNG_BYTES = 24; // signature (8) + IHDR length/type (8) + width/height (8)

function fail(message: string): never {
  throw new Error(message);
}

function checkPng(source: Buffer): { width: number; height: number } {
  if (source.length > MAX_FILE_BYTES) {
    fail(
      `entry.png is ${source.length} bytes, over the ${MAX_FILE_BYTES} byte limit`,
    );
  }
  if (source.length < MIN_PNG_BYTES) {
    fail(
      `entry.png is only ${source.length} bytes, too short to hold a PNG signature and IHDR header (needs at least ${MIN_PNG_BYTES} bytes)`,
    );
  }
  if (!source.subarray(0, 8).equals(PNG_SIGNATURE)) {
    fail("entry.png does not start with the PNG signature (89 50 4E 47 0D 0A 1A 0A)");
  }
  if (source.toString("ascii", 12, 16) !== "IHDR") {
    fail(
      `entry.png first chunk is "${source.toString("ascii", 12, 16)}", not "IHDR" — not a valid PNG`,
    );
  }
  const width = source.readUInt32BE(16);
  const height = source.readUInt32BE(20);
  if (width === 0 || height === 0) {
    fail(`entry.png has zero dimension ${width}x${height}, expected both sides > 0`);
  }
  if (width > MAX_SIDE_PIXELS) {
    fail(
      `entry.png width is ${width} px, over the ${MAX_SIDE_PIXELS} px limit`,
    );
  }
  if (height > MAX_SIDE_PIXELS) {
    fail(
      `entry.png height is ${height} px, over the ${MAX_SIDE_PIXELS} px limit`,
    );
  }
  return { width, height };
}

function main(): void {
  const folder = dirname(fileURLToPath(import.meta.url));
  const sourcePath = join(folder, "entry.png");
  const original = readFileSync(sourcePath);
  const { width, height } = checkPng(original);

  const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
  mkdirSync(outDir, { recursive: true });
  const destPath = join(outDir, "entry.png");
  writeFileSync(destPath, original);

  const copied = readFileSync(destPath);
  if (!copied.equals(original)) {
    fail(
      `copied entry.png differs from the original: copy is ${copied.length} bytes, original is ${original.length} bytes`,
    );
  }

  console.log(
    `entry.png ${width}x${height} ${original.length} bytes copied to ${destPath}`,
  );
}

try {
  main();
} catch (error) {
  console.error(
    `error: ${error instanceof Error ? error.message : String(error)}`,
  );
  process.exit(1);
}
