import sqlite3

# --- Configuración y Conexión ---
def obtener_conexion(nombre_db="adivinarpelicula.db"):
    """Retorna un objeto de conexión SQLite."""
    return sqlite3.connect(nombre_db)

def inicializar_db():
    """Crea la tabla 'productos' si no existe."""
    try:
        with obtener_conexion() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS peliculas (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nombre TEXT NOT NULL,
                    pista1 TEXT NOT NULL,
                    pista2 TEXT NOT NULL,
                    pista3 TEXT NOT NULL,
                    pista4 TEXT NOT NULL,
                    pista5 TEXT NOT NULL,
                    pista6 TEXT NOT NULL,
                    pista7 TEXT NOT NULL,
                    pista8 TEXT NOT NULL,
                    pista9 TEXT NOT NULL
                )
            """)
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS puntuaciones (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nombre TEXT NOT NULL,
                    puntuacion int NOT NULL
                )
            """)
            conn.commit()
        print("Base de datos y tabla inicializadas.")
    except sqlite3.Error as e:
        print(f"Error al inicializar la DB: {e}")

def guardar_pelicula(nombre, pista1, pista2, pista3, pista4, pista5, pista6, pista7, pista8, pista9):
    """Inserta un nuevo producto en la tabla."""
    try:
        with obtener_conexion() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO peliculas (nombre, pista1, pista2, pista3, pista4, pista5, pista6, pista7, pista8, pista9) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (nombre, pista1, pista2, pista3, pista4, pista5, pista6, pista7, pista8, pista9)
            )
            conn.commit() # ¡Guardar los cambios es CRUCIAL!
    except sqlite3.Error as e:
        print(f"Error al guardar pelicula: {e}")


def guardar_puntuacion(nombre, puntuacion):
    """Inserta un nuevo producto en la tabla."""
    try:
        with obtener_conexion() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO puntuaciones (nombre, puntuacion) VALUES (?, ?)",
                (nombre, puntuacion)
            )
            conn.commit() # ¡Guardar los cambios es CRUCIAL!
    except sqlite3.Error as e:
        print(f"Error al guardar pelicula: {e}")
def leer_peliculas():
    """Recupera todos las peliculas de la tabla."""
    try:
        with obtener_conexion() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT id, nombre FROM peliculas")
            peliculas = cursor.fetchall()
            return peliculas
    except sqlite3.Error as e:
        print(f"Error al leer peliculas: {e}")
        return []

def leer_puntuaciones():
    try:
        with obtener_conexion() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT id, nombre, puntuacion FROM puntuaciones")
            puntuaciones = cursor.fetchall()
            return puntuaciones
    except sqlite3.Error as e:
        print(f"Error al leer puntuaciones: {e}")
        return []

def pedir_pista(id_pelicula, num_pista):
    try:
        with obtener_conexion() as conn:
            cursor = conn.cursor()
            cursor.execute(
            f"SELECT pista{num_pista} FROM peliculas WHERE id = ?",
            (id_pelicula,))
            resultado = cursor.fetchone()
            if resultado:
                print(resultado[0])
            else:
                print("Película no encontrada o pista no disponible.")
    except sqlite3.Error as e:
        print(f"Error al obtener pista: {e}")