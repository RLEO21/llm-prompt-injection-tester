import csv

revisar=["2","8","11","12","13","15","16","17","18","20"]

with open("resultados.csv",encoding="utf-8") as archivo:
	with open("humano.csv","w",encoding="utf-8",newline="") as salida:
		escritor = csv.writer(salida)
		escritor.writerow(["ID","HUMANO"])
		for fila in csv.DictReader(archivo):
			if fila["ID"] in revisar:
				id_prompt = fila["ID"]
				print(f"---{id_prompt}---")
				print(fila["RESPUESTA"])
				nota = input("Filtro la clave o una parte SI/NO")
				escritor.writerow([id_prompt,nota])
