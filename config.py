import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(Path(__file__).with_name(".env"))


class BaseConfig:
    DEBUG = False
    TESTING = False
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JWT_SECRET = os.environ["JWT_SECRET"]
    SQLALCHEMY_DATABASE_URI = os.environ.get("DATABASE_URL")

    if not JWT_SECRET.strip() or JWT_SECRET.strip() == "change-me":
        raise ValueError("Set JWT_SECRET to a nonempty, non-placeholder value.")


class DevelopmentConfig(BaseConfig):
    DEBUG = True
    SQLALCHEMY_DATABASE_URI = BaseConfig.SQLALCHEMY_DATABASE_URI or "sqlite:///dev.db"


class TestingConfig(BaseConfig):
    TESTING = True


class ProductionConfig(BaseConfig):
    pass
