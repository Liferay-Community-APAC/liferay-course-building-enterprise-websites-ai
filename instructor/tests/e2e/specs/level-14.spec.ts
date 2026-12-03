import {expect, request, test} from '@playwright/test';

import {adminApi, getJSON, guestApi} from '../support/api';
import {pageAs} from '../support/browser';
import {baseURL} from '../support/env';
import {SITE_PATH} from '../support/levels-6-9';

// Level 14 is a bonus, and it needs the AI Hub mock running (node bonus/ai-hub/server.mjs).
// When the mock doesn't answer, these tests are skipped, so a full run of the course's
// levels still passes. Point them at another port with AI_HUB_URL.

const AI_HUB = process.env.AI_HUB_URL ?? 'http://localhost:3010';
const CHATBOT = 'CLARITY_ASSISTANT';

test.beforeAll(async () => {
	const api = await request.newContext();
	const up = await api.get(`${AI_HUB}/api/state`, {timeout: 5_000}).then((r) => r.ok()).catch(() => false);

	await api.dispose();
	test.skip(!up, `The AI Hub mock isn't running at ${AI_HUB} (Level 14 is a bonus)`);
});

test('AC 14.2-1 · Guest can search through the headless search API, and finds the return policy FAQ', async ({baseURL}) => {
	const guest = await request.newContext({baseURL});
	const response = await guest.get('/o/search/v1.0/search', {params: {pageSize: 10, search: 'return policy'}});

	expect(response.status(), 'a Service Access Policy lets Guest call getSearchPage').toBe(200);

	const titles = ((await response.json()).items ?? []).map((i: any) => i.title);

	expect(titles).toContain('What is your return policy?');
	await guest.dispose();
});

test('AC 14.4-1 · CLARITY_ASSISTANT is enabled, with an enabled Liferay Search agent and an enabled LLM agent', async () => {
	const api = await request.newContext();
	const state = await (await api.get(`${AI_HUB}/api/state`)).json();
	const bot = state.chatbots.find((c: any) => c.erc === CHATBOT);

	expect(bot, `chatbot ${CHATBOT}`).toBeTruthy();
	expect(bot.enabled).toBe(true);

	const agents = bot.agents.map((erc: string) => state.agents.find((a: any) => a.erc === erc)).filter((a: any) => a?.enabled);

	expect(agents.map((a: any) => a.type).sort(), 'enabled assigned agent types').toEqual(expect.arrayContaining(['answer', 'search']));
	await api.dispose();
});

test('AC 14.4-2 · asked about returns, the chatbot answers 30 days, with the return policy FAQ as a source', async () => {
	test.setTimeout(150_000);

	const api = await request.newContext();
	const response = await api.post(`${AI_HUB}/api/chatbots/${CHATBOT}/chat`, {
		data: {message: 'What is your return policy?'},
		timeout: 140_000,
	});
	const body = await response.json();

	expect(response.status(), body.error).toBe(200);
	expect(body.answer).toMatch(/30/);
	expect(body.sources.map((s: any) => s.title)).toContain('What is your return policy?');
	await api.dispose();
});

test('AC 14.5-1 · as Guest, Home and FAQ load the chat through Click to Chat, and its bubble shows the intro message', async ({browser}) => {
	const {context, page} = await pageAs(browser, 'guest');

	for (const path of ['home', 'faq']) {
		await page.goto(`${SITE_PATH}/${path}`);

		const script = page.locator('script#aihub-chatbot-widget-script');

		await expect(script, `${path} has Click to Chat's AI Hub script`).toHaveCount(1);
		await expect(script).toHaveAttribute('src', `${AI_HUB}/documents/d/global/index-js`);
		await expect(script).toHaveAttribute('chatbot-external-reference-code', CHATBOT);
	}

	const host = page.locator(`[data-ai-hub-chat="${CHATBOT}"]`);

	await host.locator('.bubble').click();
	await expect(host.locator('.m.bot').first()).not.toBeEmpty();
	await expect(host.locator('.m.bot').first()).not.toContainText("isn't available");
	await context.close();
});

// ⭐14.9, the Clarity Team Assistant: a second chatbot that adds tasks to the Team Tasks Space
// through an HTTP Request agent. It's an extra, so these tests are skipped when the mock has
// no CLARITY_TEAM_ASSISTANT. AC 14.9-3 creates a task and deletes it again (twice, so it
// leaves the Recycle Bin too).

