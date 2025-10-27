import os
import tkinter as tk
from tkinter import messagebox
import random
import conection

# Inicializar base de datos si no existe
ruta = "adivinarpelicula.db"
if not os.path.exists(ruta):
    conection.obtener_conexion()
    conection.inicializar_db()
    conection.guardar_pelicula("Titanic", "Barco", "Amor", "Agua", "Jack", "Rose", "Iceberg", "Drama", "1997","Romántica")
    conection.guardar_pelicula("Matrix", "Neo", "Computadora", "Morpheus", "Elegir", "Realidad", "Futuro", "Acción","1999", "Ciencia ficción")
    conection.guardar_pelicula("El Padrino", "Mafia", "Vito", "Michael", "Familia", "Italia", "Crimen", "Clásico","1972", "Drama")
    conection.guardar_pelicula("Jurassic Park", "Dinosaurios", "Isla", "Parque", "Ingeniero", "Aventura","Steven Spielberg", "1993", "Ciencia ficción", "Suspense")
    conection.guardar_pelicula("Avatar", "Pandora", "Jake", "Navi", "Aviones", "Futuro", "James Cameron", "2009","Aventura", "Ciencia ficción")
    conection.guardar_pelicula("Harry Potter y la Piedra Filosofal", "Magia", "Hogwarts", "Varita", "Harry", "Hermione","Ron", "Brujería", "Infancia", "Fantasía")
    conection.guardar_pelicula("Los Vengadores", "Superhéroes", "Marvel", "Loki", "Iron Man", "Capitán América", "Hulk","Acción", "2012", "Cine")
    conection.guardar_pelicula("Star Wars: Episodio IV", "Galaxia", "Luke", "Darth Vader", "Princesa Leia","Sable de luz", "Fuerza", "Espacio", "1977", "Ciencia ficción")
    conection.guardar_pelicula("Forrest Gump", "Vida", "Amor", "Corriendo", "Tom Hanks", "Infancia", "Vietnam","Chocolates", "1970s", "Drama")
    conection.guardar_pelicula("Inception", "Sueño", "Realidad", "Leonardo DiCaprio", "Subconsciente", "Misterio","Ciencia ficción", "Christopher Nolan", "2010", "Thriller")
    conection.guardar_pelicula("El Rey León", "Simba", "Mufasa", "León", "África", "Hakuna Matata", "Disney","Animación", "Amistad", "Aventura")
    conection.guardar_pelicula("Gladiador", "Roma", "Espartaco", "Gladiador", "Complot", "Venganza", "Russell Crowe","2000", "Épico", "Acción")
    conection.guardar_pelicula("Toy Story", "Juguetes", "Andy", "Woody", "Buzz", "Animación", "Pixar", "Amistad","Infancia", "Aventura")
    conection.guardar_pelicula("La La Land", "Música", "Bailar", "Los Ángeles", "Romance", "Emma Stone", "Ryan Gosling","2016", "Cine", "Musical")
    conection.guardar_pelicula("El Señor de los Anillos: La Comunidad del Anillo", "Anillo", "Frodo", "Gandalf","Hobbit", "Tierra Media", "Aventura", "Épico", "Fantástico", "2001")
    conection.guardar_pelicula("Coco", "México", "Día de Muertos", "Música", "Familia", "Miguel", "Fantasma", "Disney","2017", "Animación")
    conection.guardar_pelicula("Interestelar", "Espacio", "Planeta", "Viaje", "Futuro", "Matthew McConaughey","Relatividad", "Aventura", "Ciencia ficción", "2014")
    conection.guardar_pelicula("El Gran Gatsby", "Fiesta", "Jazz", "Dinero", "Amor", "Los años 20","F. Scott Fitzgerald", "Drama", "Leonardo DiCaprio", "2013")
    conection.guardar_pelicula("Buscando a Nemo", "Peces", "Océano", "Marlin", "Dory", "Aventura", "Animación","Infantil", "Pixar", "2003")
    conection.guardar_pelicula("Deadpool", "Mercenario", "Humor", "Violencia", "Marvel", "Ryan Reynolds", "Antiheroe","Acción", "Comedia", "2016")

