class Inventario:

    def __init__(self):
        self.productos = {}

    def registrar_producto(self, producto_id, nombre, cantidad):
        producto = {
            "nombre": nombre,
            "cantidad": cantidad
        }

        self.productos[producto_id] = producto

    def consultar_producto(self, producto_id):
        return self.productos.get(producto_id)
    
    def actualizar_cantidad(self, producto_id, nueva_cantidad):
        producto = self.productos.get(producto_id)
        if producto:
            producto["cantidad"] = nueva_cantidad

    def listar_productos(self):
        productos = list(self.productos.values())
        return productos      