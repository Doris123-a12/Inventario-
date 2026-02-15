# ---------------------------------------
# Clase Producto
# ---------------------------------------
class Producto:
    def __init__(self, id_producto, nombre, cantidad, precio):
        self._id = id_producto
        self._nombre = nombre
        self._cantidad = cantidad
        self._precio = precio

    # ----- Getters -----
    def get_id(self):
        return self._id

    def get_nombre(self):
        return self._nombre

    def get_cantidad(self):
        return self._cantidad

    def get_precio(self):
        return self._precio

    # ----- Setters -----
    def set_nombre(self, nombre):
        self._nombre = nombre

    def set_cantidad(self, cantidad):
        self._cantidad = cantidad

    def set_precio(self, precio):
        self._precio = precio

    def __str__(self):
        return f"ID: {self._id} | Nombre: {self._nombre} | Cantidad: {self._cantidad} | Precio: ${self._precio}"


# ---------------------------------------
# Clase Inventario
# ---------------------------------------
class Inventario:
    def __init__(self):
        self.productos = []   # Lista de objetos Producto

    # Añadir producto
    def agregar_producto(self, producto):
        # Validar ID único
        for p in self.productos:
            if p.get_id() == producto.get_id():
                print("❌ Error: El ID ya existe. No se puede agregar el producto.")
                return
        self.productos.append(producto)
        print("✔ Producto agregado exitosamente.")

    # Eliminar por ID
    def eliminar_producto(self, id_producto):
        for p in self.productos:
            if p.get_id() == id_producto:
                self.productos.remove(p)
                print("🗑 Producto eliminado correctamente.")
                return
        print("❌ Producto no encontrado.")

    # Actualizar cantidad o precio
    def actualizar_producto(self, id_producto, cantidad=None, precio=None):
        for p in self.productos:
            if p.get_id() == id_producto:
                if cantidad is not None:
                    p.set_cantidad(cantidad)
                if precio is not None:
                    p.set_precio(precio)
                print("✔ Producto actualizado.")
                return
        print("❌ No se encontró el producto con ese ID.")

    # Buscar productos por nombre (coincidencia parcial)
    def buscar_por_nombre(self, nombre):
        resultados = [p for p in self.productos if nombre.lower() in p.get_nombre().lower()]
        return resultados if resultados else "❌ No se encontraron coincidencias."

    # Mostrar todo el inventario
    def mostrar_inventario(self):
        if not self.productos:
            print("📦 Inventario vacío.")
        else:
            print("\n📋 Inventario Actual:")
            for p in self.productos:
                print(p)


# ---------------------------------------
# Ejemplo de uso del sistema
# ---------------------------------------

# Crear inventario
inventario = Inventario()

# Agregar productos
inventario.agregar_producto(Producto("01", "Laptop", 5, 800))
inventario.agregar_producto(Producto("02", "Mouse", 50, 15))
inventario.agregar_producto(Producto("03", "Teclado", 30, 22))

# Mostrar inventario
inventario.mostrar_inventario()

# Actualizar producto
inventario.actualizar_producto("02", cantidad=45, precio=17)

# Buscar por nombre
print("\n🔍 Resultado de búsqueda (contiene 'lap'):")
result = inventario.buscar_por_nombre("lap")
if isinstance(result, list):
    for r in result:
        print(r)
else:
    print(result)

# Eliminar un producto
inventario.eliminar_producto("03")

# Mostrar inventario final
inventario.mostrar_inventario()