# Variables globales del juego
inventario = conection.leer_peliculas()
puntuaciones = conection.leer_puntuaciones()
pelicula_actual = random.randint(1, len(inventario))
puntuacion = 30
num_pista = 1

# Funciones
def pedir_pista():
    global puntuacion, num_pista
    if puntuacion > 3:
        pista = conection.pedir_pista(pelicula_actual, num_pista)
        pista_label.config(text=f"Pista {num_pista}: {pista}")
        num_pista += 1
        puntuacion -= 3
        puntuacion_label.config(text=f"Puntuación: {puntuacion}")
    else:
        messagebox.showwarning("Pistas", "No tienes suficientes puntos para pedir una pista.")

def comprobar_respuesta():
    global puntuacion, pelicula_actual
    try:
        respuesta = int(respuesta_entry.get())
    except ValueError:
        messagebox.showerror("Error", "Introduce un ID válido")
        return

    if respuesta == pelicula_actual:
        messagebox.showinfo("¡Correcto!", f"Has acertado la película!")
        guardar_puntuacion()
        root.destroy()
    else:
        puntuacion -= 3
        puntuacion_label.config(text=f"Puntuación: {puntuacion}")
        messagebox.showerror("Incorrecto", "ID incorrecto (-3 puntos)")
        if puntuacion <= 0:
            messagebox.showinfo("Fin del juego", "No te quedan intentos")
            guardar_puntuacion()
            root.destroy()

def mostrar_puntuaciones():
    puntuaciones_text = "\n".join([f"{p[1]}: {p[2]}" for p in conection.leer_puntuaciones()])
    messagebox.showinfo("Puntuaciones", puntuaciones_text)

def guardar_puntuacion():
    nombre = nombre_entry.get()
    conection.guardar_puntuacion(nombre, puntuacion)

# Crear ventana principal
root = tk.Tk()
root.title("Adivina la Película 🎬")
root.geometry("600x800")
root.configure(bg="#2c3e50")

# Widgets
tk.Label(root, text="Introduce tu nombre:", bg="#2c3e50", fg="white", font=("Arial", 14)).pack(pady=10)
nombre_entry = tk.Entry(root, font=("Arial", 14))
nombre_entry.pack(pady=5)

puntuacion_label = tk.Label(root, text=f"Puntuación: {puntuacion}", bg="#2c3e50", fg="white", font=("Arial", 16))
puntuacion_label.pack(pady=10)

tk.Label(root, text="Películas disponibles:", bg="#2c3e50", fg="white", font=("Arial", 14)).pack(pady=5)
peliculas_text = "\n".join([f"ID: {p[0]}, Nombre: {p[1]}" for p in inventario])
tk.Label(root, text=peliculas_text, bg="#34495e", fg="white", font=("Arial", 12), justify="left").pack(pady=5)

pista_label = tk.Label(root, text="Pista: ", bg="#2c3e50", fg="yellow", font=("Arial", 14))
pista_label.pack(pady=10)

respuesta_entry = tk.Entry(root, font=("Arial", 14))
respuesta_entry.pack(pady=5)

# Botones
tk.Button(root, text="Pedir pista (-3 pts)", bg="#e67e22", fg="white", font=("Arial", 14), command=pedir_pista).pack(pady=5)
tk.Button(root, text="Introducir ID de película", bg="#27ae60", fg="white", font=("Arial", 14), command=comprobar_respuesta).pack(pady=5)
tk.Button(root, text="Ver puntuaciones", bg="#2980b9", fg="white", font=("Arial", 14), command=mostrar_puntuaciones).pack(pady=5)

root.mainloop()
