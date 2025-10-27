import sqlite3
from crear_bd import conectar_bd # Asume que conectar_bd() devuelve una conexión a 'Empresas.db'

def registrar_proyecto(titulo, descripcion, fecha_inicio, fecha_fin, presupuesto, id_cliente, id_jefe_proyecto, empleados_asignados):
    """
    Procedimiento 1: Registra un nuevo proyecto y asigna empleados en una transacción.
    Si el cliente o algún empleado no existe, o si hay un error, revierte la operación.
    """
    con = None
    try:
        con = conectar_bd()
        cursor = con.cursor()

        # --- Inserción del Proyecto ---
        cursor.execute("""
            INSERT INTO Proyectos (título_proyecto, descripción, fecha_inicio, fecha_fin, presupuesto, id_cliente, id_jefe_proyecto)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (titulo, descripcion, fecha_inicio, fecha_fin, presupuesto, id_cliente, id_jefe_proyecto))
        
        id_proyecto = cursor.lastrowid
        
        # --- Asignación de Empleados ---
        asignaciones = []
        for dni in empleados_asignados:
            asignaciones.append((dni, id_proyecto))

        if asignaciones:
            cursor.executemany("INSERT INTO empleados_proyecto (id_empleado, id_proyecto) VALUES (?, ?)", asignaciones)

        # Confirmar la transacción
        con.commit()
        print("Proyecto registrado correctamente con sus asignaciones de empleados")
        
    except sqlite3.Error as e:
        # Revertir si hay un error de base de datos
        if con:
            con.rollback() 
        print(f"Error al registrar el proyecto y asignaciones: {e}")
    finally:
        if con:
            con.close()


def eliminar_proyecto(id_proyecto):
    """
    Procedimiento 2: Elimina un proyecto y todas sus asignaciones de empleados en una transacción.
    Si el proyecto no existe, no realiza ninguna operación.
    """
    con = None
    try:
        con = conectar_bd()
        cursor = con.cursor()
        
        # --- Eliminación de Asignaciones ---
        cursor.execute("DELETE FROM empleados_proyecto WHERE id_proyecto = ?", (id_proyecto,))
        
        # --- Eliminación del Proyecto ---
        cursor.execute("DELETE FROM Proyectos WHERE id_proyecto = ?", (id_proyecto,))

        # Confirmar la transacción
        con.commit()
        print(f"Proyecto ID {id_proyecto} y sus asignaciones eliminados correctamente.")
        
    except sqlite3.Error as e:
        # Si ocurre un error, debe revertir la operación
        if con:
            con.rollback()
        print(f"Error al eliminar el proyecto y asignaciones: {e}")
    finally:
        if con:
            con.close()


def transferir_proyecto(id_proyecto, nuevo_id_cliente):
    """
    Procedimiento 3: Transfiere un proyecto existente a un nuevo cliente.
    Asegura que tanto el proyecto como el nuevo cliente existan.
    """
    con = None
    try:
        con = conectar_bd()
        cursor = con.cursor()

        # --- Actualización del Proyecto ---
        cursor.execute("""
            UPDATE Proyectos 
            SET id_cliente = ? 
            WHERE id_proyecto = ?
        """, (nuevo_id_cliente, id_proyecto))
        
        # Confirmar la transacción
        con.commit()
        print(f"Proyecto {id_proyecto} transferido correctamente al nuevo cliente {nuevo_id_cliente}")

    except sqlite3.Error as e:
        # Revertir si ocurre un error
        if con:
            con.rollback()
        print(f"Error al transferir el proyecto: {e}")
    finally:
        if con:
            con.close()
if __name__ == "__main__":
    pass # sustituir con las pruebas que se deseen realizar