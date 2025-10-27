import sqlite3
from crear_bd import conectar_bd # Asume que conectar_bd() devuelve una conexión a 'Empresas.db'

# Se elimina la clase DataValidationError

def registrar_proyecto(titulo, descripcion, fecha_inicio, fecha_fin, presupuesto, id_cliente, id_jefe_proyecto, empleados_asignados):
    """
    Procedimiento 1: Registra un nuevo proyecto y asigna empleados en una transacción.
    Si el cliente o algún empleado no existe, o si hay un error, revierte la operación.
    """
    con = None
    try:
        con = conectar_bd()
        cursor = con.cursor()

        # 1. Validar existencia de Cliente
        cursor.execute("SELECT 1 FROM Clientes WHERE dni_cif = ?", (id_cliente,))
        if cursor.fetchone() is None:
            # En lugar de lanzar una excepción, imprimimos el error y retornamos,
            # lo que evitará el COMMIT y hará que el 'finally' cierre la conexión.
            print(f"Error: El cliente con DNI/CIF '{id_cliente}' no existe.")
            return # Evita continuar con las inserciones

        # 2. Validar existencia del Jefe de Proyecto
        cursor.execute("SELECT 1 FROM Empleados WHERE DNI = ?", (id_jefe_proyecto,))
        if cursor.fetchone() is None:
            print(f"Error: El jefe de proyecto con DNI '{id_jefe_proyecto}' no existe.")
            return

        # 3. Validar existencia de todos los Empleados Asignados
        for dni_empleado in empleados_asignados:
            cursor.execute("SELECT 1 FROM Empleados WHERE DNI = ?", (dni_empleado,))
            if cursor.fetchone() is None:
                print(f"Error: El empleado con DNI '{dni_empleado}' no existe para la asignación.")
                return # Si un empleado falla, se detiene y no se hace nada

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

        # 1. Verificar si el proyecto existe
        cursor.execute("SELECT 1 FROM Proyectos WHERE id_proyecto = ?", (id_proyecto,))
        if cursor.fetchone() is None:
            # Si el proyecto no existe, simplemente mostramos el error y terminamos
            print(f"Error: El proyecto con ID '{id_proyecto}' no existe.")
            return
        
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
        
        # 1. Verificar si el proyecto existe
        cursor.execute("SELECT 1 FROM Proyectos WHERE id_proyecto = ?", (id_proyecto,))
        if cursor.fetchone() is None:
            print(f"Error: El proyecto con ID '{id_proyecto}' no existe.")
            return

        # 2. Verificar si el nuevo cliente existe
        cursor.execute("SELECT 1 FROM Clientes WHERE dni_cif = ?", (nuevo_id_cliente,))
        if cursor.fetchone() is None:
            print(f"Error: El nuevo cliente con DNI/CIF '{nuevo_id_cliente}' no existe.")
            return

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