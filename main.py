from flask import Flask, render_template, request, redirect, url_for, session, flash
from flask_mysqldb import MySQL, MySQLdb
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import DataRequired, Email, Length
from werkzeug.security import generate_password_hash, check_password_hash
from controlador import insertar_usuario, obtener_usuarios, obtener_usuario_por_id, actualizar_usuario, eliminar_usuario
from models import bd
import MySQLdb.cursors

from form import loginForm, registroForm

app = Flask(__name__)
app.config['SECRET_KEY'] = '23Febreroo'
app.config['SESSION_COOKIE_SECURE'] = True
app.config['REMEMBER_COOKIE_HTTPSONLY'] = True
app.config['SESSION_PROTECTION'] = 'strong'



# Configuración de la base de datos MySQL
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = '2004'
app.config['MYSQL_DB'] = 'orco'


# Inicializar MySQL
mysql = MySQL(app)


@app.route("/")
def home():
    return render_template("login.html", )


@app.route("/panel")
def panel():
    return render_template("panel.html")



@app.route("/login-acce", methods=["GET", "POST"])
def login():
    form = loginForm()
    if form.validate_on_submit():
        usuario = form.usuario.data
        password = form.password.data
        cur = mysql.connection.cursor(MySQLdb.cursors.DictCursor)
        cur.execute("SELECT * FROM usuarios WHERE nombre = %s ", (usuario,))
        account = cur.fetchone()
        cur.close()
        if account and check_password_hash(account['password'], password):
            session['loggedin'] = True
            session['id'] = account['id']
            session["nombre"] = account['nombre']
            return redirect(url_for('listar_usuarios'))
        else:
            return render_template('login.html', msg="Usuario o Contraseña Incorrecta", form=form)
        
    return render_template("login.html", form=form)
# Rutas para usuarios

# Listar todos los usuarios
@app.route("/usuarios/")
def listar_usuarios():  
    usuarios = obtener_usuarios()
    return render_template("usuarios.html", usuarios=usuarios)

# Insertar un usuario nuevo
@app.route('/nuevo_usuario', methods=['GET', 'POST'])
def nuevo_usuario():
    if request.method == 'POST':
        nombre = request.form['nombre']
        apellido = request.form['apellido']
        carrera = request.form['carrera']
        correo = request.form['correo']
        password = request.form['password']
        estatus = request.form.getlist('estatus')

        exito = insertar_usuario(nombre, apellido, carrera, correo, password, estatus)

        if not exito:
            flash("El correo ya existe. Intenta con otro.", "danger")
            return render_template("nuevo_usuario.html")  # vuelve al formulario

        flash("Usuario agregado exitosamente.", "success")
        return redirect(url_for('listar_usuarios'))

    return render_template("nuevo_usuario.html")

# Actualizar un usuario
@app.route("/usuarios/editar/<int:id>/", methods=["GET", "POST"])
def editar_usuario(id):
    usuario = obtener_usuario_por_id(id)

    if request.method == "POST":
        nombre = request.form['nombre']
        apellido = request.form['apellido']
        carrera = request.form['carrera']
        password = request.form['password']
        estatus = request.form['estatus']

        # Reutilizar el correo ya guardado (posición 4 del tuple)
        correo = usuario[4]

        actualizar_usuario(nombre, apellido, carrera, correo, password, estatus, id)
        flash("Usuario actualizado exitosamente.", "success")
        return redirect(url_for('listar_usuarios'))

    return render_template("editar_usuario.html", usuario=usuario)

# Eliminar un usuario
@app.route("/usuarios/eliminar/<int:id>/")
def eliminar(id):
    eliminar_usuario(id)
    return redirect(url_for('listar_usuarios'))

if __name__ == "__main__":
    app.run(debug=True, port=4000)
