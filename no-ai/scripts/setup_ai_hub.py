"""Level 14.2 to 14.4: set up the AI Hub mock (bonus/ai-hub) through its console API.

  --step 14.2  point the mock at this Liferay and run its connection test, then search Liferay
               for "return policy" as Guest, as the mock does. Until Guest may call the headless
               search (a Service Access Policy, set by hand in 14.2), both report the refusal.
  --step 14.3  the agents Clarity Content Search (Liferay Search) and Clarity Answer Builder (LLM)
  --step 14.4  the chatbot Clarity Assistant, then one question through its chat endpoint

The mock must be running (exercise 14.1: node bonus/ai-hub/server.mjs). Set AI_HUB_URL if it
isn't at http://localhost:3010. Every PUT creates or replaces the item, so this re-runs.

Usage: python3 -I scripts/setup_ai_hub.py --step 14.2|14.3|14.4
"""

import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from liferay_client import read_port

AI_HUB = os.environ.get("AI_HUB_URL", "http://localhost:3010").rstrip("/")

AGENTS = [
	{
		"description": "Retrieval worker for Clarity Vision Solutions: products, FAQs, articles and job openings.",
		"enabled": True,
		"erc": "CLARITY_CONTENT_SEARCH",
		"prompt": "Use only the retrieved content as evidence. Do not invent or infer missing facts.",
		"rag": {"blueprintExternalReferenceCode": "", "key": "liferay"},
		"title": "Clarity Content Search",
		"type": "search",
	},
	{
		"description": "Always runs last: writes the answer from the gathered information.",
		"enabled": True,
		"erc": "CLARITY_ANSWER_BUILDER",
		"prompt": (
			"You are Clarity Vision Solutions' website assistant. Build a clear, short answer to the "
			"original request from the gathered information alone. Never invent facts. If the "
			"information doesn't cover the question, say so and suggest contacting Clarity. Offer "
			"more details at the end."),
		"title": "Clarity Answer Builder",
		"type": "answer",
	},
]

CHATBOT = {
	"agents": ["CLARITY_CONTENT_SEARCH", "CLARITY_ANSWER_BUILDER"],
	"enabled": True,
	"erc": "CLARITY_ASSISTANT",
	"introMessage": "Hi! I'm the Clarity Assistant. Ask me about our eyewear, orders and returns, or careers at Clarity.",
	"placeholderMessage": "Ask about eyewear, orders or careers",
	"title": "Clarity Assistant",
}

QUESTION = "What is your return policy?"


def call(method, path, body=None, timeout=30):
	data = None if body is None else json.dumps(body).encode()
	request = urllib.request.Request(
		f"{AI_HUB}{path}", data=data, method=method, headers={"Content-Type": "application/json"})

	try:
		with urllib.request.urlopen(request, timeout=timeout) as response:
			return response.status, json.loads(response.read() or b"{}")
	except urllib.error.HTTPError as e:
		text = e.read().decode(errors="replace")

		try:
			return e.code, json.loads(text)
		except ValueError:
			return e.code, {"error": text}
	except urllib.error.URLError as e:
		raise SystemExit(
			f"The AI Hub mock doesn't answer at {AI_HUB} ({e.reason}). Start it first (exercise 14.1: "
			"node bonus/ai-hub/server.mjs in a second terminal).")


def connect():
	liferay = f"http://localhost:{read_port()}"
	status, _ = call("PUT", "/api/configuration", {"environmentURL": liferay})
	print(f"Configuration: Environment URL {liferay} ({status})")

	status, result = call("POST", "/api/test-connection", {})
	print(f"Connection test: {status} {result.get('message') or result.get('error')}")

	url = f"{liferay}/o/search/v1.0/search?search={urllib.parse.quote('return policy')}"

	try:
		with urllib.request.urlopen(url, timeout=30) as response:
			items = json.loads(response.read()).get("items", [])
			print("Search for 'return policy' as Guest:")

			for item in items[:10]:
				print(f"  {item.get('title')}")
	except urllib.error.HTTPError as e:
		print(f"Search for 'return policy' as Guest: refused ({e.code}).")
		print("  Allow it with a Service Access Policy, as the workbook's 14.2 shows, then run this again.")


def agents():
	for agent in AGENTS:
		status, _ = call("PUT", f"/api/agents/{agent['erc']}", agent)
		print(f"Agent {agent['erc']}: {status}")

	_, state = call("GET", "/api/state")

	for agent in state.get("agents", []):
		if agent.get("erc") in {a["erc"] for a in AGENTS}:
			print(json.dumps(agent, indent="\t", ensure_ascii=False))


def chatbot():
	status, _ = call("PUT", f"/api/chatbots/{CHATBOT['erc']}", CHATBOT)
	print(f"Chatbot {CHATBOT['erc']}: {status}")
	print(f"Asking: {QUESTION} (the mock's agent CLI writes the answer: up to two minutes)")
	status, reply = call("POST", f"/api/chatbots/{CHATBOT['erc']}/chat", {"history": [], "message": QUESTION}, timeout=180)

	if status != 200:
		raise SystemExit(f"The chat answered {status}: {reply.get('error')}")

	print()
	print(reply.get("answer"))
	print()
	print("Sources:")

	for source in reply.get("sources") or []:
		print(f"  {source.get('title')} {source.get('url', '')}")

	print("Run log:")

	for line in reply.get("log") or []:
		print(f"  {line if isinstance(line, str) else json.dumps(line, ensure_ascii=False)}")


def main():
	step = sys.argv[sys.argv.index("--step") + 1] if "--step" in sys.argv else None
	steps = {"14.2": connect, "14.3": agents, "14.4": chatbot}

	if step not in steps:
		raise SystemExit("Usage: python3 -I scripts/setup_ai_hub.py --step 14.2|14.3|14.4")

	steps[step]()


if __name__ == "__main__":
	main()
