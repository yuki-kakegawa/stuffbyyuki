export const SITE_TITLE = 'Stuff by Yuki';
export const SITE_DESCRIPTION =
	'Data tools, engineering notes, and perspectives from Yuki Kakegawa.';
export const SITE_URL = 'https://stuffbyyuki.com';
export const AUTHOR_NAME = 'Yuki Kakegawa';
export const AUTHOR_EMAIL = 'yuki@oremdata.com';
export const LINKEDIN_URL = 'https://www.linkedin.com/in/yukikakegawa/';
export const GITHUB_URL = 'https://github.com/StuffbyYuki';
export const OREM_URL = 'https://www.oremdata.com/';

/** Set after creating a Buttondown account — username from buttondown.com */
export const BUTTONDOWN_USERNAME = import.meta.env.PUBLIC_BUTTONDOWN_USERNAME ?? '';

/** Access key from web3forms.com (free). Override with PUBLIC_WEB3FORMS_KEY. */
export const WEB3FORMS_ACCESS_KEY = import.meta.env.PUBLIC_WEB3FORMS_KEY ?? '';

/**
 * Giscus config — fill after enabling Discussions on the public GitHub repo.
 * Get values from https://giscus.app
 */
export const GISCUS = {
	repo: import.meta.env.PUBLIC_GISCUS_REPO ?? 'StuffbyYuki/stuffbyyuki',
	repoId: import.meta.env.PUBLIC_GISCUS_REPO_ID ?? '',
	category: import.meta.env.PUBLIC_GISCUS_CATEGORY ?? 'Announcements',
	categoryId: import.meta.env.PUBLIC_GISCUS_CATEGORY_ID ?? '',
};
