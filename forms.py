from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import DataRequired, Email, Length

class loginForm(FlaskForm):
    usuario = StringField('Usuario', validators=[DataRequired(message="El usuario es obligatorio."), Length(min=4, max=25, message="El usuario debe tener entre 4 y 25 caracteres.")])
    password = PasswordField('Contraseña', validators=[DataRequired(message="La contraseña es obligatoria.")])
    submit = SubmitField('Ingresar')





    
