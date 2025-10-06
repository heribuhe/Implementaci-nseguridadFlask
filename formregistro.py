from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, SelectField
from wtforms.validators import DataRequired, Email

class registroForm(FlaskForm):
    name = StringField('Nombre', validators=[DataRequired(message="El nombre es obligatorio.")])
    apellido = StringField('Apellido', validators=[DataRequired(message="El apellido es obligatorio.")])
    carrera = StringField('Carrera', validators=[DataRequired(message="La carrera es obligatoria.")])
    email = StringField('Correo', validators=[DataRequired(), Email(message="Correo inválido.")])
    password = PasswordField('Contraseña', validators=[DataRequired(message="La contraseña es obligatoria.")])
    estatus = SelectField(
        'Estatus',
        choices=[('vendedor', 'vendedor'), ('alumno', 'alumno')],
        validators=[DataRequired(message="El estatus es obligatorio.")],
    )
    submit = SubmitField('Registrar')