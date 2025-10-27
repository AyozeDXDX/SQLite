import sqlite3
from crear_bd import conectar_bd # Asume que conectar_bd() devuelve una conexión a 'Empresas.db'

# a) Actualizar información de un cliente
def actualizar_cliente(dni_cif, nuevo_nombre=None, nuevo_tlf=None, nuevo_email=None):
    """
    Modifica el nombre, teléfono o email de un cliente específico, utilizando su DNI/CIF.
    """
    con = None
    try:
        con = conectar_bd()
        cursor = con.cursor()
        
        # Construcción de la consulta de forma segura
        campos_a_actualizar = []
        valores = []

        if nuevo_nombre is not None:
            campos_a_actualizar.append("nombre_cliente = ?")
            valores.append(nuevo_nombre)
        
        if nuevo_tlf is not None:
            campos_a_actualizar.append("tlf = ?")
            valores.append(nuevo_tlf)
            
        if nuevo_email is not None:
            campos_a_actualizar.append("email = ?")
            valores.append(nuevo_email)

        if not campos_a_actualizar:
            print(f"Advertencia: No se proporcionó ningún campo para actualizar del cliente {dni_cif}.")
            return
            
        valores.append(dni_cif)

        consulta_sql = f"UPDATE Clientes SET {', '.join(campos_a_actualizar)} WHERE dni_cif = ?"
        
        cursor.execute(consulta_sql, valores)
        
        con.commit() # Confirmar la modificación
        
        if cursor.rowcount > 0:
            print(f"Cliente con DNI/CIF {dni_cif} actualizado correctamente. Filas afectadas: {cursor.rowcount}")
        else:
            print(f"Advertencia: No se encontró ningún cliente con DNI/CIF {dni_cif} para actualizar.")

    except sqlite3.Error as e:
        print(f"Error al actualizar el cliente: {e}") # Gestión de errores
        if con:
            con.rollback()
    finally:
        if con:
            con.close()


# b) Actualizar información de un empleado
def actualizar_puesto_empleado(dni, nuevo_puesto):
    """
    Modifica el puesto de un empleado, buscando por su DNI.
    """
    con = None
    try:
        con = conectar_bd()
        cursor = con.cursor()
        
        cursor.execute("UPDATE Empleados SET puesto = ? WHERE DNI = ?", (nuevo_puesto, dni))
        
        con.commit() # Confirmar la modificación
        
        if cursor.rowcount > 0:
            print(f"Puesto del empleado con DNI {dni} actualizado a '{nuevo_puesto}'. Filas afectadas: {cursor.rowcount}")
        else:
            print(f"Advertencia: No se encontró ningún empleado con DNI {dni} para actualizar.")

    except sqlite3.Error as e:
        print(f"Error al actualizar el puesto del empleado: {e}") # Gestión de errores
        if con:
            con.rollback()
    finally:
        if con:
            con.close()


# c) Modificar el presupuesto de un proyecto
def modificar_presupuesto_proyecto(id_proyecto, nuevo_presupuesto):
    """
    Actualiza el presupuesto de un proyecto, utilizando su ID.
    """
    con = None
    try:
        con = conectar_bd()
        cursor = con.cursor()
        
        cursor.execute("UPDATE Proyectos SET presupuesto = ? WHERE id_proyecto = ?", (nuevo_presupuesto, id_proyecto))
        
        con.commit() # Confirmar la modificación
        
        if cursor.rowcount > 0:
            print(f"Presupuesto del proyecto ID {id_proyecto} modificado a {nuevo_presupuesto}. Filas afectadas: {cursor.rowcount}")
        else:
            print(f"Advertencia: No se encontró ningún proyecto con ID {id_proyecto} para actualizar.")

    except sqlite3.Error as e:
        print(f"Error al modificar el presupuesto del proyecto: {e}") # Gestión de errores
        if con:
            con.rollback()
    finally:
        if con:
            con.close()


