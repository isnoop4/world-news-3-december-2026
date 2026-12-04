// make.fun news-image-20261203: "Sum up 3 December's world news in one image".
//
// The picture is entry.png beside this file: a poster for Thursday 3 December 2026 drawn in poster.svg
// (twelve pictured stories plus seventeen one-line briefs, 29 in all) and rendered once with tools/render.sh.
// This program only delivers it: no network, no randomness, so two runs write the same bytes.

import { createHash } from "node:crypto";
import { readFileSync, writeFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";

const MAX_BYTES = 1_048_576;
const MAX_SIDE = 1024;

const picture = readFileSync(join(here, "entry.png"));

// Refuse to hand in something the gate would refuse anyway.
const isPng = picture.subarray(0, 8).equals(Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]));
if (!isPng) throw new Error("entry.png is not a PNG");
if (picture.length > MAX_BYTES) throw new Error(`entry.png is ${picture.length} bytes, limit ${MAX_BYTES}`);
const width = picture.readUInt32BE(16);
const height = picture.readUInt32BE(20);
if (width > MAX_SIDE || height > MAX_SIDE) throw new Error(`entry.png is ${width}x${height}, limit ${MAX_SIDE}`);

mkdirSync(outDir, { recursive: true });
writeFileSync(join(outDir, "entry.png"), picture);
const sha256 = createHash("sha256").update(picture).digest("hex");
console.log(`wrote ${join(outDir, "entry.png")}: ${width}x${height}, ${picture.length} bytes, sha256 ${sha256}`);
