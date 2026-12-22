# Simulación del sistema solar <33

Este programa pinta el Sol y los planetas dando vueltas, cada uno con su nombre. 
Y si te apetece, puedes meter un planeta inventado y decidir lo rápido que va.

## Qué hace?

- Dibuja el Sol, los 8 planetas, sus órbitas, el anillo de Saturno y unas estrellitas de fondo.
- Te deja añadir tu propio planeta, que va después de Neptuno para que no se choque.
- Lleva la cuenta de dónde está cada planeta y a qué velocidad va.
- Avanza a golpe de *ticks*, que son como los pasitos del tiempo.
- Te enseña los resultados por la consola y los guarda en un archivo.

## Qué necesitas

Python 3.6 o más nuevo. No hay que instalar nada raro: Usa `turtle`, que normalmente ya viene con Python.

## Cómo se arranca


python sistemasolar.py

Si no te va, prueba con `python3` o en mi caso `py`.

## Cómo se usa?

1. Te pide el nombre de tu planeta (15 letras como mucho). Si no quieres ninguno, dale a Enter.
2. Si le has puesto nombre, elige la velocidad, de 0.5 a 10.
3. Se abre la ventana y puedes ver los planetas.
4. Cuando te canses, cierra la ventana.
5. Por último, te saldrá una grafica con las velocidades y distancias.

## Teclas

Primero haz clic en la ventana, que si no, no te hace caso.

- **Espacio:** Pausa y sigue.
- **Flecha arriba:** Va el doble de rápido.
- **Flecha abajo:** Va la mitad de rápido.

## Los resultados

Al principio y cada 100 ticks sale una tabla con la posición (`x`, `y`) y la velocidad (`vx`, `vy`) de cada planeta. El Sol está en el centro, en el (0, 0).

La tabla se guarda en `resultados.txt`, y los nombres de los planetas en `planetas.txt`. (Ojo, que cada vez que ejecutas el programa se borra lo anterior).

## Cómo funciona por dentro

Cada planeta gira en su propio círculo, así que no se chocan. Cuanto más lejos del Sol, más despacio va (menos el tuyo, que va como tú digas). 
Para saber dónde está en cada momento se usan el seno y el coseno.

## Lo que no hace el programa

He tenido en cuenta que ni las distancias ni los tamaños son reales, las órbitas son círculos perfectos y no hay gravedad.
