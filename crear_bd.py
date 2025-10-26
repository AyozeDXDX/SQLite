import sqlite3
def conectar_bd():
    try:
        con = sqlite3.connect('Empresas.db')
        return con
    except sqlite3.Error as e:
        print("Error al conectar a la base de datos:", e)
        exit()
