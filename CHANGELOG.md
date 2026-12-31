# Changelog

All notable changes to BrandSentinel are documented here.

## [1.1.0] - 2026-12-31
### Security & Reliability
- Fixed `backend/app/config.py` to use `os.environ.setdefault()` so terminal environment variables take precedence over `.env` files as documented.
- Added HTTP security headers middleware (`X-Content-Type-Options`, `X-Frame-Options`, `Referrer-Policy`, `Permissions-Policy`) in `backend/app/server.py`.
- Added length bounds to `MeaningIn` (`original`/`rewrite` max 20,000 chars, `must_keep` max 20 items).
- Stopped leaking raw upstream exception strings in `POST /api/ai-complete` `502` responses (logged server-side instead).
- Added regression tests in `backend/tests/test_security_headers.py`.

### Added & Cleaned
- Added MIT `LICENSE` (fixing the README license link and matching `package.json` metadata).
- Added `.gitattributes`, `pyproject.toml` (Ruff config), `backend/.env.example`, `backend/requirements-dev.txt`, `backend/Dockerfile`, and `backend/.dockerignore`.
- Added GitHub Actions CI (`.github/workflows/ci.yml`) covering Node tests, `build.js`, Ruff lint, and Python unit/parity tests.
- Added `CONTRIBUTING.md`, `SECURITY.md`, `CHANGELOG.md`, PR template, and bug report template.
- Filled missing metadata in `package.json` and removed obsolete root scratch patch files (`patch_app.js`, `clean_block.txt`, already applied in `src/app.js`).

## [1.0.0] - 2026-12
- Hackathon release with dual JS/Python parity engine, 52/52 claim benchmark, privacy receipts, and role-based approval workflow.
