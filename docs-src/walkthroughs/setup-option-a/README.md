# Setup walkthrough (Option A, Docker)

The spec is `../setup-option-a.json` (and `ja.json` here for Japanese). It follows the Setup
chapter as rewritten in December 2026: S.0 to S.4, with the readiness check in S.0,
`docker compose up -d --wait` in S.2, and one connect prompt in S.3.

The answers in `answers/` and the outputs in the spec come from a real run on 2026-12-10:
Claude Code, a fresh clone at `~/courses/bewl-ai`, and a fresh Option A instance on
DXP 2026.Q3.10. The home folder is shown as `/Users/learner`. The activation key was placed in
`configs/local/deploy/` before S.0, so the S.0 answer doesn't list the Downloads folder.
Only the Markdown of the answers was adjusted (blank lines and list levels), so that they
render; their words are the agent's.

When the chapter changes again, record the changed sections again, update the scenes,
answers and media, then narrate (`scripts/narrate_walkthroughs.py`) and rebuild.
