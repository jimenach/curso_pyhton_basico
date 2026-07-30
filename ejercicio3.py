curso = ("Matemáticas", "MAT-101", 2025)

nombre_estudiante = input("Ingrese nombre del estudiante: ")

parcial_texto = input("Ingrese nota del parcial: ")
nota_parcial = float(parcial_texto)

final_texto = input("Ingrese nota del final: ")
nota_final = float(final_texto)

practicos_texto = input("Ingrese nota de prácticos: ")
nota_practicos = float(practicos_texto)

notas = [nota_parcial, nota_final, nota_practicos]

total_puntos = nota_parcial + nota_final + nota_practicos
promedio = total_puntos / 3

print("\nCurso:", curso[0], "- Código:", curso[1])
print("Estudiante:", nombre_estudiante)
print("Notas registradas:", notas)
print("Nota del parcial:", nota_parcial)
print("Nota del final:", nota_final)
print("Nota de prácticos:", nota_practicos)
print("Total de puntos:", total_puntos)
print("Promedio final:", promedio)
print("Año académico:", curso[2])