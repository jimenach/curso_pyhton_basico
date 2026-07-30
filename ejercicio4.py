nombre_producto = input("Ingrese nombre del producto: ")

categoria_1 = input("Ingrese primera categoría: ")
categoria_2 = input("Ingrese segunda categoría: ")
categoria_3 = input("Ingrese tercera categoría: ")

precio_texto = input("Ingrese precio: ")
precio = float(precio_texto)

categorias = {categoria_1, categoria_2, categoria_3}

informacion_basica = [nombre_producto, precio]

precio_descuento = precio * 0.90
precio_iva = precio * 1.18

print("\nProducto:", nombre_producto)
print("Categorías:", categorias)
print("Número de categorías únicas:", len(categorias))
print("Información básica:", informacion_basica)
print("Precio original: S/.", precio)
print("Precio con 10% descuento: S/.", precio_descuento)
print("Precio con IVA (18%): S/.", precio_iva)