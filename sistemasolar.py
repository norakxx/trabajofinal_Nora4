# Simulacion del sistema solar <33
""" Este programa dibuja el Sol y los planetas dando vueltas, (cada uno con su nombre),
además puedes añadir un planeta inventado (El programa te dice dónde se coloca
# porque sino se chocaría) y tú eliges a qué velocidad va.
La logica del programa corresponde a que cada planeta gira en su propio círculo, separado de los demás."""

import math      
import random    
import time      # Para pausas
import turtle    # Para dibujar los "planetas"
import tkinter   # Turtle lo usa para crear la ventana

# Nombres, Colores y Tamaños en orden por lista 
# (Se que podría ser tupla pero me aclaro mejor con listas):

nombres = ["Mercurio", "Venus", "Tierra", "Marte",
           "Jupiter", "Saturno", "Urano", "Neptuno"]

colores = ["gray", "orange", "dodgerblue", "orangered",
           "tan", "gold", "turquoise", "mediumpurple"]

tamanos = [10, 16, 18, 14, 28, 24, 20, 20]


# Distancia al Sol del planeta x:
def distancia(i):
    return 55 + i * 35       # Cada planeta 35 puntos más lejos que el anterior


# Velocidad: cuanto más lejos del Sol, más lento:
def velocidad(radio):
    return 30 / math.sqrt(radio)    


# Crea una "planeta" de un color y un tamaño:
def crear_bola(color, tamano):
    bola = turtle.Turtle()         # creamos un planeta(bola)
    bola.shape("circle")           
    bola.color(color)             
    bola.shapesize(tamano / 20)   
    bola.penup()                   # Para que no pinte rayas
    return bola


# Crea una tortuga invisible para dibujar las lineas:
def crear_lapiz(color):
    lapiz = turtle.Turtle()
    lapiz.hideturtle()             # No se ve la tortuga
    lapiz.color(color)
    lapiz.penup()
    return lapiz


# Lista con la velocidad de cada planeta (en el mismo orden)
velocidades = []
for i in range(len(nombres)):
    velocidades.append(velocidad(distancia(i)))


# AHORA, preguntar al usuario por el planeta que quiera añadir:
nombre = input("Introduce el nombre de tu planeta:").strip()

while len(nombre) > 15:
    print("Nombre muy largo, no te flipes")
    nombre = input("Introduce el nombre de tu planeta: ").strip()

if nombre == "":
    print("Verás los 8 planetas.")
else:
    nombres.append(nombre)         # Lo añadimos a las tres listas
    colores.append("pink")
    tamanos.append(18)

    radio = distancia(len(nombres) - 1)    # Porque es el último de la lista

    # El usuario elige la velocidad. 
    # Repetimos hasta que sea válida por ejemplo entre (0.5 y 10).

    v = 0
    while v < 0.5 or v > 10:
        texto = input("Elige la velocidad (de 0.5 a 10): ")
        texto = texto.replace(",", ".")          # Permite escribir . y ,
        if texto.replace(".", "", 1).isdecimal():
            v = float(texto)                     # Convierte porsi a número si has escrito
        if v < 0.5 or v > 10:
            print("Escribe un número entre (0.5 y 10): ")

    velocidades.append(v)          
    pasos = 2 * math.pi * radio / v        

    print(f"Tu planeta: {nombre}")
    print("Posición: después de Neptuno, a", radio, "puntos del Sol.")
    print("Separación con Neptuno:", radio - distancia(7))
    print("Velocidad elegida:", v)
    print("No chocará a ninguna velocidad: nadie más usa su círculo.")
    print("Tarda", round(pasos), "pasos en dar una vuelta al Sol.\n")

# Para guardar los nombres en un archivo
with open("planetas.txt", "w", encoding="utf-8") as archivo:
    for planeta in nombres:
        archivo.write(planeta + "\n")

# Ponerlo bonito
turtle.setup(750, 750)
turtle.bgcolor("black")
turtle.title("Sistema Solar")
turtle.tracer(0)                   # Esto dibuja todo a la vez

# Poner estrellitas de fondo
fondo = crear_lapiz("white")
for estrella in range(150):
    fondo.goto(random.randint(-370, 370), random.randint(-370, 370))
    fondo.dot(2)                   

