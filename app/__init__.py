from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from app.config import Config

db = SQLAlchemy()
migrate = Migrate()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    
    db.init_app(app)
    migrate.init_app(app, db)
    
    from app.controllers.product_controller import product_bp
    app.register_blueprint(product_bp, url_prefix='/products')
    
    @app.route('/')
    def index():
        return '<meta http-equiv="refresh" content="0; url=/products">'
    
    return app
