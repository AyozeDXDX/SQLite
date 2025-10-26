import sqlite3
from crear_bd import conectar_bd

def insertar_registros():
    try:
        con = conectar_bd()
        cursor = con.cursor()

        # --- CLIENTES ---
        clientes = [
            ("11111111A", "TechCorp S.L.", 912345678, "contacto@techcorp.com"),
            ("22222222B", "InnovaSoft", 934567890, "info@innovasoft.com"),
            ("33333333C", "DataFlow", 956123456, "hola@dataflow.com"),
            ("44444444D", "AI Solutions", 978654321, "soporte@aisolutions.com"),
            ("55555555E", "NextGen Apps", 967458123, "ventas@nextgenapps.com"),
            ("66666666F", "CyberNet", 945678123, "contacto@cybernet.com"),
            ("77777777G", "Cloudify", 965874123, "info@cloudify.com"),
            ("88888888H", "DigitalWare", 954321987, "soporte@digitalware.com"),
            ("99999999I", "SmartTech", 978321456, "ventas@smarttech.com"),
            ("00000000J", "VisionSoft", 932145678, "contacto@visionsoft.com")
        ]
        cursor.executemany("INSERT INTO Clientes VALUES (?, ?, ?, ?)", clientes)

        # --- EMPLEADOS ---
        empleados = [
            ("12345678A", "Laura García", "Desarrolladora", "laura@empresa.com"),
            ("22345678B", "Carlos Pérez", "Diseñador UX", "carlos@empresa.com"),
            ("32345678C", "Ana Torres", "Analista", "ana@empresa.com"),
            ("42345678D", "Miguel López", "Jefe de proyecto", "miguel@empresa.com"),
            ("52345678E", "Lucía Fernández", "QA Tester", "lucia@empresa.com"),
            ("62345678F", "Sergio Gómez", "Backend Dev", "sergio@empresa.com"),
            ("72345678G", "María Ruiz", "Frontend Dev", "maria@empresa.com"),
            ("82345678H", "Raúl Castro", "Administrador BD", "raul@empresa.com"),
            ("92345678I", "Sofía Jiménez", "DevOps", "sofia@empresa.com"),
            ("10345678J", "David Moreno", "Soporte técnico", "david@empresa.com")
        ]
        cursor.executemany("INSERT INTO Empleados VALUES (?, ?, ?, ?)", empleados)

        # --- PROYECTOS ---
        proyectos = [
            ("App móvil de reservas", "Desarrollo de app para reservas de restaurantes", "2024-01-10", "2024-05-30", 12000, "11111111A", "42345678D"),
            ("Sistema de inventario", "Aplicación de control de stock", "2024-02-01", "2024-07-15", 18000, "22222222B", "42345678D"),
            ("Web corporativa", "Sitio web institucional", "2024-03-05", "2024-04-30", 8000, "33333333C", "42345678D"),
            ("API de pagos", "Integración de pagos online", "2024-01-20", "2024-06-10", 20000, "44444444D", "42345678D"),
            ("CRM interno", "Sistema CRM para gestión de clientes", "2024-03-15", "2024-08-01", 25000, "55555555E", "42345678D"),
            ("Dashboard analítico", "Visualización de KPIs", "2024-04-10", "2024-09-01", 15000, "66666666F", "42345678D"),
            ("Chatbot IA", "Asistente virtual con IA", "2024-05-05", "2024-10-01", 30000, "77777777G", "42345678D"),
            ("Sistema de tickets", "Gestión de incidencias", "2024-06-01", "2024-11-20", 22000, "88888888H", "42345678D"),
            ("Plataforma e-learning", "Portal de formación online", "2024-07-15", "2025-01-15", 35000, "99999999I", "42345678D"),
            ("App de salud", "Aplicación de seguimiento médico", "2024-09-01", "2025-02-28", 27000, "00000000J", "42345678D")
        ]
        cursor.executemany("""
            INSERT INTO Proyectos (título_proyecto, descripción, fecha_inicio, fecha_fin, presupuesto, id_cliente, id_jefe_proyecto)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, proyectos)

        # --- EMPLEADOS_PROYECTOS (relación M:N) ---
        empleados_proyectos = [
            ("12345678A", 1), ("22345678B", 1),
            ("32345678C", 2), ("62345678F", 2),
            ("72345678G", 3), ("52345678E", 3),
            ("82345678H", 4), ("92345678I", 4),
            ("10345678J", 5), ("12345678A", 5),
            ("22345678B", 6), ("32345678C", 6),
            ("62345678F", 7), ("72345678G", 7),
            ("52345678E", 8), ("82345678H", 8),
            ("92345678I", 9), ("10345678J", 9),
            ("12345678A", 10), ("22345678B", 10)
        ]
        cursor.executemany("INSERT INTO empleados_proyecto VALUES (?, ?)", empleados_proyectos)

        con.commit()
        con.close()
        print("Se han insertado los registros correctamente.")
    except sqlite3.Error as e:
        print("Error al insertar los registros:", e)
        exit()

if __name__ == "__main__":
    insertar_registros()
