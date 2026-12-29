"""Intentionally insecure configuration for scanner testing."""

DEBUG = True
HOST = "0.0.0.0"
# Plaintext credentials in config (secret-pattern adapter should flag).
ADMIN_PASSWORD = "admin12345"
DATABASE_URL = "postgresql://app:s3cret@db.internal:5432/prod"
ALLOW_ANY_ORIGIN = "*"
