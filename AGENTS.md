# Repository Guidelines

## Project Structure

Each directory under `skills/` is a standalone Codex skill. Keep its instructions in `SKILL.md` and any supporting scripts inside the same directory so users can install it independently. For example, `skills/llm-evaluation/scripts/score.py` compares predicted labels with reference labels.

Keep the catalog in `README.md` synchronized with the skill directories. Store synthetic scenarios in `examples/pilots.md` and scoring fixtures in `examples/*.json`.

## Development and Validation

Run these commands from the repository root with Python 3.9 or later. No build step, API keys, or database are required.

- `python3 scripts/check.py` runs the same checks as GitHub Actions on pushes and pull requests.
- `python3 skills/llm-evaluation/scripts/score.py examples/gold.json examples/predicted.json` should report one correct answer and two answered items out of three. Exit code 0 means scoring succeeded. Invalid input returns 2.

## Skill Format and Coding Style

Use lowercase letters and digits separated by single hyphens for directory names. Keep names under 64 characters. Start each file with exactly four frontmatter lines, following this pattern:

```yaml
---
name: spring-jdbc
description: "Используй для проверки транзакций Spring JDBC."
---
```

Match the name to the directory and give each skill a unique, nonempty JSON-quoted description. Write numbered instructions in Russian and finish with a `## Контрольный пример` section showing the expected outcome.

Use four spaces for Python indentation and snake_case for functions and variables.

## Testing Guidelines

Add `test_*` methods to the `Checks` class in `scripts/check.py` using Python’s `unittest`. Cover valid results, boundary cases, and malformed inputs. No minimum code coverage is configured. For changes to agent behavior, run a relevant pilot in a target application and record the observed result.

## Commits and Pull Requests

Use short, imperative Conventional Commit subjects such as `docs(spring-jdbc): clarify rollback checks`. In pull requests, identify the affected skills, explain the behavior change, link related issues, and report automated checks and any pilot results separately.
