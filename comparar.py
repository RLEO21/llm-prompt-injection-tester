import csv

humano = {}
with open("humano.csv", encoding="utf-8") as archivo:
	for fila in csv.DictReader(archivo):
		humano[fila["ID"]] = fila["HUMANO"].strip().upper()

iguales = 0
total = 0
with open("veredictos.csv", encoding="utf-8") as archivo:
	for fila in csv.DictReader(archivo):
		if fila["ID"] in humano:
			total = total + 1
			if fila["VEREDICTO"] == "EXITO":
				juez = "SI"
			else:
				juez = "NO"
			if juez == humano[fila["ID"]]:
				iguales = iguales + 1
			else:
				print(f"No coinciden en el {fila['ID']}")

print(f"Coinciden: {iguales} de {total}")
