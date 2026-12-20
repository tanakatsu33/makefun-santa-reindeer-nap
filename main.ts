import { readFileSync, mkdirSync, copyFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const source = fileURLToPath(new URL('./entry.png', import.meta.url));
const png = readFileSync(source);
const signature = Buffer.from([137, 80, 78, 71, 13, 10, 26, 10]);

if (png.length > 1024 * 1024) {
  throw new Error('entry.png exceeds 1 MiB');
}
if (png.length < 33 || !png.subarray(0, 8).equals(signature)) {
  throw new Error('entry.png is not a PNG');
}
if (png.readUInt32BE(8) !== 13 || png.toString('ascii', 12, 16) !== 'IHDR') {
  throw new Error('entry.png has no valid IHDR header');
}
const width = png.readUInt32BE(16);
const height = png.readUInt32BE(20);
if (width !== 1024 || height !== 1024) {
  throw new Error('entry.png must be 1024x1024');
}

const destination = join(process.env.MAKEFUN_OUTPUT_DIR || '/output', 'entry.png');
mkdirSync(dirname(destination), { recursive: true });
copyFileSync(source, destination);
console.log(`Copied validated PNG (${png.length} bytes) to ${destination}`);
