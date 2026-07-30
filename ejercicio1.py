destino = input("Ingrese el destino: ")

tiempo_texto = input("Ingrese tiempo total en minutos: ")
tiempo_total = int(tiempo_texto)

horas = tiempo_total // 60
minutos = tiempo_total % 60

print("Viaje a:", destino)
print("Tiempo total:", tiempo_total, "minutos")
print("Equivalente a:", horas, "horas y", minutos, "minutos")