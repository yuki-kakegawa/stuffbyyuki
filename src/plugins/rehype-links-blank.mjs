import { visit } from 'unist-util-visit';

/**
 * Open all content links in a new tab (skip hash / mailto / tel).
 */
export default function rehypeLinksBlank() {
	return (tree) => {
		visit(tree, 'element', (node) => {
			if (node.tagName !== 'a' || !node.properties) return;
			const href = String(node.properties.href ?? '');
			if (!href || href.startsWith('#') || href.startsWith('mailto:') || href.startsWith('tel:')) {
				return;
			}
			node.properties.target = '_blank';
			const existing = node.properties.rel;
			const rel = new Set(
				Array.isArray(existing) ? existing : existing ? String(existing).split(/\s+/) : [],
			);
			rel.add('noopener');
			rel.add('noreferrer');
			node.properties.rel = [...rel];
		});
	};
}
