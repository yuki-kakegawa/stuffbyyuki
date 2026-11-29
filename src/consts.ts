export const SITE_TITLE = 'Stuff by Yuki';
export const SITE_DESCRIPTION =
	'Yuki’s Blog — data stuff, and what it’s like to do the work.';
export const SITE_TAGLINE = 'Data stuff, and what it’s like to do the work.';
export const SITE_URL = 'https://stuffbyyuki.com';
export const AUTHOR_NAME = 'Yuki Kakegawa';
export const AUTHOR_EMAIL = 'yuki@oremdata.com';
export const LINKEDIN_URL = 'https://www.linkedin.com/in/yukikakegawa/';
export const GITHUB_URL = 'https://github.com/StuffbyYuki';
export const OREM_URL = 'https://oremdata.com/';
export const PERSONAL_URL = 'https://yukikakegawa.me/';

/** Homepage (and paginated archive) page size */
export const POSTS_PER_PAGE = 12;

/**
 * Brevo (Sendinblue) subscribe form iframe — same embed as the WordPress sidebar.
 * Override with PUBLIC_BREVO_FORM_URL if the form URL changes.
 */
export const BREVO_FORM_URL =
	import.meta.env.PUBLIC_BREVO_FORM_URL ??
	'https://fe6a5519.sibforms.com/serve/MUIFAJac_FM1wu_r3iTvSml6g4QJhMYGaV_HG-VnfqtAijYMTw5Xex7-5dtio_ixD9VarnsOpyo6lgqNQ6kBuNKaMiv87-A5fhrFNDZOMnO-esWfBlfFyb-sKuwyUvdC5YER4jmBWkhNT7ElI248xYbWDBmMc8tEag_bWaebj7BzxWn_dv9SFQMQWZazyUkUvgOb8PNyGos1bEAN';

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
