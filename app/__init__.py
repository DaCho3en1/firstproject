from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from .config import DevelopmentConfig, TestingConfig, ProductionConfig

from dotenv import load_dotenv
load_dotenv()

db = SQLAlchemy()
migrate = Migrate()

def create_app(config_name):
    app = Flask(__name__)

    # your mapping + from_object
    config_map = {
        "development": DevelopmentConfig,
        "testing": TestingConfig,
        "production": ProductionConfig,
    }
    chosen_class = config_map.get(config_name, DevelopmentConfig)
    app.config.from_object(chosen_class)

    db.init_app(app)
    migrate.init_app(app, db)
    from .routes import main_bp
    app.register_blueprint(main_bp)

    return app