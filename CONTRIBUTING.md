# Contributing

Improvements are welcome: sharper domain checklists, better examples, new skills, fixes to the tools, and translations of the example pages.

## Where to edit

- `shared/references/`, `shared/snippets/`, `shared/scripts/rgraph.py`, `shared/assets/srg.schema.json` — the single source of everything the skills share. Never edit the copies inside `skills/<name>/`; the build overwrites them.
- `skills/<name>/SKILL.md`, its own `references/` file, `paper.md`, and any skill-specific script.
- `examples/graphs/*.json`, `examples/models/*.json` and the prose of `examples/*.md` (blocks between `BEGIN GENERATED` and `END GENERATED` markers are rendered by the build).

## Before opening a pull request

```
python tools/build.py                      # sync, validate, render, package
python -m unittest discover -s tests       # tests for rgraph.py and model_audit.py
pip install skills-ref && agentskills validate skills/<name>
```

Keep every `SKILL.md` body short enough that `portable/<name>/instructions.md` stays under 8,000 characters (the build reports the sizes), keep descriptions under 1,024 characters and free of angle brackets, and keep every example graph free of checker warnings (or acknowledge a warning explicitly with a reason).

## Content rules

Cite only sources you have checked, mark anything uncertain, and keep the safety boundaries of each skill intact. Domain content should state the reasoning of recognised authorities and say where they disagree, rather than settle genuine disputes by fiat.
