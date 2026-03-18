from flask import Flask
from flask_sqlalchemy import SQLAlchemy

# Initialize the database object (not connectining to a specific app)
db = SQLAlchemy()

def create_app():
    app = Flask(__name__)


    #Load configuration from the config.py file
    from config import Config
    app.config.from_object(Config)

    # Connect the database to a specific app
    db.init_app(app)

    #import and regeister the Blueprints (Routes)
    # doing this here helps avoiding circular imports
    from .controllers.user_routes import user_bp
    app.register_blueprint(user_bp)

    return app

