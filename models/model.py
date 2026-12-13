from project2 import db

class User(db.Model):
    __tablename__="users"
    ID=db.Column(db.Integer,primary_key=True)
    Name=db.Column(db.String(50),unique=True,nullable=False)
    Password=db.Column(db.String(50),unique=True,nullable=False)
    tasks=db.relationship("Task", backref="author", lazy=True, cascade="all, delete-orphan")
    


class Task(db.Model):
    __tablename__="tasks"
    task_id=db.Column(db.Integer,primary_key=True)
    title=db.Column(db.String(50),unique=True,nullable=False)
    is_completd=db.Column(db.Boolean,nullable=False,default="Pending")
    user_id=db.Column(db.Integer,db.ForeignKey("users.ID"))