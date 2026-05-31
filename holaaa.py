import turtle
import random
import time

numero_secreto = random.randint(1, 100)
intentos_max = 7
intentos = []
ganador = False

pantalla = turtle.Screen()
pantalla.title("Adivina el número 🎯")
pantalla.bgcolor("white")
pantalla.setup(width=600, height=400)

pincel = turtle.Turtle()
pincel.hideturtle()
pincel.speed(0)

def dibujar_barra(intento_num, total):
    pincel.clear()
    pincel.penup()
    pincel.goto(0, 150)
    pincel.color("black")
    pincel.write("Adivina el numero (1-100)", align="center",
                 font=("Arial", 16, "bold"))
    pincel.goto(-200, 50)
    pincel.pendown()
    pincel.color("gray")
    for _ in range(2):
        pincel.forward(400)
        pincel.left(90)
        pincel.forward(30)
        pincel.left(90)
    pincel.penup()
    proporcion = intento_num / total if total > 0 else 0
    ancho = int(400 * proporcion)
    if proporcion < 0.5:
        color_barra = "green"
    elif proporcion < 0.8:
        color_barra = "orange"
    else:
        color_barra = "red"
    if ancho > 0:
        pincel.goto(-200, 51)
        pincel.color(color_barra)
        pincel.begin_fill()
        for _ in range(2):
            pincel.forward(ancho)
            pincel.left(90)
            pincel.forward(28)
            pincel.left(90)
        pincel.end_fill()
    pincel.goto(0, 10)
    pincel.color("black")
    restantes = total - intento_num
    pincel.write(f"Intentos restantes: {restantes}", align="center",
                 font=("Arial", 13, "normal"))

def mostrar_historial():
    pincel.penup()
    pincel.goto(0, -30)
    pincel.color("dark gray")
    texto = "Intentos: " + ", ".join(str(x) for x in intentos)
    pincel.write(texto, align="center", font=("Arial", 11, "normal"))

def mostrar_pista(texto, color):
    pincel.penup()
    pincel.goto(0, -70)
    pincel.color(color)
    pincel.write(texto, align="center", font=("Arial", 13, "bold"))
    pantalla.update()       # 👈 fuerza que se dibuje en pantalla
    time.sleep(2.5)         # 👈 pausa 2.5 segundos para leer la pista

for turno in range(1, intentos_max + 1):
    dibujar_barra(turno - 1, intentos_max)
    mostrar_historial()

    respuesta = pantalla.numinput(
        f"Turno {turno} de {intentos_max}",
        "Cual es tu numero? (1-100):",
        minval=1, maxval=100
    )

    if respuesta is None:
        break

    numero = int(respuesta)
    intentos.append(numero)
    dibujar_barra(turno, intentos_max)
    mostrar_historial()

    if numero == numero_secreto:
        ganador = True
        mostrar_pista(f"Correcto! Era el {numero_secreto} - lo lograste en {turno} intentos!", "green")
        break
    elif numero < numero_secreto:
        diferencia = numero_secreto - numero
        if diferencia <= 10:
            mostrar_pista("Muy cerca! Un poco mas alto", "blue")
        else:
            mostrar_pista("Demasiado bajo, sube mas", "blue")
    else:
        diferencia = numero - numero_secreto
        if diferencia <= 10:
            mostrar_pista("Muy cerca! Un poco mas bajo", "red")
        else:
            mostrar_pista("Demasiado alto, baja mas", "red")

if not ganador:
    dibujar_barra(intentos_max, intentos_max)
    mostrar_historial()
    mostrar_pista(f"Se acabaron los intentos. Era el {numero_secreto}", "red")

turtle.done()