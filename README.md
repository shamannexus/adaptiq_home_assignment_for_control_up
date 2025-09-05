# UI + API Test Suite: SauceDemo & Airport Gap for Interview

Contain pytest-based test suite that covers:

- **UI tests** (Playwright) against https://www.saucedemo.com
- **API tests** (Requests) against https://airportgap.com

## Tech
- Python 3.10+
- Pytest
- Playwright 
- Requests
- Python-dotenv

## Setup
Create and activate a virtualenv (recommended):
```bash
python -m venv .venv
source .venv/bin/activate 
```
Install dependencies:
```bash
pip install -r requirements.txt
playwright install
```

## Environment Variables

Credentials for SauceDemo are loaded from `.env`.

Create `.env` in project root (or copy from `.env.example`):

```bash
cp .env.example .env
```

Then update values if needed:

```env
SAUCE_USER=standard_user
SAUCE_PASS=secret_sauce
```

The tests will automatically load them via `python-dotenv`.

## Running Tests

- Run **all tests**:
```bash
pytest -v
```

- Run **only UI** tests (browser less mode):
```bash
pytest -v -m ui
```

- Run **UI** tests (using browser mode to debug):
```bash
pytest --headed --slowmo 1000 -m ui
```

- Run **only API** tests:
```bash
pytest -v -m api
```

