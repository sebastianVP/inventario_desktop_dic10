from database import obtener_conexion

def registrar_producto(codigo, nombre, categoria, cantidad, precio):
    """Inserta un producto nuevo."""
    with obtener_conexion() as conexion:
        conexion.execute("""
            INSERT INTO productos
                (codigo, nombre, categoria, cantidad, precio)
            VALUES (?, ?, ?, ?, ?)
        """, (codigo, nombre, categoria, cantidad, precio))

def listar_productos(filtro=""):
    """Lista todos o filtra por código, nombre o categoría."""
    patron = f"%{filtro.strip()}%"
    with obtener_conexion() as conexion:
        filas = conexion.execute("""
            SELECT id, codigo, nombre, categoria, cantidad, precio
            FROM productos
            WHERE codigo LIKE ?
               OR nombre LIKE ?
               OR categoria LIKE ?
            ORDER BY nombre
        """, (patron, patron, patron)).fetchall()
    return filas

def eliminar_producto(producto_id):
    """Elimina un producto usando su ID interno."""
    with obtener_conexion() as conexion:
        cursor = conexion.execute(
            "DELETE FROM productos WHERE id = ?",
            (producto_id,)
        )
    return cursor.rowcount

