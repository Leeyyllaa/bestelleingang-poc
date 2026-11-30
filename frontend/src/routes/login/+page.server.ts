import { fail, redirect } from '@sveltejs/kit';
import { LOGIN_PASSWORT } from '$app/env/private';
import type { Actions } from './$types';

export const actions: Actions = {
	default: async ({ request, cookies }) => {
		const formular = await request.formData();
		const passwort = formular.get('passwort');

		if (passwort !== LOGIN_PASSWORT) {
			return fail(401, { fehler: 'Falsches Passwort' });
		}

		cookies.set('eingeloggt', 'ja', { path: '/', httpOnly: true, maxAge: 60 * 60 * 8 });
		redirect(303, '/');
	}
};