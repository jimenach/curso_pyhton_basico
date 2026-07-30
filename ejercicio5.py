nombre = input("Ingrese nombre completo: ")
telefono = input("Ingrese teléfono: ")
email = input("Ingrese email: ")
ciudad = input("Ingrese ciudad: ")

edad_texto = input("Ingrese edad: ")
edad = int(edad_texto)

contacto = {
    "nombre": nombre,
    "telefono": telefono,
    "email": email,
    "ciudad": ciudad,
    "edad": edad
}

nuevo_email = input("Ingrese nuevo email: ")

email_original = contacto["email"]
contacto["email"] = nuevo_email

categorias = ("Datos personales", "Datos de contacto")

print("\n=== Información de Contacto ===")
print("Categorías:", categorias)
print("Nombre:", contacto["nombre"])
print("Teléfono:", contacto["telefono"])
print("Email original:", email_original)
print("Email actualizado:", contacto["email"])
print("Ciudad:", contacto["ciudad"])
print("Edad:", contacto["edad"])
print("Total de campos registrados:", len(contacto))