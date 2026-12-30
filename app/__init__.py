import os

from flask import Flask

from config import DevelopmentConfig, ProductionConfig, TestingConfig

from .extensions import db, migrate

CONFIGS = {
    "development": DevelopmentConfig,
    "testing": TestingConfig,
    "production": ProductionConfig,
}


def create_app(config_name=None):
    app = Flask(__name__)
    name = config_name if config_name is not None else os.getenv("APP_ENV")
    if name not in CONFIGS:
        raise ValueError("Set config_name or APP_ENV to development, testing, or production.")

    config_class = CONFIGS[name]
    app.config.from_object(config_class)
    app.config["CONFIG_CLASS"] = config_class.__name__
    if not app.config["SQLALCHEMY_DATABASE_URI"]:
        raise ValueError(f"DATABASE_URL is required in {name}.")

    db.init_app(app)
    migrate.init_app(app, db)

    from .security_findings import security_findings_bp

    app.register_blueprint(security_findings_bp, url_prefix="/security_findings")

    return app
