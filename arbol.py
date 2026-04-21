from graphviz import Digraph
import re

class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izq = None
        self.der = None

def es_operador(c):
    return c in "+-*/"

def prioridad(op):
    if op in "+-":
        return 1
    if op in "*/":
        return 2
    return 0

# 🔹 Separar números y operadores automáticamente
def tokenizar(exp):
    return re.findall(r'\d+|[()+\-*/]', exp)

# 🔹 Infijo a postfijo
def infijo_a_postfijo(tokens):
    pila = []
    salida = []

    for c in tokens:
        if c.isdigit():
            salida.append(c)
        elif c == "(":
            pila.append(c)
        elif c == ")":
            while pila and pila[-1] != "(":
                salida.append(pila.pop())
            pila.pop()
        else:
            while pila and prioridad(pila[-1]) >= prioridad(c):
                salida.append(pila.pop())
            pila.append(c)

    while pila:
        salida.append(pila.pop())

    return salida

# 🔹 Construir árbol
def construir_arbol(postfijo):
    pila = []

    for c in postfijo:
        nodo = Nodo(c)
        if es_operador(c):
            nodo.der = pila.pop()
            nodo.izq = pila.pop()
        pila.append(nodo)

    return pila[0]

# 🔹 Dibujar árbol
def dibujar_arbol(raiz):
    dot = Digraph()

    def recorrer(nodo):
        if nodo:
            dot.node(str(id(nodo)), nodo.valor)
            if nodo.izq:
                dot.edge(str(id(nodo)), str(id(nodo.izq)))
                recorrer(nodo.izq)
            if nodo.der:
                dot.edge(str(id(nodo)), str(id(nodo.der)))
                recorrer(nodo.der)

    recorrer(raiz)
    dot.render("arbol_expresion", view=True)

# ==========================
# 🔥 PROGRAMA PRINCIPAL
# ==========================

expresion = input("Ingresa una expresión (ej: 3*(9-3*4)): ")

tokens = tokenizar(expresion)
postfijo = infijo_a_postfijo(tokens)

print("Postfijo:", " ".join(postfijo))

arbol = construir_arbol(postfijo)
dibujar_arbol(arbol)