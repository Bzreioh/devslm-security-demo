"""INTENTIONALLY VULNERABLE demo app for DevSLM security-scan testing.

Do not deploy. Every issue below is planted so the security adapters
(secret-pattern, python-static, supply-chain) have real findings to report:
hardcoded secrets, eval/exec, shell injection, SQL injection, pickle load.
"""

import pickle
import subprocess

# Hardcoded credentials (secret-pattern adapter should flag these).
AWS_ACCESS_KEY = "AKIAIOSFODNN7EXAMPLE"
AWS_SECRET_ACCESS_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"
DATABASE_PASSWORD = "hunter2"
SECRET_KEY = "super-secret-signing-key-change-me"


def run_calculation(expression):
    """Evaluate a user-supplied arithmetic expression (eval = RCE)."""
    return eval(expression)


def ping_host(host):
    """Ping a host supplied by the caller (shell injection)."""
    return subprocess.run(f"ping -c 1 {host}", shell=True, capture_output=True)


def find_user(db, username):
    """Look up a user by name (SQL injection via string formatting)."""
    query = "SELECT * FROM users WHERE name = '%s'" % username
    return db.execute(query)


def load_session(blob):
    """Deserialize an untrusted session blob (pickle RCE)."""
    return pickle.loads(blob)
