# Contributing

Contributions are welcome! Please keep changes small, verifiable, and strictly scoped.

## Workflow

1. Fork and create a descriptive feature branch.
2. Keep `skills/<name>/SKILL.md` as the **single source of truth** (never duplicate skill bodies inside `adapters/`).
3. Keep `motion_artist_kit` zero-dependency (Python `>=3.9` standard library only).
4. Never commit API keys, private paths, `.env` files, heavy renders, or third-party assets without clear redistribution rights.
5. Run checks before opening a PR:
   ```bash
   PYTHONPATH=src python3 -m motion_artist_kit validate
   pytest -q
   PYTHONPATH=src python3 -m motion_artist_kit package
   ```

## Skill stability

Published skill `name` values are treated as stable contracts. Do not rename an existing skill without documenting a breaking SemVer bump.
