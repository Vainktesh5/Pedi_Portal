"""Configuration for PEDI Portal. Keep real secrets in .env / host environment."""
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

SECRET_KEY = os.getenv("SECRET_KEY", "")
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = int(os.getenv("DB_PORT", "5432"))
DB_NAME = os.getenv("DB_NAME", "pedi")
DB_USER = os.getenv("DB_USER", "postgres")
DB_PASS = os.getenv("DB_PASS", "")
SYNC_TOKEN = os.getenv("SYNC_TOKEN", "")

# Full path to pg_dump.exe on Windows, or "pg_dump" if available on PATH.
PG_DUMP_PATH = os.getenv("PG_DUMP_PATH", "pg_dump")
UPLOAD_FOLDER = os.getenv("UPLOAD_FOLDER", str(BASE_DIR / "static" / "uploads"))
