import { redirect } from '@sveltejs/kit';
import type { PageServerLoad } from './$types';

export const load: PageServerLoad = ({ cookies }) => {
	if (cookies.get('eingeloggt') !== 'ja') {
		redirect(303, '/login');
	}
};