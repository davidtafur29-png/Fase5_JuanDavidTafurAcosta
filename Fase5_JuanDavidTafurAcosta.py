# Matriz con los datos de las peliculas
PELICULAS = [
    ["Interestelar", 2014, 9.0, "Ciencia ficcion"],
    ["Oppenheimer", 2023, 9.0, "Drama"],
    ["Avatar 2", 2022, 7.8, "Ciencia ficcion"],
    ["Dune: Parte Dos", 2024, 8.5, "Ciencia ficcion"],
    ["Joker", 2019, 8.4, "Drama"],
    ["Super Mario Bros.", 2023, 7.5, "Animacion"],
    ["El telefono negro", 2021, 8.0, "Terror"]
]

# Definir calificacion minima
CALIFICACION_MINIMA = 8

# Definir año limite
AÑO_LIMITE = 2020  

# Funcion para contar las peliculas que cumplen los criterios
def contar_peliculas(peliculas, calificacion_minima, año_limite):

    contador = 0
    peliculas_cumplen = []

    # Recorrer los registros de la matriz
    for pelicula in peliculas:

        # Obtener año y calificacion de cada pelicula
        año = pelicula[1]
        calificacion = pelicula[2]

        # Comparar los dos criterios
        if calificacion >= calificacion_minima and año >= año_limite:

            # Contabilizar y almacenar la pelicula
            contador = contador + 1
            peliculas_cumplen.append(pelicula)

    return contador, peliculas_cumplen


# Ejecutar la funcion y almacenar los resultados
TOTAL, PELICULAS_CUMPLEN = contar_peliculas(
    PELICULAS,
    CALIFICACION_MINIMA,
    AÑO_LIMITE
)

# Mostrar las peliculas que cumplen los criterios
print("PELICULAS QUE CUMPLEN LOS CRITERIOS")

for pelicula in PELICULAS_CUMPLEN:
    print("Titulo:", pelicula[0])
    print("Año de lanzamiento:", pelicula[1])
    print("Calificacion:", pelicula[2])
    print("Genero:", pelicula[3])
    print()

# Mostrar la cantidad total de peliculas
print("Cantidad total de peliculas que cumplen los criterios:", TOTAL)


