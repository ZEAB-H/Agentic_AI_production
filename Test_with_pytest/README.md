# Test_with_pytest

Practice sandbox for learning **pytest**: layout, fixtures, parametrization, and testing small modules and classes.

## Layout

| Path | Role |
|------|------|
| `code/` | Package under test (mirrors domain folders). |
| `tests/` | Same folder names as `code/`; `test_*.py` next to the concept they cover. |
| `tests/conftest.py` | Shared fixtures (e.g. `BankAccount` helpers). |
| `pytest.ini` | Puts the project root on `PYTHONPATH` so `import code....` works. |
| `requirements-test.txt` | Pin for `pytest`. |

Example pairing:

- `code/data_processing/loader.py` → `tests/data_processing/test_loader.py`
- `code/finance/bank_account.py` → `tests/finance/test_bank_account.py`

## Setup

From this directory:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements-test.txt
```

On macOS/Linux, activate with `source .venv/bin/activate`.

## Run tests

Always run from **`Test_with_pytest`** (so `pytest.ini` applies):

```bash
cd Test_with_pytest
python -m pytest tests -v
```

Optional: run one file or keyword:

```bash
python -m pytest tests/finance/test_bank_account.py -v
python -m pytest tests -k transfer -v
```

## Notes

- **Python 3.8**: `loader.py` and `tagger.py` use `from __future__ import annotations` so `list[str]` hints work.
- The top-level package is named `code` for this exercise; in a larger app you might use a project-specific name to avoid clashing with the standard library `code` module.
