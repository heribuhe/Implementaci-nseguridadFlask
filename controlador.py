from models.bd import obtener_conexion

def insertar_usuario(nombre, apellido, carrera, correo, password, estatus):
    conexion = obtener_conexion()
    with conexion.cursor() as cursor:
        # Validar si ya existe el correo
        cursor.execute("SELECT id FROM usuarios WHERE correo = %s", (correo,))
        existe = cursor.fetchone()
        if existe:
            conexion.close()
            return False  # El correo ya existe
        
        cursor.execute(
            "INSERT INTO usuarios(nombre, apellido, carrera, correo, password, estatus) "
            "VALUES (%s, %s, %s, %s, %s, %s)",
            (nombre, apellido, carrera, correo, password, estatus),
        )
    conexion.commit()
    conexion.close()
    return True

def obtener_usuarios():
    conexion = obtener_conexion()
    with conexion.cursor() as cursor:
        cursor.execute("SELECT id, nombre, apellido, carrera, correo, estatus FROM usuarios")
        usuarios = cursor.fetchall()
    conexion.close()
    return usuarios

def eliminar_usuario(id):
    conexion = obtener_conexion()
    with conexion.cursor() as cursor:
        cursor.execute("DELETE FROM usuarios WHERE id = %s", (id,))
    conexion.commit()
    conexion.close()

def obtener_usuario_por_id(id):
    conexion = obtener_conexion()
    with conexion.cursor() as cursor:
        cursor.execute(
            "SELECT id, nombre, apellido, carrera, correo, estatus FROM usuarios WHERE id = %s",
            (id,)
        )
        usuario = cursor.fetchone()
    conexion.close()
    return usuario

def actualizar_usuario(nombre, apellido, carrera, correo, password, estatus, id):
    conexion = obtener_conexion()
    with conexion.cursor() as cursor:
        cursor.execute(
            "UPDATE usuarios SET nombre=%s, apellido=%s, carrera=%s, correo=%s, password=%s, estatus=%s "
            "WHERE id=%s",
            (nombre, apellido, carrera, correo, password, estatus, id)
        )
    conexion.commit()
    conexion.close()