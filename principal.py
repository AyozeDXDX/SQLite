import os
import sqlite3
import sys

from crear_bd import conectar_bd
from crear_tablas import crear_tablas
from insertar_registros import insertar_registros


from transacciones import registrar_proyecto, eliminar_proyecto, transferir_proyecto 
from consultas import (
    actualizar_cliente, 
    actualizar_puesto_empleado, 
    modificar_presupuesto_proyecto,
    consultar_proyectos_cliente,
    consultar_empleados_proyecto,
    consultar_proyectos_empleado,
    eliminar_empleado_de_proyecto
)

DB_NAME = 'Empresas.db'

def inicializar_bd():
    """Asegura que la BD, tablas y registros iniciales existan."""
    print("--- Verificando estado de la Base de Datos... ---")
    if not os.path.exists(DB_NAME):
        print(f"La base de datos '{DB_NAME}' no existe. Se creará automáticamente.")
        
        # 1. Crear BD
        conectar_bd() 
        print("-> BD conectada correctamente.")
        
        # 2. Crear Tablas
        crear_tablas() 
        
        # 3. Insertar Registros
        insertar_registros()
        print("-> Registros iniciales insertados.")
    else:
        print(f"La base de datos '{DB_NAME}' ya existe y está lista.")


def resetear_bd_completo():
    """Elimina la BD y la recrea con datos iniciales."""
    print("\n--- INICIANDO RESET COMPLETO ---")
    if os.path.exists(DB_NAME):
        os.remove(DB_NAME)
        print(f"Base de datos {DB_NAME} eliminada.")
    else:
        print(f"Base de datos {DB_NAME} no encontrada.")
    
    inicializar_bd()
    print("RESET COMPLETO FINALIZADO.")


# --- Menú para las transacciones ---

def menu_transacciones():
    """Menú para interactuar con las funciones transaccionales."""
    while True:
        print("\n--- TRANSACCIONES ---")
        print("1. Registrar Nuevo Proyecto (registrar_proyecto)")
        print("2. Eliminar Proyecto (eliminar_proyecto)")
        print("3. Transferir Proyecto (transferir_proyecto)")
        print("4. Volver al Menú Principal")
        
        opcion = input("Selecciona una opción: ")
        
        if opcion == '1':
            print("\n[ Registrar Proyecto ]")
            try:
                titulo = input("Título: ")
                descripcion = input("Descripción: ")
                fecha_inicio = input("Fecha de inicio (YYYY-MM-DD): ")
                fecha_fin = input("Fecha de fin (YYYY-MM-DD): ")
                presupuesto = float(input("Presupuesto: "))
                id_cliente = input("DNI/CIF del Cliente: ")
                id_jefe_proyecto = input("DNI del Jefe de Proyecto: ")
                
                # Prepara la lista de empleados
                empleados_str = input("DNI de Empleados asignados (separados por coma): ")
                empleados_asignados = []
                for dni in empleados_str.split(','):
                    dni_limpio = dni.strip()
                    if dni_limpio:
                        empleados_asignados.append(dni_limpio)
                
                registrar_proyecto(titulo, descripcion, fecha_inicio, fecha_fin, presupuesto, id_cliente, id_jefe_proyecto, empleados_asignados)
            except ValueError:
                print("Error: Asegúrate de que el presupuesto es un número y las fechas tienen formato YYYY-MM-DD.")

        elif opcion == '2':
            print("\n[ Eliminar Proyecto ]")
            try:
                id_proyecto = int(input("ID del Proyecto a eliminar: "))
                eliminar_proyecto(id_proyecto)
            except ValueError:
                print("Error: El ID del proyecto debe ser un número entero.")

        elif opcion == '3':
            print("\n[ Transferir Proyecto ]")
            try:
                id_proyecto = int(input("ID del Proyecto a transferir: "))
                nuevo_id_cliente = input("Nuevo DNI/CIF del Cliente: ")
                transferir_proyecto(id_proyecto, nuevo_id_cliente)
            except ValueError:
                print("Error: El ID del proyecto debe ser un número entero.")

        elif opcion == '4':
            break
        else:
            print("Opción no válida. Inténtalo de nuevo.")