test.describe('⭐14.9 the Clarity Team Assistant', () => {
	const TEAM_BOT = 'CLARITY_TEAM_ASSISTANT';
	const TASKS = '/o/c/teamtasks/scopes/space-team-tasks';

	test.beforeAll(async () => {
		const api = await request.newContext();
		const state = await api.get(`${AI_HUB}/api/state`, {timeout: 5_000}).then((r) => (r.ok() ? r.json() : null)).catch(() => null);

		await api.dispose();
		test.skip(!state?.chatbots?.some((c: any) => c.erc === TEAM_BOT), `No ${TEAM_BOT} in the AI Hub mock (⭐14.9 is an extra)`);
	});

	async function chat(message: string, origin?: string) {
		const api = await request.newContext();
		const response = await api.post(`${AI_HUB}/api/chatbots/${TEAM_BOT}/chat`, {
			data: {message},
			headers: origin ? {Origin: origin} : {},
			timeout: 140_000,
		});
		const body = await response.json().catch(() => ({}));

		await api.dispose();

		return {body, status: response.status()};
	}

	test('AC 14.9-1 · the Team Task structure accepts only space-team-tasks, and Guest can\'t list its tasks', async () => {
		const admin = await adminApi();
		const definition = await getJSON(admin, '/o/object-admin/v1.0/object-definitions/by-external-reference-code/TEAM_TASK_STRUCTURE');
		const settings = Object.fromEntries(definition.objectDefinitionSettings.map((s: any) => [s.name, s.value]));

		expect(definition.restContextPath).toBe('/o/c/teamtasks');
		expect(settings.acceptedGroupExternalReferenceCodes).toBe('space-team-tasks');
		expect(definition.objectFields.map((f: any) => f.name)).toEqual(expect.arrayContaining(['assignee', 'details', 'dueDate', 'title']));

		const guest = await guestApi();

		expect((await guest.get(TASKS)).status(), 'Guest lists the Team Tasks').not.toBe(200);
		await guest.dispose();
		await admin.dispose();
	});

	test('AC 14.9-2 · CLARITY_TEAM_ASSISTANT has an enabled HTTP Request agent on the Team Tasks path and an LLM agent, and the Liferay Connection signs in with c_teamtask.everything', async () => {
		const api = await request.newContext();
		const state = await (await api.get(`${AI_HUB}/api/state`)).json();
		const bot = state.chatbots.find((c: any) => c.erc === TEAM_BOT);

		expect(bot.enabled).toBe(true);

		const agents = bot.agents.map((erc: string) => state.agents.find((a: any) => a.erc === erc)).filter((a: any) => a?.enabled);
		const http = agents.find((a: any) => a.type === 'http');

		expect(http, 'an enabled HTTP Request agent').toBeTruthy();
		expect(http.http).toMatchObject({method: 'POST', path: TASKS});
		expect(agents.some((a: any) => a.type === 'answer'), 'an enabled LLM agent').toBe(true);
		expect(state.configuration.liferayClientSecretSet, 'a Liferay Connection secret is saved').toBe(true);

		const signIn = await api.post(`${AI_HUB}/api/test-liferay-client`, {data: {}});

		expect(signIn.status(), 'Test Sign-In').toBe(200);
		expect((await signIn.json()).scope).toContain('c_teamtask.everything');
		await api.dispose();
	});

	test('AC 14.9-3 · "Remind Christian to update the returns FAQ by Friday" adds a task for Christian Carter, due this Friday', async () => {
		test.setTimeout(180_000);

		const {body, status} = await chat('Remind Christian to update the returns FAQ by Friday');

		expect(status, body.error).toBe(200);
		expect(body.actions, 'Created in Liferay').toHaveLength(1);

		const admin = await adminApi();
		const task = await getJSON(admin, `/o/c/teamtasks/${body.actions[0].id}`);

		try {
			expect(task.assignee).toBe('Christian Carter');
			expect(task.title).toMatch(/returns FAQ/i);

			const due = new Date(task.dueDate);
			const days = (due.getTime() - Date.UTC(new Date().getUTCFullYear(), new Date().getUTCMonth(), new Date().getUTCDate())) / 86_400_000;

			expect(due.getUTCDay(), 'due on a Friday').toBe(5);
			expect(days, 'the coming Friday').toBeGreaterThanOrEqual(0);
			expect(days).toBeLessThan(7);
		}
		finally {
			await admin.delete(`/o/c/teamtasks/${task.id}`);
			await admin.delete(`/o/c/teamtasks/${task.id}`);
			await admin.dispose();
		}
	});

	test('AC 14.9-4 · "What\'s the weather like?" adds nothing, and the answer says how to ask for a task', async () => {
		test.setTimeout(180_000);

		const admin = await adminApi();
		const before = (await getJSON(admin, `${TASKS}?pageSize=1`)).totalCount;
		const {body, status} = await chat("What's the weather like?");

		expect(status, body.error).toBe(200);
		expect(body.actions ?? []).toHaveLength(0);
		expect(body.answer).toMatch(/task|remind/i);
		expect((await getJSON(admin, `${TASKS}?pageSize=1`)).totalCount).toBe(before);
		await admin.dispose();
	});

	test('AC 14.9-5 · the Team Assistant answers the console only: from a web page it answers 403', async () => {
		const {status} = await chat('Remind Ian to renew the SSL certificate', baseURL ?? 'http://localhost:8080');

		expect(status).toBe(403);
	});
});
