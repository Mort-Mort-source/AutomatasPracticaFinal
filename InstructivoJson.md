# 📜 Máquina de Turing: Alternancia de `1`s

Esta configuración de Máquina de Turing está diseñada para procesar cadenas compuestas por el símbolo `1`, verificando una **alternancia entre dos estados** (`q0` y `q1`) hasta llegar al final de la cinta.  
Dependiendo del número de símbolos `1`, la máquina **acepta o rechaza** la cadena.

---

## ⚙ Definición de la máquina

### **Estados**
- `q0` → Estado inicial.
- `q1` → Estado alterno.
- `q_accept` → Estado de aceptación.
- `q_reject` → Estado de rechazo.

---

### **Transiciones**
| Estado actual | Símbolo leído | Escribe | Dirección | Nuevo estado | Descripción |
|---------------|--------------|---------|-----------|--------------|-------------|
| `q0` | `1` | `1` | R | `q1` | Si está en `q0` y ve un `1`, se mueve a la derecha y cambia a `q1`. |
| `q0` | `B` | `B` | N | `q_accept` | Si está en `q0` y ve blanco (`B`), acepta la cadena (número **par** de `1`s). |
| `q1` | `1` | `1` | R | `q0` | Si está en `q1` y ve un `1`, se mueve a la derecha y cambia a `q0`. |
| `q1` | `B` | `B` | N | `q_reject` | Si está en `q1` y ve blanco (`B`), rechaza la cadena (número **impar** de `1`s). |

---

### **Posiciones gráficas de los estados**
- `q0`: (-1, 0)
- `q1`: (1, 0)
- `q_accept`: (0, 1)
- `q_reject`: (0, -1)

Esto controla la ubicación de cada nodo al dibujar el autómata.

---

## 🧠 Comportamiento de la máquina
La máquina:
1. Comienza en `q0`.
2. Lee `1`s alternando entre `q0` y `q1` en cada símbolo.
3. Cuando encuentra un `B` (fin de cadena):
   - Si está en `q0` → **acepta** (✅).
   - Si está en `q1` → **rechaza** (❌).

En otras palabras:
- **Acepta cadenas con cantidad par de `1`s**.
- **Rechaza cadenas con cantidad impar de `1`s**.

---

## 📌 Ejemplos de ejecución

| Cadena | Longitud de `1`s | Resultado |
|--------|------------------|-----------|
| *(vacía)* | 0 (par) | ✅ Aceptada |
| `1` | 1 (impar) | ❌ Rechazada |
| `11` | 2 (par) | ✅ Aceptada |
| `111` | 3 (impar) | ❌ Rechazada |
| `1111` | 4 (par) | ✅ Aceptada |

---

## 💡 Observaciones
- La máquina **no modifica** los símbolos `1` de la cinta (solo los lee).
- El símbolo `B` se considera el **blanco** que marca el final de la entrada.
- No hay transiciones para otros símbolos distintos a `1` o `B`.

---


# Máquina de Turing para cadenas que terminan en `ab`

## 📌 Descripción
Esta máquina de Turing acepta únicamente aquellas cadenas formadas por los símbolos `a` y `b` que **terminan en la secuencia `ab`**.  
Ejemplos aceptados:
- `ab`
- `aab`
- `aaab`
- `bab`

Ejemplos rechazados:
- `a`
- `b`
- `ba`
- `aaa`

---

## 🔹 Estados
- **q0**: Estado inicial. Lee el primer símbolo.
- **q1**: Estado intermedio cuando se ha visto una `a` que podría formar la secuencia final `ab`.
- **q2**: Estado que confirma que se ha leído un `b` después de una `a` justo antes del final.
- **q_accept**: Estado de aceptación.
- **q_reject**: Estado de rechazo.

---

## 🔹 Alfabeto
- **Símbolos de entrada**: `a`, `b`
- **Símbolo blanco**: `B` (representa el final de la cadena en la cinta)

---

## 🔹 Transiciones

| Estado | Símbolo leído | Símbolo escrito | Movimiento | Nuevo estado | Descripción |
|--------|--------------|----------------|------------|--------------|-------------|
| q0 | a | a | R | q1 | Encuentra una `a`, posible inicio de `ab` |
| q0 | b | b | R | q0 | Encuentra `b`, sigue buscando secuencia `ab` |
| q0 | B | B | N | q_reject | Llega al final sin encontrar `ab` |

| q1 | a | a | R | q1 | Mantiene en q1 mientras haya `a` |
| q1 | b | b | R | q2 | Encuentra `b` después de `a` |
| q1 | B | B | N | q_reject | Llega al final después de `a` sin `b` |

