import type { CollectionEntry } from 'astro:content';
import { POSTS_PER_PAGE } from '../consts';

export type Post = CollectionEntry<'posts'>;

export function sortPosts(posts: Post[]): Post[] {
	return [...posts].sort((a, b) => b.data.pubDate.valueOf() - a.data.pubDate.valueOf());
}

export function totalPagesFor(count: number): number {
	return Math.max(1, Math.ceil(count / POSTS_PER_PAGE));
}

export function paginatePosts(posts: Post[], page: number): Post[] {
	const start = (page - 1) * POSTS_PER_PAGE;
	return posts.slice(start, start + POSTS_PER_PAGE);
}

/** Static paths for /section/page/N/ (page 1 stays at /section/). */
export function categoryPagePaths(posts: Post[]) {
	const sorted = sortPosts(posts);
	const totalPages = totalPagesFor(sorted.length);
	return Array.from({ length: Math.max(0, totalPages - 1) }, (_, i) => {
		const currentPage = i + 2;
		return {
			params: { page: String(currentPage) },
			props: {
				posts: paginatePosts(sorted, currentPage),
				currentPage,
				totalPages,
			},
		};
	});
}
