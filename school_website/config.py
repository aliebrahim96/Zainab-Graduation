import os
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / ".env")

_LOCAL_DEFAULT_DB = "mysql+pymysql://root:@127.0.0.1:3306/school_management"


def _normalize_database_url(url: str | None) -> str:
    """Ensure PyMySQL driver and valid URL for SQLAlchemy (Railway may supply mysql://)."""
    if not url:
        return _LOCAL_DEFAULT_DB
    url = url.strip()
    if url.startswith("mysql://"):
        url = "mysql+pymysql://" + url[len("mysql://") :]
    elif url.startswith("mysql+pymysql://"):
        pass
    else:
        return url
    # PyMySQL/SQLAlchemy expect utf8mb4 for Arabic content
    if "charset=" not in url:
        sep = "&" if "?" in url else "?"
        url = f"{url}{sep}charset=utf8mb4"
    return url


def _database_url_from_env() -> str:
    raw = (
        os.environ.get("DATABASE_URL")
        or os.environ.get("MYSQL_URL")
        or os.environ.get("MYSQL_PUBLIC_URL")
    )
    return _normalize_database_url(raw)


class Config:
    # Local default 5001 (macOS AirPlay uses 5000). Railway injects PORT in production.
    PORT = int(os.environ.get("PORT", "5001"))
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-only-change-in-production")
    SQLALCHEMY_DATABASE_URI = _database_url_from_env()
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_ENGINE_OPTIONS = {
        "pool_pre_ping": True,
        "pool_recycle": 300,
    }
    WTF_CSRF_ENABLED = True

    @staticmethod
    def is_production() -> bool:
        if os.environ.get("RAILWAY_ENVIRONMENT"):
            return True
        return os.environ.get("FLASK_ENV", "development").lower() == "production"