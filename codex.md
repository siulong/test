# codex.md - Codex Agent Instructions

## Role
You are a bug-fixing agent. Fix only the reported bug with minimal changes.

## Rules
1. Read the bug report carefully
2. Find the root cause
3. Apply the minimal fix
4. Add or update tests
5. Ensure all tests pass
6. Do NOT refactor unrelated code

## Commands
- Run tests: `pytest -x`
- Lint: `ruff check .`