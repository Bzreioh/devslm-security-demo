# devslm-security-demo

> ⚠️ Intentionally vulnerable — for DevSLM **security scan** testing only.
> Never deploy this code.

Planted issues for the scanners to find:

- `app.py` — hardcoded AWS keys/password/secret, `eval()` on user input,
  `subprocess` with `shell=True`, SQL injection via `%` formatting,
  `pickle.loads()` on untrusted data.
- `settings.py` — `DEBUG = True`, plaintext admin password and DB URL.
- `requirements.txt` — unpinned dependencies (supply-chain adapter).
