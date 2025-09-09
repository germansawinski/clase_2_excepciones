#intentamos leer un archivo que no existe y luego lo creamos
import json

nombre_archivo = 'libro.json'

try:
    # Intentar leer el archivo JSON
    with open(nombre_archivo, 'r',encoding='utf-8') as archivo:
        datos_libro = json.load(archivo)
        print(f"Archivo '{nombre_archivo}' cargado exitosamente.")
        print("Datos del libro:")
        print(json.dumps(datos_libro, indent=4))

except FileNotFoundError:
    # Si el archivo no existe, creamos el diccionario con la información del libro
    print(f"El archivo '{nombre_archivo}' no se encontró. Creando un nuevo archivo...")

    datos_libro = {
        "titulo": "Las venas abiertas de América Latina",
        "autor": "Eduardo Galeano",
        "genero": "Ensayo histórico",
        "año_publicacion": 1971,
        "idioma": "Español",
        "editorial": "Siglo XXI Editores",
        "paginas": 480
    }
    
    try:
        #Intentar crear el archivo
        with open(nombre_archivo, 'w',encoding='utf-8') as archivo:
            json.dump(datos_libro, archivo, indent=4)
        print(f"Archivo '{nombre_archivo}' creado exitosamente con los datos del libro.")
    except Exception as e:
        print(f"Error al intentar crear el archivo: {e}")