# Dibujar las orbitas (círculos por donde van los planetas fijos)
camino = crear_lapiz("dimgray")
for i in range(len(nombres)):
    camino.goto(0, -distancia(i))  
    camino.pendown()
    camino.circle(distancia(i))
    camino.penup()

#El Sol tiene que estar en el centro
crear_bola("orange", 56)           
crear_bola("yellow", 46)           # Centro y Borde sino sale mancha


# El anillo de Saturno (un óvalo aplastado)
anillo = crear_bola("khaki", 20)
anillo.shapesize(0.3, 2.2)         

# Una bola y un lápiz para el nombre de cada planeta
bolas = []
letreros = []
for i in range(len(nombres)):
    bolas.append(crear_bola(colores[i], tamanos[i]))
    letreros.append(crear_lapiz("white"))

# Lista de planetas con su posición (x, y) y su velocidad (vx, vy)
planetas = []
for nombre_planeta in nombres:
    planetas.append({"nombre": nombre_planeta, "x": 0, "y": 0, "vx": 0, "vy": 0})


# Actualiza la posición y la velocidad de todos los planetas en un "tick":
def actualizar(tiempo):
    for i in range(len(planetas)):
        radio = distancia(i)
        angulo = tiempo * velocidades[i] / radio
        planetas[i]["x"] = radio * math.cos(angulo)
        planetas[i]["y"] = radio * math.sin(angulo)
        # La velocidad apunta en perpendicular al radio
        planetas[i]["vx"] = -velocidades[i] * math.sin(angulo)
        planetas[i]["vy"] = velocidades[i] * math.cos(angulo)


# Muestra los resultados como texto y los guarda en un archivo:
def informar(tiempo, modo="a"):
    lineas = [f"--- Tick {tiempo:g} ---",
              f"{'Planeta':<16}{'x':>9}{'y':>9}{'vx':>8}{'vy':>8}"]
    for p in planetas:
        lineas.append(f"{p['nombre']:<16}{p['x']:>9.1f}{p['y']:>9.1f}"
                      f"{p['vx']:>8.2f}{p['vy']:>8.2f}")
    texto = "\n".join(lineas) + "\n"
    print(texto)
    with open("resultados.txt", modo, encoding="utf-8") as archivo:
        archivo.write(texto + "\n")


CADA_TICKS = 100       # Cada cuántos ticks se muestran los resultados
pausado = False
ritmo = 1.0            # Cuánto tiempo avanza en cada fotograma


def pausar():
    global pausado
    pausado = not pausado


def acelerar():
    global ritmo
    ritmo = min(ritmo * 2, 16)


def frenar():
    global ritmo
    ritmo = max(ritmo / 2, 0.25)


turtle.listen()
turtle.onkey(pausar, "space")
turtle.onkey(acelerar, "Up")
turtle.onkey(frenar, "Down")

ayuda = crear_lapiz("gray")
ayuda.goto(0, -365)
ayuda.write("Espacio: pausa   Flechas arriba/abajo: velocidad",
            align="center", font=("Arial", 9, "normal"))

# Mover los planetas y NOMBRE encima de ellos:
# Añadir "try" y "except" para que si cierras la ventana no d error.
try:
    tiempo = 0
    proximo_informe = CADA_TICKS
    actualizar(tiempo)
    informar(tiempo, "w")          # "w" empieza el archivo de cero
    while True:                    # Sigue hasta que cierres la ventana
        for i in range(len(nombres)):
            x = planetas[i]["x"]
            y = planetas[i]["y"]
            bolas[i].goto(x, y)

            # Escribimos el nombre encima del planeta
            letreros[i].clear()        # Borramos el nombre anterior
            letreros[i].goto(x, y + tamanos[i] / 2)
            letreros[i].write(nombres[i], align="center", font=("Arial", 9, "bold"))

            if i == 5:                 # Saturno (aunque tu planeta se llame igual)
                anillo.goto(x, y)      # El anillo sigue a Saturno

        turtle.update()
        time.sleep(0.03)
        if not pausado:
            tiempo += ritmo
            actualizar(tiempo)
            if tiempo >= proximo_informe:
                informar(tiempo)
                proximo_informe += CADA_TICKS
except (turtle.Terminator, tkinter.TclError):
    print("Has cerrado la simulación. ¡Chauu!")