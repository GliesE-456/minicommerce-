# repo-root/conftest.py
import os
from pathlib import Path
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent
# prefer backend/.env then repo root .env
envfile = ROOT / "backend" / ".env"
if not envfile.exists():
    envfile = ROOT / ".env"
if envfile.exists():
    load_dotenv(dotenv_path=str(envfile))
else:
    os.environ.setdefault("SECRET_KEY", "test-secret-key")
    os.environ.setdefault("DEBUG", "True")
    os.environ.setdefault("DATABASE_NAME", "minicommerce_test")
    os.environ.setdefault("DATABASE_USER", "postgres")
    os.environ.setdefault("DATABASE_PASSWORD", "postgres")
    os.environ.setdefault("DATABASE_HOST", "127.0.0.1")
    os.environ.setdefault("DATABASE_PORT", "5432")