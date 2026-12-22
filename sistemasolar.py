# Simulación del Sistema solar <33
"""Este programa dibuja el Sol y los planetas dando vueltas, cada uno con su nombre.
 Puedes añadir un planeta inventado: el programa te dice dónde se coloca
ara no chocar y tú eliges a qué velocidad va.
Cada planeta gira en su propio círculo, separado de los demás.
Los nombres de los planetas se guardan en un archivo de texto"""

import math      # para calcular puntos de un círculo
import random    # para poner las estrellas al azar
import time      # para hacer pequeñas pausas
import turtle    # para dibujar

# Tres listas en el mismo orden: nombres, colores y tamaños
nombres = ["Mercurio", "Venus", "Tierra", "Marte",
           "Jupiter", "Saturno", "Urano", "Neptuno"]
colores = ["gray", "orange", "dodgerblue", "orangered",
           "tan", "gold", "turquoise", "mediumpurple"]
tamanos = [10, 16, 18, 14, 28, 24, 20, 20]


# Distancia al Sol del planeta que está en la posición i
def distancia(i):
    return 55 + i * 35       # cada uno 35 puntos más lejos que el anterior


# Velocidad: cuanto más lejos del Sol, más lento
def velocidad(radio):
    return 30 / math.sqrt(radio)     # sqrt es la raíz cuadrada


# Crea una bola de un color y un tamaño
def crear_bola(color, tamano):
    bola = turtle.Turtle()         # creamos una tortuga
    bola.shape("circle")           # con forma de círculo
    bola.color(color)              # de este color
    bola.shapesize(tamano / 20)    # la bola normal mide 20
    bola.penup()                   # para que no pinte rayas
    return bola


# Crea una tortuga invisible para escribir o dibujar
def crear_lapiz(color):
    lapiz = turtle.Turtle()
    lapiz.hideturtle()             # no se ve la tortuga
    lapiz.color(color)
    lapiz.penup()
    return lapiz


# Lista con la velocidad de cada planeta (en el mismo orden)
velocidades = []
for i in range(len(nombres)):
    velocidades.append(velocidad(distancia(i)))

# PASO 1: preguntar por un planeta nuevo
nombre = input("Nombre de tu planeta (Enter para no añadir): ")

if nombre == "":
    print("Verás los 8 planetas.")
elif len(nombre) > 15:
    print("Nombre demasiado largo, no se añade.")
else:
    nombres.append(nombre)         # lo añadimos a las tres listas
    colores.append("limegreen")
    tamanos.append(18)

    radio = distancia(len(nombres) - 1)    # es el último de la lista

    # El usuario elige la velocidad. Repetimos hasta que sea válida
    v = 0
    while v < 0.5 or v > 10:
        texto = input("Elige su velocidad (de 0.5 a 10): ")
        texto = texto.replace(",", ".")          # permite escribir 2,5
        # isdecimal comprueba que solo hay números (quitando un punto)
        if texto.replace(".", "", 1).isdecimal():
            v = float(texto)                     # convertimos a número
        if v < 0.5 or v > 10:
            print("Escribe un número entre 0.5 y 10.")

    velocidades.append(v)          # guardamos su velocidad
    pasos = 2 * math.pi * radio / v        # longitud del círculo / velocidad

    print("\n--- Tu planeta", nombre, "---")
    print("Posición: después de Neptuno, a", radio, "puntos del Sol.")
    print("Separación con Neptuno:", radio - distancia(7), "puntos, así no chocan.")
    print("Velocidad elegida:", v, "puntos en cada paso de la animación.")
    print("No chocará a ninguna velocidad: nadie más usa su círculo.")
    print("Tarda", round(pasos), "pasos en dar una vuelta al Sol.\n")

# PASO 2: guardar los nombres en un archivo
archivo = open("planetas.txt", "w", encoding="utf-8")
for planeta in nombres:
    archivo.write(planeta + "\n")
archivo.close()

# PASO 3: preparar la ventana
turtle.setup(750, 750)
turtle.bgcolor("black")
turtle.title("Sistema Solar")
turtle.tracer(0)                   # dibujar todo a la vez

# PASO 4: estrellas de fondo
fondo = crear_lapiz("white")
for estrella in range(150):
    fondo.goto(random.randint(-370, 370), random.randint(-370, 370))
    fondo.dot(2)                   # un punto pequeño

# PASO 5: dibujar los círculos por donde van los planetas
camino = crear_lapiz("dimgray")
for i in range(len(nombres)):
    camino.goto(0, -distancia(i))  # el círculo empieza abajo
    camino.pendown()
    camino.circle(distancia(i))
    camino.penup()

# PASO 6: el Sol en el centro
crear_bola("orange", 56)           # borde del Sol
crear_bola("yellow", 46)           # centro del Sol

# PASO 7: el anillo de Saturno (un óvalo aplastado)
anillo = crear_bola("khaki", 20)
anillo.shapesize(0.3, 2.2)         # poco alto y muy ancho

# PASO 8: una bola y un lápiz para el nombre de cada planeta
bolas = []
letreros = []
for i in range(len(nombres)):
    bolas.append(crear_bola(colores[i], tamanos[i]))
    letreros.append(crear_lapiz("white"))

# PASO 9: mover los planetas
for tiempo in range(3000):
    for i in range(len(nombres)):
        radio = distancia(i)
        angulo = tiempo * velocidades[i] / radio
        x = radio * math.cos(angulo)
        y = radio * math.sin(angulo)
        bolas[i].goto(x, y)

        # escribimos el nombre encima del planeta
        letreros[i].clear()        # borramos el nombre anterior
        letreros[i].goto(x, y + tamanos[i] / 2)
        letreros[i].write(nombres[i], align="center", font=("Arial", 9, "bold"))

        if nombres[i] == "Saturno":
            anillo.goto(x, y)      # el anillo sigue a Saturno

    turtle.update()
    time.sleep(0.03)

turtle.done()