| q2 | a | a | N | q_reject | Después de `ab` no debe haber `a` |
| q2 | b | b | N | q_reject | Después de `ab` no debe haber `b` |
| q2 | B | B | N | q_accept | Fin de cinta justo después de `ab` |

---

## 🔹 Representación JSON
```json
{
  "estados": ["q0", "q1", "q2", "q_accept", "q_reject"],
  "estado_inicial": "q0",
  "estado_aceptacion": "q_accept",
  "estado_rechazo": "q_reject",
  "transiciones": {
    "(q0,a)": ["a", "R", "q1"],
    "(q0,b)": ["b", "R", "q0"],
    "(q0,B)": ["B", "N", "q_reject"],

    "(q1,a)": ["a", "R", "q1"],
    "(q1,b)": ["b", "R", "q2"],
    "(q1,B)": ["B", "N", "q_reject"],

    "(q2,a)": ["a", "N", "q_reject"],
    "(q2,b)": ["b", "N", "q_reject"],
    "(q2,B)": ["B", "N", "q_accept"]
  },
  "posiciones": {
    "q0": [-2, 0],
    "q1": [0, 1],
    "q2": [2, 1],
    "q_accept": [4, 0],
    "q_reject": [0, -2]
  }
}
```
## Funcionamiento paso a paso (ejemplo con aaab)
q0 lee a → va a q1

q1 lee a → se queda en q1

q1 lee a → se queda en q1

q1 lee b → va a q2

q2 lee B → acepta en q_accept

La cadena es aceptada.


# Máquina de Turing para sumar 1 a un número binario

## 📋 Descripción
Esta máquina de Turing toma un número binario y le suma 1.  
La operación se hace sobre la misma cinta, desplazándose hasta el final y aplicando la suma con acarreo.

---

## 🔹 Estados
- **q0**: Estado inicial. Avanza hacia la derecha hasta encontrar el símbolo blanco (`B`).
- **q1**: Estado de suma. Si encuentra `0`, lo cambia por `1` y termina (estado de aceptación).  
  Si encuentra `1`, lo cambia por `0` y continúa hacia la izquierda con acarreo.
- **q_accept**: Estado final de aceptación.
- **q_reject**: Estado de rechazo (no se usa mucho en este caso, solo si hay símbolos inválidos).

---

## 🔹 Alfabeto
- **Símbolos de entrada**: `0`, `1`
- **Símbolo blanco**: `B`

---

## 🔹 Lógica de transición
| Estado | Símbolo leído | Escribe | Mueve | Nuevo estado | Acción |
|--------|--------------|---------|-------|--------------|--------|
| q0 | 0 | 0 | R | q0 | Avanza a la derecha |
| q0 | 1 | 1 | R | q0 | Avanza a la derecha |
| q0 | B | B | L | q1 | Empieza la suma desde el último dígito |

| q1 | 0 | 1 | N | q_accept | Cambia 0 → 1 y termina |
| q1 | 1 | 0 | L | q1 | Cambia 1 → 0 y sigue el acarreo |
| q1 | B | 1 | N | q_accept | Acarreo final, añade un 1 al inicio |

---

## 🔹 JSON de la máquina
```json
{
  "estados": ["q0", "q1", "q_accept", "q_reject"],
  "estado_inicial": "q0",
  "estado_aceptacion": "q_accept",
  "estado_rechazo": "q_reject",
  "transiciones": {
    "(q0,0)": ["0", "R", "q0"],
    "(q0,1)": ["1", "R", "q0"],
    "(q0,B)": ["B", "L", "q1"],

    "(q1,0)": ["1", "N", "q_accept"],
    "(q1,1)": ["0", "L", "q1"],
    "(q1,B)": ["1", "N", "q_accept"]
  },
  "posiciones": {
    "q0": [-2, 0],
    "q1": [0, 0],
    "q_accept": [2, 0],
    "q_reject": [0, -2]
  }
}
```

## Ejemplo de ejecución: 1011
q0 lee 1 → avanza a la derecha.

q0 lee 0 → avanza.

q0 lee 1 → avanza.

q0 lee 1 → avanza.

q0 lee B → va a q1 moviéndose a la izquierda.

q1 lee 1 → lo cambia a 0 y sigue a la izquierda (acarreo).

q1 lee 1 → lo cambia a 0 y sigue.

q1 lee 0 → lo cambia a 1 y pasa a q_accept.

Resultado en cinta: 1100

✅ Operación completada.