# Contributing to Spectropy

Thanks for your interest in contributing. Spectropy is an open research platform for AI-driven mineral exploration; the MVP is being built by a small team and we move fast.

## Ground rules

1. **Honesty in claims.** REE detection in VNIR–SWIR is hard; only Nd³⁺-bearing minerals show sharp diagnostic features. Don't add code or docs that claim assay-level accuracy. The MVP produces *prospectivity scores*, not concentrations.
2. **Earth Engine adapter.** Any new EE call lives behind `spectropy_ee.adapter.EarthEngineAdapter`. We keep this module swappable for the future commercial migration.
3. **No secrets in git.** Service-account keys, tokens, paid API keys never get committed. Use GitHub Actions secrets or a local `.env` file (already gitignored).
4. **Free-tier first.** Default deployment targets are GitHub Pages, Earth Engine non-commercial, Hugging Face Spaces (CPU), and 5 GB GCS free. Anything that costs money needs a written justification.

## Branching & PRs

- Branch off `main`. Use feature branches: `feat/<short-name>`, `fix/<short-name>`, `docs/<short-name>`.
- Open a PR against `main`. CI must be green before merge.
- Squash-merge by default; preserve commit messages on long-running feature branches.

## Code style

- **Python:** `ruff check` clean, `pytest` clean. Type hints encouraged; not gated.
- **TypeScript:** `npm run typecheck` clean, no `any` in committed code.
- **Notebooks:** clear outputs before committing.

## Reporting issues

Open a GitHub issue with:
- AOI / dataset
- Steps to reproduce
- Expected vs actual behaviour
- Logs or screenshots if relevant

## Contact

Spectropy · enquiry@spectropy.space · [www.spectropy.space](https://www.spectropy.space)
