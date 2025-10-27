import sqlite3
from crear_bd import conectar_bd
def crear_tablas():
    try:
        con = conectar_bd()
        cursor = con.cursor()
        # Habilitar las restricciones de clave foránea
        cursor.execute('PRAGMA foreign_keys = ON')
        # Tabla Clientes        
        cursor.execute('''CREATE TABLE IF NOT EXISTS Clientes(
                dni_cif VARCHAR(9) PRIMARY KEY NOT NULL,
                nombre_cliente VARCHAR NOT NULL,
                tlf integer,
                email VARCHAR
                );''')
        # Tabla Empleados
        cursor.execute('''
                CREATE TABLE IF NOT EXISTS Empleados(
                DNI VARCHAR(9) PRIMARY KEY NOT NULL,
                nombre VARCHAR NOT NULL,
                puesto VARCHAR,
                email VARCHAR
                );''')
        # Tabla Proyectos
        cursor.execute('''
                CREATE TABLE IF NOT EXISTS Proyectos(
                id_proyecto INTEGER PRIMARY KEY AUTOINCREMENT,
                título_proyecto VARCHAR,
                descripción VARCHAR,
                fecha_inicio date,
                fecha_fin date,
                presupuesto float,
                id_cliente VARCHAR NOT NULL,
                id_jefe_proyecto VARCHAR NOT NULL,
                FOREIGN KEY(id_cliente) REFERENCES Clientes(dni_cif),
                FOREIGN KEY(id_jefe_proyecto) REFERENCES Empleados(DNI)
                );''')
        # Tabla Empleados_Proyectos
        cursor.execute('''
                CREATE TABLE IF NOT EXISTS empleados_proyecto(
                id_empleado VARCHAR(9) NOT NULL,
                id_proyecto INTEGER NOT NULL,
                PRIMARY KEY (id_empleado, id_proyecto),
                FOREIGN KEY(id_empleado) REFERENCES Empleados(DNI),
                FOREIGN KEY(id_proyecto) REFERENCES Proyectos(id_proyecto)
                );''')
        con.commit()
        con.close()
        print("Tablas creadas correctamente")
    except sqlite3.Error as e:
        print("Error al crear las tablas:", e)
        exit()


if __name__ == "__main__":
    crear_tablas()



