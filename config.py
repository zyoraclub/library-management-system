"""Application configuration, loaded from the environment."""

import os


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-only-change-in-production")
    DATABASE = os.environ.get("DATABASE_PATH", "library.db")
    DEBUG = os.environ.get("FLASK_DEBUG", "false").lower() == "true"
    LOAN_DAYS = int(os.environ.get("LOAN_DAYS", "14"))
