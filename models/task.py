from flask import Blueprint
from models import db

task_bp = Blueprint('task', __name__)

class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    status=db.Column(db.St)
    