from flask import Blueprint,redirect,url_for,render_template,request,Response,flash,session
from project2.models import User,Task
from project2 import db
task_bp=Blueprint("task",__name__)


@task_bp.route("/tasks")
def viewTask():
    if "username" not in session:
        return redirect(url_for("auth.login"))
    tasks=Task.query.all()
    return render_template("task.html", tasks=tasks)

@task_bp.route("/tasks/add",methods=["POST"])
def add_task():
    if "username" not in session:
        return redirect(url_for("auth.login"))
    title=request.form.get("task","").strip()
    if title:
        task=Task(title=title,status="Pending")
        db.session.add(task)
        db.session.commit()
        flash("Task added.","success")
    else:
        flash("Task title is required.","danger")
    return redirect(url_for("task.viewTask"))


@task_bp.route("/tasks/<int:task_id>/toggle",methods=["POST"])
def toggle_task(task_id):
    if "username" not in session:
        return redirect(url_for("auth.login"))
    task=db.session.get(Task,task_id)
    if task :
        if task.status=="Pending":
            task.status="Working"
        elif task.status=="Working":
            task.status="Done"
        else:
            task.status="Pending"
        db.session.commit()
    return redirect(url_for("task.viewTask"))

        
@task_bp.route("/tasks/<int:task_id>/delete",methods=["POST"])
def delete_task(task_id):
    if "username" not in session:
        return redirect(url_for("auth.login"))
    task=db.session.get(Task,task_id)
    if task:
        db.session.delete(task)
        db.session.commit()
    return redirect(url_for("task.viewTask"))

@task_bp.route("/tasks/clear",methods=["POST"])
def clear_tasks():
    if "username" not in session:
        return redirect(url_for("auth.login"))
    Task.query.delete()
    db.session.commit()
    return redirect(url_for("task.add_task"))