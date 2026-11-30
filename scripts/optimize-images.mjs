// Shrinks images in public/images in place: max 1600px wide, recompressed.
// Usage: node scripts/optimize-images.mjs
import { readdir, readFile, stat, writeFile } from 'node:fs/promises';
import { extname, join } from 'node:path';
import sharp from 'sharp';

const ROOT = new URL('../public/images/', import.meta.url).pathname;
const MAX_WIDTH = 1600;

async function* walk(dir) {
	for (const entry of await readdir(dir, { withFileTypes: true })) {
		const path = join(dir, entry.name);
		if (entry.isDirectory()) yield* walk(path);
		else yield path;
	}
}

let before = 0;
let after = 0;
let changed = 0;

for await (const path of walk(ROOT)) {
	const ext = extname(path).toLowerCase();
	if (!['.jpg', '.jpeg', '.png'].includes(ext)) continue;

	const input = await readFile(path);
	const { width } = await sharp(input).metadata();
	let pipeline = sharp(input).rotate();
	if (width && width > MAX_WIDTH) pipeline = pipeline.resize({ width: MAX_WIDTH });
	pipeline =
		ext === '.png'
			? pipeline.png({ compressionLevel: 9, effort: 10 })
			: pipeline.jpeg({ quality: 80, mozjpeg: true });
	const output = await pipeline.toBuffer();

	before += input.length;
	if (output.length < input.length * 0.95) {
		await writeFile(path, output);
		after += output.length;
		changed++;
	} else {
		after += input.length;
	}
}

const mb = (n) => (n / 1024 / 1024).toFixed(1);
console.log(`${changed} files rewritten: ${mb(before)} MB -> ${mb(after)} MB`);
