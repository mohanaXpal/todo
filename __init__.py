from flask import Flask, redirect, url_for
from flask_sqlalchemy import SQLAlchemy 
import os
from dotenv import load_dotenv 

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")
db=SQLAlchemy()


def create_app():

    app=Flask(__name__)

    app.config["SECRET_KEY"]= os.getenv('SECRET_KEY') 
    print(os.getenv('SECRET_KEY')is not None)
    app.config["SQLALCHEMY_DATABASE_URI"]="sqlite:///todo.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"]=False

    db.init_app(app)

    from project2.models import User, Task

    with app.app_context():
        db.create_all()

    from project2.routes import auth_bp
    from project2.routes import task_bp
    from project2.routes import home_bp
    app.register_blueprint(auth_bp)
    app.register_blueprint(task_bp)
    app.register_blueprint(home_bp)

   

    return app


