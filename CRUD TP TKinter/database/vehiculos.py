class Vehiculos:
    """Acceso a datos de la entidad Vehículo."""

    def __init__(self, db):
        self.db = db

    def listar(self):
        return self.db.consultar("""
            SELECT id, patente, marca, modelo, anio, propietario_id
            FROM vehiculos
            ORDER BY id ASC
        """)

    def crear(self, datos):
        self.db.ejecutar("""
            INSERT INTO vehiculos (patente, marca, modelo, anio, propietario_id)
            VALUES (?, ?, ?, ?, ?)
        """, (
            datos["patente"],
            datos["marca"],
            datos["modelo"],
            int(datos["anio"]),
            int(datos["propietario_id"]),
        ))

    def actualizar(self, registro_id, datos):
        self.db.ejecutar("""
            UPDATE vehiculos
            SET patente = ?, marca = ?, modelo = ?, anio = ?, propietario_id = ?
            WHERE id = ?
        """, (
            datos["patente"],
            datos["marca"],
            datos["modelo"],
            int(datos["anio"]),
            int(datos["propietario_id"]),
            registro_id,
        ))

    def eliminar(self, registro_id):
        self.db.ejecutar(
            "DELETE FROM vehiculos WHERE id = ?",
            (registro_id,)
        )

    def listar_con_propietarios(self):
        return self.db.consultar("""
            SELECT v.id, v.patente, v.marca, v.modelo, v.anio, p.dni, p.nombre, p.apellido, p.telefono
            FROM vehiculos v
            INNER JOIN propietarios p ON v.propietario_id = p.id
            ORDER BY v.id ASC
        """)
