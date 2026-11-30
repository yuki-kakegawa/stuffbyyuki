import { fileURLToPath } from 'node:url';
import sharp from 'sharp';
import { visit } from 'unist-util-visit';

const PUBLIC_DIR = fileURLToPath(new URL('../../public', import.meta.url));

function textOf(node) {
	if (node.type === 'text') return node.value;
	return (node.children ?? []).map(textOf).join('');
}

/**
 * Post images: real width/height (no layout shift) and lazy loading after the first.
 * Photo credit lines ("Photo by … on Unsplash") get a `credit` class.
 */
export default function rehypeImages() {
	return async (tree) => {
		const images = [];
		visit(tree, 'element', (node) => {
			if (node.tagName === 'img') images.push(node);
			if (node.tagName === 'p' && /^Photo (by|on) /.test(textOf(node).trim())) {
				node.properties.className = ['credit'];
			}
		});

		await Promise.all(
			images.map(async (img, i) => {
				img.properties.decoding = 'async';
				if (i > 0) img.properties.loading = 'lazy';
				const src = String(img.properties.src ?? '');
				if (!src.startsWith('/') || img.properties.width) return;
				try {
					const { width, height } = await sharp(PUBLIC_DIR + decodeURI(src)).metadata();
					if (width && height) {
						img.properties.width = width;
						img.properties.height = height;
					}
				} catch {
					// Missing or unreadable file: leave the tag as is.
				}
			}),
		);
	};
}
