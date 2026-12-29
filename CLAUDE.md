# docsync

Goal: find docs made stale by a code change, then suggest repairs.
Stages: 1) code-to-docs map 2) detection and evaluation 3) LLM generation and repair 4) GitHub App 5) React site
Out of scope for now: chat, diagrams, languages other than Python, user accounts.

- Run tests with `uv run pytest`
- Work on a branch, one small task at a time
- Never execute code from analysed repos
- Explain design choices; I need to be able to defend them in interviews
