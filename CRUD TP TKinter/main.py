import tkinter as tk
from tkinter import messagebox
from tkinter import ttk

from database.database import Database
from database.vehiculos import Vehiculos
from database.propietarios import Propietarios
from gui.crud import CRUDGui
from gui.vehiculos_propietarios import VehiculosPropietarios


def main():
    db = Database("datos.db")
    db.crear_tablas()

    root = tk.Tk()
    root.title("Sistema CRUD - Vehículos y Propietarios")
    root.geometry("1100x700")
    root.minsize(950, 600)

    repositorio_vehiculos = Vehiculos(db)
    repositorio_propietarios = Propietarios(db)

    
    notebook = ttk.Notebook(root)
    notebook.pack(fill="both", expand=True, padx=10, pady=10)

    frame_propietarios = ttk.Frame(notebook)
    frame_vehiculos = ttk.Frame(notebook)
    frame_vehiculos_propietarios = ttk.Frame(notebook)

    notebook.add(frame_propietarios, text="Propietarios")
    notebook.add(frame_vehiculos, text="Vehículos")
    notebook.add(frame_vehiculos_propietarios, text="Vehículos y Propietarios")

    CRUDGui(
            parent=frame_propietarios,
            titulo="Gestión de Propietarios",
            campos=[
                ("dni", "DNI"),
                ("nombre", "Nombre"),
                ("apellido", "Apellido"),
                ("telefono", "Teléfono"),
            ],
            repositorio=repositorio_propietarios,
            id_field="id",
    )

    CRUDGui(
        parent=frame_vehiculos,
        titulo="Gestión de Vehículos",
        campos=[
            ("patente", "Patente"),
            ("marca", "Marca"),
            ("modelo", "Modelo"),
            ("anio", "Año"),
            ("propietario_id", "ID Propietario"),
        ],
        repositorio=repositorio_vehiculos,
        id_field="id",
    )

    VehiculosPropietarios(
        parent=frame_vehiculos_propietarios,
        repositorio=repositorio_vehiculos
    )
    
    def cerrar():
        db.cerrar()
        root.destroy()

    root.protocol("WM_DELETE_WINDOW", cerrar)
    root.mainloop()


if __name__ == "__main__":
    main()
