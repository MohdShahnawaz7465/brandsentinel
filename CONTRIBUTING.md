# Contributing to BrandSentinel

Thanks for contributing! BrandSentinel keeps its **JavaScript browser engine** and **Python FastAPI engine** in exact parity.

## Workflow
1. Fork and create a feature branch.
2. Run both test suites before opening a PR:
   ```bash
   npm ci
   npm test
   node build.js

   cd backend
   pip install -r requirements.txt -r requirements-dev.txt
   ruff check app tests
   python -m unittest discover -s tests -p "test_*.py" -v
   ```
3. If you change claim-matching or rule logic in `src/engine.js`, apply the matching change to `backend/app/engine.py` so golden parity tests stay green.
4. Keep commits focused and never commit `.env` files, API keys, or screenshots with private data.
