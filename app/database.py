import sqlite3


DB_NAME = "youtube_dashboard.db"


def conectar():
    """
    Conecta a la base de datos SQLite.
    """
    return sqlite3.connect(DB_NAME)


def crear_tablas():
    """
    Crea la tabla canal_snapshot si no existe.
    """
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS canal_snapshot (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        canal_id TEXT NOT NULL,
        nombre TEXT NOT NULL,
        suscriptores INTEGER NOT NULL,
        vistas_totales INTEGER NOT NULL,
        fecha_snapshot TEXT NOT NULL
    )
    """)

    conn.commit()
    conn.close()


def guardar_snapshot(
    canal_id,
    nombre,
    suscriptores,
    vistas_totales,
    fecha_snapshot
):
    """
    Guarda un snapshot del canal.
    """
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO canal_snapshot (
        canal_id,
        nombre,
        suscriptores,
        vistas_totales,
        fecha_snapshot
    )
    VALUES (?, ?, ?, ?, ?)
    """, (
        canal_id,
        nombre,
        suscriptores,
        vistas_totales,
        fecha_snapshot
    ))

    conn.commit()
    conn.close()


def obtener_snapshots():
    """
    Devuelve todos los snapshots guardados.
    """
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT *
    FROM canal_snapshot
    ORDER BY fecha_snapshot DESC
    """)

    datos = cursor.fetchall()

    conn.close()

    return datos


def mostrar_snapshots():
    """
    Imprime todos los snapshots guardados.
    """
    snapshots = obtener_snapshots()

    if not snapshots:
        print("No hay snapshots guardados.")
        return

    print("\n=== SNAPSHOTS GUARDADOS ===\n")

    for fila in snapshots:
        print(fila)


if __name__ == "__main__":
    crear_tablas()
    mostrar_snapshots()