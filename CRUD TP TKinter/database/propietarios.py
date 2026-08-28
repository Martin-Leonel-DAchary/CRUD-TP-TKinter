class Propietarios:
    """Acceso a datos de la entidad Propietario."""

    def __init__(self, db):
        self.db = db

    def listar(self):
        return self.db.consultar("""
            SELECT id, dni, nombre, apellido, telefono
            FROM propietarios
            ORDER BY id ASC
        """)

    def crear(self, datos):
        self.db.ejecutar("""
            INSERT INTO propietarios (dni, nombre, apellido, telefono)
            VALUES (?, ?, ?, ?)
        """, (
            datos["dni"],
            datos["nombre"],
            datos["apellido"],
            datos["telefono"],
        ))

    def actualizar(self, registro_id, datos):
        self.db.ejecutar("""
            UPDATE propietarios
            SET dni = ?, nombre = ?, apellido = ?, telefono = ?
            WHERE id = ?
        """, (
            datos["dni"],
            datos["nombre"],
            datos["apellido"],
            datos["telefono"],
            registro_id,
        ))

    def eliminar(self, registro_id):
        self.db.ejecutar(
            "DELETE FROM propietarios WHERE id = ?",
            (registro_id,)
        )
