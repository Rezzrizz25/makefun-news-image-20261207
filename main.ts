/**
 * Entry program for "Today's News in One Image: sum up Monday 7 December 2026".
 *
 * Pure Node 22, standard library only — no child processes, no Python.
 * The front page is pre-rendered in this repo as entry.png (draw_page.py is
 * kept alongside as the image's source). This program only validates the
 * bundled image against the gate (PNG, <= 1 MiB, 1024x1024) and copies it
 * into the grader-provided output directory.
 *
 * The grader runs `node /bot/main.ts` from an arbitrary working directory,
 * so the source path is resolved from import.meta.url, never from cwd.
 */
import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { join } from "node:path";
import { inflateSync } from "node:zlib";

const SOURCE = new URL("./entry.png", import.meta.url).pathname;
const MAX_BYTES = 1048576;
const WANT_WIDTH = 1024;
const WANT_HEIGHT = 1024;
const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);

function readDimensions(buf: Buffer): { width: number; height: number } {
  // PNG layout: 8-byte signature, then the IHDR chunk (length, "IHDR",
  // 13 bytes of data: width u32, height u32, ...).
  if (buf.length < 33) {
    throw new Error("entry.png is too short to be a PNG");
  }
  if (!buf.subarray(0, 8).equals(PNG_MAGIC)) {
    throw new Error("entry.png is not a PNG file (bad signature)");
  }
  const chunkType = buf.toString("ascii", 12, 16);
  if (chunkType !== "IHDR") {
    throw new Error(`first PNG chunk is ${chunkType}, expected IHDR`);
  }
  return {
    width: buf.readUInt32BE(16),
    height: buf.readUInt32BE(20),
  };
}

/**
 * Decode the image pixels (8-bit RGB or RGBA, non-interlaced only) so we can
 * sanity-check that the page is not blank. Reverses the PNG row filters.
 */
function decodeRgb(buf: Buffer, width: number, height: number): Buffer {
  let bitDepth = 0;
  let colorType = 0;
  const idat: Buffer[] = [];
  let off = 8;
  while (off + 12 <= buf.length) {
    const len = buf.readUInt32BE(off);
    const type = buf.toString("ascii", off + 4, off + 8);
    const data = buf.subarray(off + 8, off + 8 + len);
    if (type === "IHDR") {
      bitDepth = data[8];
      colorType = data[9];
      if (data[10] !== 0 || data[11] !== 0 || data[12] !== 0) {
        throw new Error("unsupported PNG compression, filter or interlace");
      }
    } else if (type === "IDAT") {
      idat.push(Buffer.from(data));
    } else if (type === "IEND") {
      break;
    }
    off += 12 + len;
  }
  if (bitDepth !== 8 || (colorType !== 2 && colorType !== 6)) {
    throw new Error(
      `expected 8-bit RGB(A) PNG, got bitDepth=${bitDepth} colorType=${colorType}`,
    );
  }
  const channels = colorType === 2 ? 3 : 4;
  const raw = inflateSync(Buffer.concat(idat));
  const stride = width * channels;
  const pixels = Buffer.alloc(width * height * 3);
  let pos = 0;
  for (let row = 0; row < height; row++) {
    const filter = raw[pos++];
    const line = raw.subarray(pos, pos + stride);
    pos += stride;
    const out = pixels.subarray(row * width * 3, (row + 1) * width * 3);
    const prev = row === 0
      ? null
      : pixels.subarray((row - 1) * width * 3, row * width * 3);
    for (let x = 0; x < width; x++) {
      for (let c = 0; c < 3; c++) {
        const i = x * channels + c;
        const left = x > 0 ? out[(x - 1) * 3 + c] : 0;
        const up = prev ? prev[x * 3 + c] : 0;
        const upLeft = prev && x > 0 ? prev[(x - 1) * 3 + c] : 0;
        let v = line[i];
        if (filter === 1) v = (v + left) & 0xff;
        else if (filter === 2) v = (v + up) & 0xff;
        else if (filter === 3) v = (v + ((left + up) >> 1)) & 0xff;
        else if (filter === 4) {
          const p = left + up - upLeft;
          const pa = Math.abs(p - left);
          const pb = Math.abs(p - up);
          const pc = Math.abs(p - upLeft);
          const pred = pa <= pb && pa <= pc ? left : pb <= pc ? up : upLeft;
          v = (v + pred) & 0xff;
        } else if (filter !== 0) {
          throw new Error(`unknown PNG filter ${filter} on row ${row}`);
        }
        out[x * 3 + c] = v;
      }
    }
  }
  return pixels;
}

/** Share of pixels that differ clearly from the paper colour. */
function inkShare(pixels: Buffer): number {
  const paper = [245, 240, 230];
  let ink = 0;
  for (let i = 0; i < pixels.length; i += 3) {
    const diff =
      Math.abs(pixels[i] - paper[0]) +
      Math.abs(pixels[i + 1] - paper[1]) +
      Math.abs(pixels[i + 2] - paper[2]);
    if (diff > 60) ink++;
  }
  return ink / (pixels.length / 3);
}

function main(): void {
  const size = statSync(SOURCE).size;
  if (size > MAX_BYTES) {
    throw new Error(`entry.png is ${size} bytes, over the 1 MiB limit`);
  }
  const buf = readFileSync(SOURCE);
  const { width, height } = readDimensions(buf);
  if (width !== WANT_WIDTH || height !== WANT_HEIGHT) {
    throw new Error(
      `expected ${WANT_WIDTH}x${WANT_HEIGHT}, got ${width}x${height}`,
    );
  }
  // The page must not be blank: a real front page is mostly ink, not paper.
  const ink = inkShare(decodeRgb(buf, width, height));
  if (ink < 0.05) {
    throw new Error(`page looks blank: only ${(ink * 100).toFixed(2)}% ink`);
  }

  const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
  mkdirSync(outDir, { recursive: true });
  const dest = join(outDir, "entry.png");
  copyFileSync(SOURCE, dest);
  console.log(
    `wrote ${dest} (${size} bytes, ${width}x${height}, ink ${(ink * 100).toFixed(1)}%)`,
  );
}

main();
