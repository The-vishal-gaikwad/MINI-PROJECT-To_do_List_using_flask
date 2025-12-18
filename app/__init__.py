from flask import Flask
from flask_sqlalchemy import SQLAlchemy 
db=SQLAlchemy() 
def create_app():
    app=Flask(__name__)
    app.config['SECRET_KEY']='YOU_ARE_SECRET_KEY'
    app.config['SQLALCHEMY_DATABASE_URI']='sqlite:///todo.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS']=False
    db.__init__(app)
    from models.auth import auth
    from models.task import task
    app.register_blueprint(auth)
    app.register_blueprint(task)
    return app
