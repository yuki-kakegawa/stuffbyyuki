// Writes a small WebP thumbnail for each post's heroImage to public/images/thumbs/<slug>.webp.
// Re-run after adding a post with a new hero image: node scripts/make-thumbs.mjs
import { mkdir, readdir, readFile } from 'node:fs/promises';
import sharp from 'sharp';

const POSTS = new URL('../src/content/posts/', import.meta.url).pathname;
const PUBLIC = new URL('../public', import.meta.url).pathname;
const OUT = `${PUBLIC}/images/thumbs`;

await mkdir(OUT, { recursive: true });
let count = 0;

for (const file of await readdir(POSTS)) {
	const hero = (await readFile(POSTS + file, 'utf8')).match(/^heroImage:\s*"?([^"\n]+)"?$/m)?.[1];
	if (!hero?.startsWith('/')) continue;
	const slug = file.replace(/\.mdx?$/, '');
	await sharp(PUBLIC + decodeURI(hero))
		.resize({ width: 480, withoutEnlargement: true })
		.webp({ quality: 78 })
		.toFile(`${OUT}/${slug}.webp`);
	count++;
}

console.log(`${count} thumbnails written to public/images/thumbs`);
