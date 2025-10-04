from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, PasswordField
from wtforms.validators import DataRequired, Email, Length



class loginForm(FlaskForm):
    usuario  = StringField('usuario', validators=
        [DataRequired(), Length(min=2, max=20)])
    
    password = PasswordField('password', validators=[DataRequired()])

    submit = SubmitField('Iniciar Sesión')

class registroForm(FlaskForm):
    name = StringField('usuario', validators=
        [DataRequired(), Length(min=2, max=20)])
    
    email = StringField('email', validators=[DataRequired(), Email()])

    password = PasswordField('password', validators=[DataRequired()])

    submit = SubmitField('Registrarse')


    
