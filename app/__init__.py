from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from config import Config

db = SQLAlchemy()

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)

    from app.routes.main import bp as main_bp
    app.register_blueprint(main_bp)

    from app.routes.countries import bp as countries_bp
    app.register_blueprint(countries_bp)

    from app.routes.people import bp as people_bp
    app.register_blueprint(people_bp)

    return app
