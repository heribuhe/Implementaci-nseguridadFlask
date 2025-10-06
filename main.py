from flask import Flask, render_template, redirect, url_for, flash, session
from flask_wtf.csrf import CSRFProtect
from flask_mysqldb import MySQL
from werkzeug.security import check_password_hash
from forms import loginForm  # Importas tu clase del formulario
import MySQLdb.cursors
from flask import request
from werkzeug.security import generate_password_hash, check_password_hash
from controlador import insertar_usuario, obtener_usuarios, obtener_usuario_por_id, actualizar_usuario, eliminar_usuario
from models import bd

from forms import loginForm
from formregistro import registroForm

app = Flask(__name__)



csrf = CSRFProtect(app)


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
    form = loginForm()
    return render_template("login.html", form=form)


@app.route("/panel")
def panel():
    return render_template("panel.html")






@app.route("/login-acce", methods=["GET", "POST"])
def login():
    form = loginForm()
    msg = None  # Mensaje opcional

    if form.validate_on_submit(): 
        usuario = form.usuario.data
        password = form.password.data

        cur = mysql.connection.cursor(MySQLdb.cursors.DictCursor)
        cur.execute("SELECT * FROM usuarios WHERE nombre = %s", (usuario,))
        account = cur.fetchone()
        cur.close()

        if account and check_password_hash(account['password'], password):
            session['loggedin'] = True
            session['id'] = account['id']
            session["nombre"] = account['nombre']
            return redirect(url_for('listar_usuarios'))
        else:
            msg = 'Usuario o contraseña incorrectos'
    return render_template("login.html", form=form, msg=msg)


@app.route('/nuevo_usuario1', methods=['GET', 'POST'])
def nuevo_usuario1():
    formre = registroForm()
    return render_template('registro.html', formre=formre)



@app.route('/registro', methods=['GET', 'POST'])
def registro():
    formre = registroForm()
    msg = None
    if formre.validate_on_submit():
        name = formre.name.data
        password = formre.password.data
        correo = formre.email.data

        # Validar que el correo no esté duplicado en la base de datos
        cursor = mysql.connection.cursor(MySQLdb.cursors.DictCursor)
        cursor.execute('SELECT * FROM usuarios WHERE correo = %s', (correo,))
        correo_existente = cursor.fetchone()
        if correo_existente:
            flash('El correo ya está registrado', 'danger')
            return render_template('registro.html', formre=formre, msg=msg)
        apellido = formre.apellido.data
        carrera = formre.carrera.data
        estado = formre.estatus.data

        password_hash = generate_password_hash(password)

        cursor = mysql.connection.cursor(MySQLdb.cursors.DictCursor)
        cursor.execute('SELECT * FROM usuarios WHERE nombre = %s', (name,))
        existing = cursor.fetchone()

        if existing: 
            flash('El usuario ya existe', 'danger')
        else:
            cursor.execute('INSERT INTO usuarios (nombre, apellido, carrera, correo, password, estatus) VALUES (%s, %s, %s, %s, %s, %s)',
                           (name, apellido, carrera, correo, password_hash, estado))
            mysql.connection.commit()
            flash('Usuario registrado correctamente', 'success')
            return redirect(url_for('registro'))

    return render_template('registro.html', formre=formre, msg=msg)
        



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
