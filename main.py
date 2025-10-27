import conection
import random
import os

from conection import *

# 0. INICIALIZAR

ruta = "adivinarpelicula.db"

if not os.path.exists(ruta):
    conection.obtener_conexion()
    conection.inicializar_db()

    # 1. CREATE: Insertar datos
    print("\n--- 1. INSERTAR DATOS (CREATE) ---")
    conection.guardar_pelicula("Titanic", "Barco", "Amor", "Agua", "Jack", "Rose", "Iceberg", "Drama", "1997", "Romántica")
    conection.guardar_pelicula("Matrix", "Neo", "Computadora", "Morpheus", "Elegir", "Realidad", "Futuro", "Acción", "1999",
                     "Ciencia ficción")
    conection.guardar_pelicula("El Padrino", "Mafia", "Vito", "Michael", "Familia", "Italia", "Crimen", "Clásico", "1972",
                     "Drama")
    conection.guardar_pelicula("Jurassic Park", "Dinosaurios", "Isla", "Parque", "Ingeniero", "Aventura", "Steven Spielberg",
                     "1993", "Ciencia ficción", "Suspense")
    conection.guardar_pelicula("Avatar", "Pandora", "Jake", "Navi", "Aviones", "Futuro", "James Cameron", "2009", "Aventura",
                     "Ciencia ficción")
    conection.guardar_pelicula("Harry Potter y la Piedra Filosofal", "Magia", "Hogwarts", "Varita", "Harry", "Hermione", "Ron",
                     "Brujería", "Infancia", "Fantasía")
    conection.guardar_pelicula("Los Vengadores", "Superhéroes", "Marvel", "Loki", "Iron Man", "Capitán América", "Hulk", "Acción",
                     "2012", "Cine")
    conection.guardar_pelicula("Star Wars: Episodio IV", "Galaxia", "Luke", "Darth Vader", "Princesa Leia", "Sable de luz",
                     "Fuerza", "Espacio", "1977", "Ciencia ficción")
    conection.guardar_pelicula("Forrest Gump", "Vida", "Amor", "Corriendo", "Tom Hanks", "Infancia", "Vietnam", "Chocolates",
                     "1970s", "Drama")
    conection.guardar_pelicula("Inception", "Sueño", "Realidad", "Leonardo DiCaprio", "Subconsciente", "Misterio",
                     "Ciencia ficción", "Christopher Nolan", "2010", "Thriller")
    conection.guardar_pelicula("El Rey León", "Simba", "Mufasa", "León", "África", "Hakuna Matata", "Disney", "Animación",
                     "Amistad", "Aventura")
    conection.guardar_pelicula("Gladiador", "Roma", "Espartaco", "Gladiador", "Complot", "Venganza", "Russell Crowe", "2000",
                     "Épico", "Acción")
    conection.guardar_pelicula("Toy Story", "Juguetes", "Andy", "Woody", "Buzz", "Animación", "Pixar", "Amistad", "Infancia",
                     "Aventura")
    conection.guardar_pelicula("La La Land", "Música", "Bailar", "Los Ángeles", "Romance", "Emma Stone", "Ryan Gosling", "2016",
                     "Cine", "Musical")
    conection.guardar_pelicula("El Señor de los Anillos: La Comunidad del Anillo", "Anillo", "Frodo", "Gandalf", "Hobbit",
                     "Tierra Media", "Aventura", "Épico", "Fantástico", "2001")
    conection.guardar_pelicula("Coco", "México", "Día de Muertos", "Música", "Familia", "Miguel", "Fantasma", "Disney", "2017",
                     "Animación")
    conection.guardar_pelicula("Interestelar", "Espacio", "Planeta", "Viaje", "Futuro", "Matthew McConaughey", "Relatividad",
                     "Aventura", "Ciencia ficción", "2014")
    conection.guardar_pelicula("El Gran Gatsby", "Fiesta", "Jazz", "Dinero", "Amor", "Los años 20", "F. Scott Fitzgerald",
                     "Drama", "Leonardo DiCaprio", "2013")
    conection.guardar_pelicula("Buscando a Nemo", "Peces", "Océano", "Marlin", "Dory", "Aventura", "Animación", "Infantil",
                     "Pixar", "2003")
    conection.guardar_pelicula("Deadpool", "Mercenario", "Humor", "Violencia", "Marvel", "Ryan Reynolds", "Antiheroe", "Acción",
                     "Comedia", "2016")

inventario = conection.leer_peliculas()
puntuaciones = conection.leer_puntuaciones()

fin = False
pelicula = random.randint(1, 20)
puntuacion = 30
num_pista = 1

nombre = input("Introduce un nombre: ")

while not fin and puntuacion>0:
    print(f"Puntuacion: {puntuacion}")
    for prod in inventario:
        print(f"ID: {prod[0]}, Nombre: {prod[1]}")
    print("Elige una opcion.")
    print("1. Pedir pista")
    print("2. Introducir pelicula")
    print("3. Ver puntuaciones")
    opcion = input("Elige una opcion: ")
    if opcion == "1" and puntuacion > 3:
        print("La pista es...")
        conection.pedir_pista(pelicula, num_pista)
        num_pista += 1
        puntuacion -=3
    elif opcion == "1" and puntuacion <= 3:
        print("No tienes suficientes puntos para la pista, debes intentar acertar.")
    elif opcion == "2":
        respuesta = int(input("Introduce el id de la pelicula: "))
        if respuesta == pelicula:
            print("Has acertado!.")
            fin = True
        else:
            print("El id de la pelicula es incorrecto (-3 pts)")
            puntuacion -= 3

    elif opcion == "3":
        print("PUNTUACIONES")
        for p in puntuaciones:
            print(f"ID: {p[0]}, Nombre: {p[1]}, Puntuacion: {p[2]}")
    else:
        print("OPCION INVALIDA")
if puntuacion == 0:
        print("No te quedan intentos")

conection.guardar_puntuacion(nombre, puntuacion)