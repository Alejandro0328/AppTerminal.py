import sqlite3

class Database:
    def __init__(self):
        self.db_name = 'inventario.db'
        self.conectar()

    def conectar(self):
        """Crea la tabla si no existe al iniciar la app."""
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS productos (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nombre TEXT NOT NULL,
                    precio REAL NOT NULL,
                    cantidad INTEGER NOT NULL,
                    stock_minimo INTEGER NOT NULL
                )
            ''')
            conn.commit()

    def consulta(self, query, params=()):
        """Ejecuta cualquier instrucción SQL de forma segura."""
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            resultado = cursor.execute(query, params)
            conn.commit()
            return resultado.fetchall()