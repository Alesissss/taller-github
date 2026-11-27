cantidad_notas = int(input("¿Cuántas notas vas a ingresar? "))
suma = 0.0
contador = 1

while contador <= cantidad_notas:
  nota = float(input(f"Ingresa la nota {contador} (0 a 20): "))

  if nota < 0 or nota > 20:
    print("Nota inválida. Debe estar entre 0 y 20.")
    continue

  suma = suma + nota
  contador = contador + 1

if cantidad_notas > 0:
  promedio = suma / cantidad_notas
  print(f"\nPromedio final: {promedio:.2f}")

  if promedio >= 14:
    print("Estado: Aprobado con buen rendimiento.")
  elif promedio >= 10.5:
    print("Estado: Aprobado.")
  else:
    print("Estado: Desaprobado.")
else:
  print("No se ingresaron notas.")