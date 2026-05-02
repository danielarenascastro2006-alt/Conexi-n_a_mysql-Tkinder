import mysql.connector 
def conexion() :
    conexion = mysql.connector.connect(
        host = "localhost", 
        database ="tienda", 
        user="root", 
        password="")
    
    if conexion.is_connected():
        print("Hay conxion..")
    else:
        print("No hay conexion..")
    
    return conexion
    
#hacer_conexion
def hacer_consultas(dato_conex):
    puntero = dato_conex.cursor()
    puntero.execute("SELECT * FROM cliente")
    resultado = puntero.fetchall()
    print(resultado)
    return resultado
    
    
    # 🔥 INSERT
def insertar_cliente( nombre, apellido, email, historial):
        con = conexion()
        cursor = con.cursor()

        query = "INSERT INTO cliente (Nombre, Apellido, Email, Historial) VALUES (%s, %s, %s, %s)"
        valores = (nombre, apellido, email, historial)

        cursor.execute(query, valores)
        con.commit()

        cursor.close()
        con.close()


# 🔥 SELECT
def obtener_clientes():
    con = conexion()
    cursor = con.cursor()

    cursor.execute("SELECT * FROM cliente")
    datos = cursor.fetchall()

    cursor.close()
    con.close()

    return datos


# 🔥 DELETE
def eliminar_cliente(id):
    con = conexion()
    cursor = con.cursor()

    query = "DELETE FROM cliente WHERE id = %s"
    cursor.execute(query, (id,))
    con.commit()

    cursor.close()
    con.close()


# 🔥 UPDATE
def actualizar_cliente(id, nombre, apellido, email, historial):
    con = conexion()
    cursor = con.cursor()

    query = "UPDATE cliente SET Nombre=%s, Apellido=%s, Email=%s, Historial=%s WHERE Id=%s"
    valores = (id, nombre, apellido, email, historial)

    cursor.execute(query, valores)
    con.commit()

    cursor.close()
    con.close()

""" 
con = conexion()

if con:
    hacer_consultas(con)
    con.close()
    print("Conexion cerrada")
"""
