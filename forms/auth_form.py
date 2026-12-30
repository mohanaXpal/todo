from flask_wtf import FlaskForm
from wtforms import StringField,PasswordField,SubmitField
from wtforms.validators import DataRequired,length

class Login(FlaskForm):
    name=StringField("username",validators=[DataRequired(message="Username is required")])
    password=PasswordField("password",validators=[DataRequired(message="Password is required"),length(min=5,max=8)])