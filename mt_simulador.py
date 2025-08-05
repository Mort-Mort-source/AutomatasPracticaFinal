import matplotlib.pyplot as plt
import networkx as nx
import time
import json

# ------------------------
# Cargar configuración desde JSON
# ------------------------
with open("mt_AB.json", "r") as f:
    config = json.load(f)

estados = config["estados"]
estado_inicial = config["estado_inicial"]
estado_aceptacion = config["estado_aceptacion"]
estado_rechazo = config["estado_rechazo"]
pos_estados = {k: tuple(v) for k, v in config["posiciones"].items()}

# Convertir transiciones de string a tuplas
transiciones = {}
for clave, valor in config["transiciones"].items():
    clave_limpia = clave.strip("()").split(",")
    transiciones[(clave_limpia[0], clave_limpia[1])] = tuple(valor)

# ------------------------
# Función para dibujar el autómata
# ------------------------
def dibujar_automata(estado_actual, transicion_actual=None):
    G = nx.DiGraph()

    # Solo usar estados que tienen posición definida
    estados_validos = [e for e in estados if e in pos_estados]

    # Añadir nodos explícitamente para evitar problemas
    for estado in estados_validos:
        G.add_node(estado)

    # Añadir aristas solo si ambos nodos están en estados_validos
    for (origen, simbolo), (nuevo_simbolo, dir_, destino) in transiciones.items():
        if origen in estados_validos and destino in estados_validos:
            etiqueta = f"{simbolo}→{nuevo_simbolo},{dir_}"
            G.add_edge(origen, destino, label=etiqueta)

    # Construir lista de colores para nodos que se dibujan
    colores_nodos = []
    for e in estados_validos:
        if e == estado_actual:
            colores_nodos.append("limegreen")
        elif e == estado_aceptacion:
            colores_nodos.append("lightblue")
        elif e == estado_rechazo:
            colores_nodos.append("lightcoral")
        else:
            colores_nodos.append("skyblue")

    # Colores para aristas
    colores_aristas = []
    for u, v in G.edges():
        etiqueta = G[u][v]['label']
        if transicion_actual and (u == transicion_actual[0] and v == transicion_actual[2] and etiqueta.startswith(transicion_actual[1])):
            colores_aristas.append("orange")
        else:
            colores_aristas.append("black")

    nx.draw(G, {k: pos_estados[k] for k in estados_validos}, with_labels=True, node_color=colores_nodos, node_size=2000,
            font_size=10, font_weight="bold", edge_color=colores_aristas, width=2)
    nx.draw_networkx_edge_labels(G, {k: pos_estados[k] for k in estados_validos}, edge_labels=nx.get_edge_attributes(G, 'label'))

# ------------------------
# Función para mostrar la cinta
# ------------------------
def dibujar_cinta(cinta, cabeza):
    vista = ""
    for i, simbolo in enumerate(cinta):
        if i == cabeza:
            vista += f"[{simbolo}]"
        else:
            vista += f" {simbolo} "
    plt.figtext(
        0.5,  # X = centro
        0.02, # Y = muy abajo en la figura
        f"Cinta: {vista}",
        ha="center",
        fontsize=12,
        fontfamily="monospace"
    )


# ------------------------
# Simulación
# ------------------------
def ejecutar(cadena):
    cinta = list(cadena) + ["B"] * 10
    cabeza = 0
    estado = estado_inicial
    paso = 0

    plt.ion()

    while estado not in [estado_aceptacion, estado_rechazo]:
        plt.clf()
        simbolo_actual = cinta[cabeza]
        transicion = transiciones.get((estado, simbolo_actual))
        if not transicion:
            estado = estado_rechazo
            break

        nuevo_simbolo, direccion, nuevo_estado = transicion
        cinta[cabeza] = nuevo_simbolo
        transicion_actual = (estado, simbolo_actual, nuevo_estado)

        dibujar_automata(estado, transicion_actual)
        dibujar_cinta(cinta, cabeza)
        plt.title(f"Paso {paso} - Estado: {estado} | Leyendo: '{simbolo_actual}'")
        plt.pause(1)

        if direccion == "R":
            cabeza += 1
        elif direccion == "L":
            cabeza -= 1
        estado = nuevo_estado
        paso += 1

    plt.clf()
    dibujar_automata(estado)
    dibujar_cinta(cinta, cabeza)
    plt.title(f"Estado final: {estado}")
    plt.pause(2)
    plt.ioff()
    plt.show()

    if estado == estado_aceptacion:
        print("✅ Cadena aceptada")
    else:
        print("❌ Cadena rechazada")

# ------------------------
# Ejemplo de uso
# ------------------------
cadena = input("Introduce la cadena para la Máquina de Turing: ")
ejecutar(cadena)
