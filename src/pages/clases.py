# Clase para representar un producto
class Producto:
    def __init__(self, nombre, categoria, precio, stock):
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio
        self.stock = stock


# Clase para representar un cliente
class Cliente:
    def __init__(self, nombre, correo, telefono):
        self.nombre = nombre
        self.correo = correo
        self.telefono = telefono


# Instanciación de los objetos
producto = Producto("Leche entera", "Lácteos", 28.50, 20)

cliente = Cliente("Ana López", "ana@example.com", "2220000000")