from flask import Blueprint,redirect,url_for,render_template,request,Response,flash,session
from ..models import User,Task
from project2 import db
auth_bp=Blueprint("auth",__name__)

@auth_bp.route("/login",methods=["GET","POST"])
def login():
    if request.method=="POST":
        username=request.form.get("name").strip()
        password=request.form.get("userpassword")       
        user= User.query.filter_by(Name=username).first()
        if user :
            if user.Password==password:
                flash("Login Successfully executed","success")
                session["username"]=username
                return redirect(url_for("task.viewTask"))
            elif user.Password!=password:
                flash("Invalid password,try again!","danger")
                return redirect(url_for("auth.login"))
           
        else:
             flash("create an account!","wrong")
             return redirect(url_for("auth.signup"))
    return render_template("login.html")

@auth_bp.route("/signup",methods=["GET","POST"]) 
def signup():
    if request.method=="POST":
        username=request.form.get("name").strip()
        password=request.form.get("userconfirmpassword")
        if not username or not password:
            flash("Name and password are required.","danger")
            return redirect(url_for("auth.signup"))
        if User.query.filter_by(Name=username).first():
            flash("That username is already in use.","danger")
            return redirect(url_for("auth.signup"))

        user1=User(Name=username,Password=password)
        db.session.add(user1)

        db.session.commit()
        flash("Account created. Please log in.","success")
        return redirect(url_for("auth.login"))
    return render_template("signup.html", signup=True)

@auth_bp.route("/logout")
def logout():
    session.pop("username",None)
    return redirect(url_for("auth.login"))
