# Generamos un diccionario
libro = {
    'titulo': 'Cien años de soledad',
    'autor': 'Gabriel García Márquez',
    'genero': 'Realismo mágico',
    'editorial': 'Editorial Sudamericana',
    'año_publicacion': 1967,
    'paginas': 417,
    'idioma': 'Español'  
}
# Pedimos al usuario que ingrese una clave
clave_solicitada = input("Por favor, ingresa la clave que deseas buscar (ej. 'nombre'): ")

try:
    # Intentamos obtener el valor asociado a la clave que el usuario ingresó
    valor = libro [clave_solicitada]
    print(f"El valor para la clave '{clave_solicitada}' es: {valor}")
except KeyError:
    # Este bloque se ejecuta si la clave no se encuentra en el diccionario
    print(f"Error: La clave '{clave_solicitada}' no existe en el diccionario.")
    print("Las claves válidas son: 'titulo', 'autor', 'genero', etc.")