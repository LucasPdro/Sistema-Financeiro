from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from config import Config

db = SQLAlchemy()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)

    with app.app_context():
        # Importamos o blueprint de dentro de routes
        from .routes import main
        app.register_blueprint(main)
        
        # Cria as tabelas se não existirem
        db.create_all()

    return app