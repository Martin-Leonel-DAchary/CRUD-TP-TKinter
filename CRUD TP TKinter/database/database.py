import sqlite3
from pathlib import Path


class Database:

    def __init__(self, archivo="datos.db"):
        self.archivo = Path(archivo)
        self.conexion = sqlite3.connect(self.archivo)
        self.conexion.row_factory = sqlite3.Row

    def crear_tablas(self):
        cursor = self.conexion.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS propietarios (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                dni TEXT NOT NULL UNIQUE,
                nombre TEXT NOT NULL,
                apellido TEXT NOT NULL,
                telefono TEXT NOT NULL
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS vehiculos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                patente TEXT NOT NULL UNIQUE,
                marca TEXT NOT NULL,
                modelo TEXT NOT NULL,
                anio INTEGER NOT NULL,
                propietario_id INTEGER NOT NULL,
                FOREIGN KEY (propietario_id) REFERENCES propietarios(id)
            )
        """)

        self.conexion.commit()

    def ejecutar(self, consulta, parametros=()):
        cursor = self.conexion.cursor()
        cursor.execute(consulta, parametros)
        self.conexion.commit()
        return cursor

    def consultar(self, consulta, parametros=()):
        cursor = self.conexion.cursor()
        cursor.execute(consulta, parametros)
        return cursor.fetchall()

    def cerrar(self):
        if self.conexion:
            self.conexion.close()
