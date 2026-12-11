from database import inicializar_base_datos, obtener_conexion
from ui import InventarioApp

def main():
    """Punto de entrada de la aplicación."""
    inicializar_base_datos()
    app = InventarioApp()
    app.mainloop()

if __name__ == "__main__":
    main()