def menu_consultas():
    """Menú para interactuar con las funciones de consultas y modificaciones."""
    while True:
        print("\n--- CONSULTAS Y MODIFICACIONES ---")
        print("a) Actualizar información de Cliente")
        print("b) Actualizar Puesto de Empleado")
        print("c) Modificar Presupuesto de Proyecto")
        print("d) Consultar Proyectos de Cliente")
        print("e) Consultar Empleados asignados a Proyecto")
        print("f) Consultar Proyectos de Empleado")
        print("g) Eliminar Empleado de Proyecto")
        print("z) Volver al Menú Principal")
        
        opcion = input("Selecciona una letra (a-g) o 'z': ").lower()
        
        if opcion == 'a':
            print("\n[ Actualizar Cliente ]")
            dni_cif = input("DNI/CIF del cliente a modificar: ")
            print("Deje el campo vacío para no modificarlo.")
            
            nombre_input = input("Nuevo Nombre: ")
            nombre = None
            if nombre_input != "":
                nombre = nombre_input
            
            tlf_input = input("Nuevo Teléfono: ")
            tlf = None
            if tlf_input != "":
                tlf = tlf_input
            
            email_input = input("Nuevo Email: ")
            email = None
            if email_input != "":
                email = email_input
            
            actualizar_cliente(dni_cif, nombre, tlf, email)

        elif opcion == 'b':
            print("\n[ Actualizar Puesto de Empleado ]")
            dni = input("DNI del empleado: ")
            puesto = input("Nuevo Puesto: ")
            actualizar_puesto_empleado(dni, puesto)

        elif opcion == 'c':
            print("\n[ Modificar Presupuesto ]")
            try:
                id_proyecto = int(input("ID del Proyecto: "))
                presupuesto = float(input("Nuevo Presupuesto: "))
                modificar_presupuesto_proyecto(id_proyecto, presupuesto)
            except ValueError:
                print("Error: El ID debe ser entero y el presupuesto debe ser un número.")

        elif opcion == 'd':
            print("\n[ Consultar Proyectos de Cliente ]")
            dni_cif = input("DNI/CIF del Cliente: ")
            consultar_proyectos_cliente(dni_cif)

        elif opcion == 'e':
            print("\n[ Consultar Empleados por Proyecto ]")
            try:
                id_proyecto = int(input("ID del Proyecto: "))
                consultar_empleados_proyecto(id_proyecto)
            except ValueError:
                print("Error: El ID del proyecto debe ser un número entero.")

        elif opcion == 'f':
            print("\n[ Consultar Proyectos de Empleado ]")
            dni = input("DNI del Empleado: ")
            consultar_proyectos_empleado(dni)

        elif opcion == 'g':
            print("\n[ Eliminar Empleado de Proyecto ]")
            id_empleado = input("DNI del Empleado a desvincular: ")
            try:
                id_proyecto = int(input("ID del Proyecto: "))
                eliminar_empleado_de_proyecto(id_empleado, id_proyecto)
            except ValueError:
                print("Error: El ID del proyecto debe ser un número entero.")

        elif opcion == 'z':
            break
        else:
            print("Opción no válida. Inténtalo de nuevo.")

def menu_principal():
    """Función principal que inicia el programa y el menú."""
    
    # Inicialización de la BD al iniciar el programa
    inicializar_bd()
    
    while True:
        print("\n=======================================================")
        print("      SISTEMA DE GESTIÓN DE EMPRESAS Y PROYECTOS")
        print("=======================================================")
        print("1. Menú de Consultas y Modificaciones")
        print("2. Menú de Transacciones")
        print("3. RESETEAR BD (Elimina la BD y la crea de nuevo)")
        print("4. Salir")
        print("-------------------------------------------------------")
        
        opcion = input("Selecciona una opción: ")
        
        if opcion == '1':
            menu_consultas()
        elif opcion == '2':
            menu_transacciones()
        elif opcion == '3':
            resetear_bd_completo()
        elif opcion == '4':
            print("Saliendo del programa. ¡Hasta pronto!")
            break
        else:
            print("Opción no válida. Por favor, selecciona un número del 1 al 4.")

if __name__ == "__main__":
    menu_principal()