# d) Consultar proyectos de un cliente específico
def consultar_proyectos_cliente(dni_cif):
    """
    Muestra todos los proyectos que ha solicitado un cliente dado su DNI/CIF.
    """
    con = None
    try:
        con = conectar_bd()
        cursor = con.cursor()
        
        cursor.execute("""
            SELECT 
                título_proyecto, 
                descripción, 
                presupuesto 
            FROM Proyectos 
            WHERE id_cliente = ?
        """, (dni_cif,))
        
        proyectos = cursor.fetchall()
        
        if proyectos:
            print(f"\n--- Proyectos del Cliente {dni_cif} ---")
            for titulo, descripcion, presupuesto in proyectos:
                print(f"Título: {titulo}")
                print(f"  Descripción: {descripcion}")
                print(f"  Presupuesto: {presupuesto}€")
        else:
            print(f"El cliente con DNI/CIF {dni_cif} no tiene proyectos registrados.")

    except sqlite3.Error as e:
        print(f"Error al consultar proyectos del cliente: {e}") # Gestión de errores
    finally:
        if con:
            con.close()


# e) Consultar empleados asignados a un proyecto
def consultar_empleados_proyecto(id_proyecto):
    """
    Muestra todos los empleados asignados a un proyecto dado su ID.
    """
    con = None
    try:
        con = conectar_bd()
        cursor = con.cursor()
        
        cursor.execute("""
            SELECT 
                E.DNI, 
                E.nombre, 
                E.puesto
            FROM Empleados E
            JOIN empleados_proyecto EP ON E.DNI = EP.id_empleado
            WHERE EP.id_proyecto = ?
        """, (id_proyecto,))
        
        empleados = cursor.fetchall()
        
        if empleados:
            print(f"\n--- Empleados asignados al Proyecto ID {id_proyecto} ---")
            for dni, nombre, puesto in empleados:
                print(f"DNI: {dni} | Nombre: {nombre} | Puesto: {puesto}")
        else:
            print(f"El proyecto ID {id_proyecto} no tiene empleados asignados.")

    except sqlite3.Error as e:
        print(f"Error al consultar empleados del proyecto: {e}") # Gestión de errores
    finally:
        if con:
            con.close()


# f) Consultar todos los proyectos en los que ha trabajado un empleado
def consultar_proyectos_empleado(dni):
    """
    Devuelve todos los proyectos en los que ha participado un empleado dado su DNI.
    """
    con = None
    try:
        con = conectar_bd()
        cursor = con.cursor()
        
        cursor.execute("""
            SELECT 
                P.id_proyecto, 
                P.título_proyecto, 
                P.descripción
            FROM Proyectos P
            JOIN empleados_proyecto EP ON P.id_proyecto = EP.id_proyecto
            WHERE EP.id_empleado = ?
        """, (dni,))
        
        proyectos = cursor.fetchall()
        
        if proyectos:
            print(f"\n--- Proyectos del Empleado {dni} ---")
            for id_p, titulo, descripcion in proyectos:
                print(f"ID: {id_p} | Título: {titulo}")
                print(f"  Descripción: {descripcion}")
        else:
            print(f"El empleado con DNI {dni} no ha participado en proyectos.")

    except sqlite3.Error as e:
        print(f"Error al consultar proyectos del empleado: {e}") # Gestión de errores
    finally:
        if con:
            con.close()


# g) Eliminar un empleado de un proyecto
def eliminar_empleado_de_proyecto(id_empleado, id_proyecto):
    """
    Elimina la relación entre un empleado y un proyecto específico (sin eliminar al empleado).
    """
    con = None
    try:
        con = conectar_bd()
        cursor = con.cursor()
        
        cursor.execute("DELETE FROM empleados_proyecto WHERE id_empleado = ? AND id_proyecto = ?", 
                       (id_empleado, id_proyecto))
        
        con.commit() # Confirmar la modificación
        
        if cursor.rowcount > 0:
            print(f"Empleado {id_empleado} eliminado del proyecto {id_proyecto} correctamente. Filas eliminadas: {cursor.rowcount}")
        else:
            print(f"Advertencia: La relación entre el empleado {id_empleado} y el proyecto {id_proyecto} no existía.")

    except sqlite3.Error as e:
        print(f"Error al eliminar empleado de proyecto: {e}") # Gestión de errores
        if con:
            con.rollback()
    finally:
        if con:
            con.close()
if __name__ == "__main__":
    pass # sustituir con las pruebas que se deseen realizar