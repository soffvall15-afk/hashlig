import hashlib

nombre_archivo = input("Ingresa el nombre del archivo: ")

with open(nombre_archivo, "rb") as f:
    contenido = f.read()

hash_sha256 = hashlib.sha256(contenido).hexdigest()

print(f"SHA256: {hash_sha256}")

opcion = input("\n¿Quieres guardar este hash para verificarlo luego? (s/n): ")

if opcion == "s":
    with open("hashes.txt", "a") as f:
        f.write(f"{nombre_archivo}:{hash_sha256}\n")
    print("Hash guardado en hashes.txt ✓")

    opcion2 = input("\n¿Quieres verificar un archivo contra los hashes guardados? (s/n): ")

    if opcion2 == "s":
        archivo_verificar = input("Nombre del archivo a verificar: ")

        # Calculamos el hash actual del archivo
        with open(archivo_verificar, "rb") as f:
            hash_actual = hashlib.sha256(f.read()).hexdigest()

        # Buscamos el hash original en hashes.txt
        encontrado = False
        with open("hashes.txt", "r") as f:
            for linea in f:
                nombre, hash_original = linea.strip().split(":")
                if nombre == archivo_verificar:
                    encontrado = True
                    if hash_actual == hash_original:
                        print("✅ Archivo íntegro, no fue modificado")
                    else:
                        print("⚠️  ALERTA: El archivo fue modificado")

        if not encontrado:
            print("No se encontró ese archivo en hashes.txt")