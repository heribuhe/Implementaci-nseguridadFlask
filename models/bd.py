import pymysql

def obtener_conexion():
    return pymysql.connect(
        host='localhost',
        user='root', 
        password='2004', 
        db='orco',
        autocommit=True
        )