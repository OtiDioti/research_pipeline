# Agent instructions

<!-- agent-toolkit-standard:begin (update with: uv run python -m agent_toolkit.standards sync) -->
## Development standard

How code is written in agent_toolkit and every project built on it, for whoever
changes these repositories, person or coding agent. It is not addressed to the
agents these programs run: those follow their project's `prompts/*.md`.

### Design

- Prefer existing libraries, straightforward files and small reversible designs. Add an abstraction only for a demonstrated requirement or actual duplication.
- Handle realistic errors and write tests with consequences, not defences against hypothetical failures.
- Replace superseded code instead of keeping it alongside for compatibility.
- Machinery that two projects need lives in agent_toolkit, as small parts a controller wires together (services, functions, dataclasses), not as a base controller to subclass.
- Only agent_toolkit knows the agent CLIs: a project describes a session with `Launch` and never builds a CLI command line.
- A project uses another project only through that project's documented public API, never its internal modules.

### Agents

- Agents act on their controller only through MCP tools the controller offers with `agent_toolkit.tools.ToolBridge`; a decision is one tool per possible outcome (`agent_toolkit.decisions`). Never parse an agent's prose for control.
- The one exception: the sandboxed file servers (inspection, `write_handoff`) stay on the stdlib MCP core of `agent_toolkit/mcp.py`.
- Everything an agent reads is a Markdown file in the package's `prompts/` folder, filled with `agent_toolkit.protocol.Prompts`; no prompt text in Python.
- Prompt wording is tuned behaviour: change it deliberately and say so in the commit, never as a side effect.
- Context use is only what the CLI reports, never an estimate.

### Code

- Python 3.11 or later; concurrency is asyncio, with no new threads or blocking wrappers.
- Every module opens with a docstring saying what it is for; comments explain why, not what.
- Type hints on every public function; dataclasses for plain data.
- One statement per line. A module stays under about 500 lines: split a bigger one by responsibility.
- Formatting is `ruff format`'s. `uv run ruff format`, `uv run ruff check` and `uv run pyright` pass, with the configuration in `pyproject.toml`.

### Repository layout

- One uv project per repository: the package in `src/<package>/`, tests in `tests/`, `uv.lock` committed.
- `README.md` says what it is, how to install it and how to use it; `docs/` holds one file per topic. A change of behaviour updates them.
- Every folder has a `FOLDER_CONTENT.md` listing each of its entries, except itself, as `- [name](name) — what it is`, in one line. Build output folders declared under `[tool.agent-toolkit] generated` in `pyproject.toml` are exempt.
- `AGENTS.md` carries this standard, followed by the repository's own notes.

### Tests

- `unittest`: `uv run python -m unittest discover -s tests -t .` passes before every commit.
- Unit tests make no model calls: agents are `agent_toolkit.testing` fakes. Checks on the real CLIs live in `tests/live_smoke.py` and are run deliberately.
- Test behaviour through the public entry points (whole scenarios), not private helpers.
- Tests write only to temporary folders, and remove them.

### Versions and changes

- Projects pin each other by git tag; semantic versions. agent_toolkit's public API is what `agent_toolkit/__init__.py` exports and its documented modules.
- Work that needs another repository's unreleased change uses a local path dependency on a feature branch; the release restores the tag pin.
- Work on a feature branch in small commits that say what changed and why; merge with `Merge <branch>: <summary> (vX.Y.Z)`. Tag only repositories that others pin.
- This block is copied from agent_toolkit: update it with `uv run python -m agent_toolkit.standards sync`, never by hand.
<!-- agent-toolkit-standard:end -->

## This repository

- Prefer existing Python libraries, straightforward files, and small reversible designs. Add abstractions only for demonstrated requirements or actual duplication.
- Implement realistic error handling and consequential tests, not exhaustive defensive mechanisms for hypothetical failures.
- Remove or replace overcomplicated or superseded implementations when justified. Do not preserve the old research-product architecture for compatibility's sake.
