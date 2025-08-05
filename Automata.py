import matplotlib.pyplot as plt
import networkx as nx
import time

# ------------------------
# 1. Definición del autómata
# ------------------------
estados = ["q0", "q1", "q2"]
estado_inicial = "q0"
estados_finales = ["q2"]

# Diccionario de transiciones: (estado, símbolo) -> nuevo_estado
transiciones = {
    ("q0", "a"): "q1",
    ("q0", "b"): "q0",
    ("q1", "a"): "q1",
    ("q1", "b"): "q2",
    ("q2", "a"): "q1",
    ("q2", "b"): "q0"
}

# ------------------------
# 2. Posiciones fijas para el dibujo
# ------------------------
pos = {
    "q0": (-1, 0),
    "q1": (0, 1),
    "q2": (1, 0)
}

# ------------------------
# 3. Función para dibujar resaltando el estado y la transición actual
# ------------------------
def dibujar_automata(estado_actual, transicion_actual=None, paso=0, simbolo=None):
    G = nx.DiGraph()

    # Agregar nodos y transiciones
    for (origen, s), destino in transiciones.items():
        G.add_edge(origen, destino, label=s)

    # Colores de nodos
    colores = []
    for e in estados:
        if e == estado_actual:
            colores.append("limegreen")  # Estado actual
        elif e in estados_finales:
            colores.append("lightcoral")  # Estado final
        else:
            colores.append("skyblue")  # Normal

    # Colores de aristas
    colores_aristas = []
    for u, v in G.edges():
        etiqueta = G[u][v]['label']
        if transicion_actual == (u, etiqueta, v):
            colores_aristas.append("orange")  # Resaltar transición usada
        else:
            colores_aristas.append("black")

    plt.clf()
    nx.draw(G, pos, with_labels=True, node_color=colores, node_size=2000,
            font_size=12, font_weight="bold", edge_color=colores_aristas, width=2)
    nx.draw_networkx_edge_labels(G, pos, edge_labels=nx.get_edge_attributes(G, 'label'))

    titulo = f"Paso {paso} - Estado actual: {estado_actual}"
    if simbolo is not None:
        titulo += f" | Leyendo: '{simbolo}'"
    plt.title(titulo)

    plt.pause(1)  # Pausa de 1 segundo

# ------------------------
# 4. Función para procesar una cadena con animación
# ------------------------
def procesar_cadena(cadena):
    estado_actual = estado_inicial
    dibujar_automata(estado_actual, paso=0)

    for i, simbolo in enumerate(cadena, start=1):
        nuevo_estado = transiciones.get((estado_actual, simbolo))
        if nuevo_estado:
            transicion = (estado_actual, simbolo, nuevo_estado)
            estado_actual = nuevo_estado
        else:
            print(f"⚠ No hay transición para ({estado_actual}, '{simbolo}')")
            transicion = None
        dibujar_automata(estado_actual, transicion, paso=i, simbolo=simbolo)

    # Resultado final
    if estado_actual in estados_finales:
        print(f"✅ La cadena '{cadena}' es aceptada.")
    else:
        print(f"❌ La cadena '{cadena}' NO es aceptada.")

# ------------------------
# 5. Ejecución interactiva
# ------------------------
plt.ion()  # Modo interactivo
cadena_usuario = input("Introduce la cadena a evaluar: ")
procesar_cadena(cadena_usuario)
plt.ioff()
plt.show()
