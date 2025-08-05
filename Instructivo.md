# 🖥 Simulador de Máquina de Turing en Python

Este script implementa y visualiza la simulación de una **Máquina de Turing** utilizando las librerías `matplotlib` y `networkx`.  
La configuración de la máquina (estados, transiciones, posiciones, etc.) se carga desde un archivo **JSON** externo.

---

## 📂 Estructura del código

### 1. **Carga de configuración desde JSON**
Se lee el archivo `mt_config.json` que contiene:
- Lista de estados.
- Estado inicial, de aceptación y de rechazo.
- Posiciones gráficas de los estados para la visualización.
- Transiciones, en el formato `((estado, símbolo_lectura) → (nuevo_símbolo, dirección, nuevo_estado))`.

```python
with open("mt_config.json", "r") as f:
    config = json.load(f)
```
## 2. Función dibujar_automata
Dibuja el grafo dirigido que representa la máquina:

Los nodos son los estados.

Las aristas incluyen etiquetas con el formato:
símbolo_actual → símbolo_nuevo, dirección.

Colores:

Verde: Estado actual.

Azul claro: Estado de aceptación.

Rojo claro: Estado de rechazo.

Celeste: Estado normal.

La arista activa se pinta naranja.

```python
# ------------------------
# Función para dibujar el autómata
# ------------------------
def dibujar_automata(estado_actual, transicion_actual=None):
    G = nx.DiGraph()

    for (origen, simbolo), (nuevo_simbolo, dir_, destino) in transiciones.items():
        etiqueta = f"{simbolo}→{nuevo_simbolo},{dir_}"
        G.add_edge(origen, destino, label=etiqueta)

    colores_nodos = []
    for e in estados:
        if e == estado_actual:
            colores_nodos.append("limegreen")
        elif e == estado_aceptacion:
            colores_nodos.append("lightblue")
        elif e == estado_rechazo:
            colores_nodos.append("lightcoral")
        else:
            colores_nodos.append("skyblue")

    colores_aristas = []
    for u, v in G.edges():
        etiqueta = G[u][v]['label']
        if transicion_actual and (u == transicion_actual[0] and v == transicion_actual[2] and etiqueta.startswith(transicion_actual[1])):
            colores_aristas.append("orange")
        else:
            colores_aristas.append("black")

    nx.draw(G, pos_estados, with_labels=True, node_color=colores_nodos, node_size=2000,
            font_size=10, font_weight="bold", edge_color=colores_aristas, width=2)
    nx.draw_networkx_edge_labels(G, pos_estados, edge_labels=nx.get_edge_attributes(G, 'label'))
```
## 3. Función dibujar_cinta
Muestra el contenido actual de la cinta siempre visible en la parte inferior de la figura, sin depender de las coordenadas del grafo.
Se utiliza plt.figtext para posicionar el texto en coordenadas relativas a la ventana.
```python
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
```    

## 5. Ejecución interactiva
El programa solicita la cadena de entrada al usuario y llama a ejecutar():

```python
cadena = input("Introduce la cadena para la Máquina de Turing: ")
ejecutar(cadena)
```

