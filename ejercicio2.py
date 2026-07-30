nombre_restaurante = input("Ingrese nombre del restaurante: ")

cuenta_texto = input("Ingrese monto de la cuenta: ")
cuenta = float(cuenta_texto)

porcentaje_texto = input("Ingrese porcentaje de propina: ")
porcentaje = float(porcentaje_texto)

propina = cuenta * porcentaje / 100
total_pagar = cuenta + propina
propina_persona = propina / 4

print("\nRestaurante:", nombre_restaurante)
print("Cuenta original: S/.", cuenta)
print("Propina (" + str(porcentaje) + "%): S/.", propina)
print("Total a pagar: S/.", total_pagar)
print("Propina por persona (4 personas): S/.", propina_persona)