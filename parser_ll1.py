# parser_ll1.py

import graphviz


class Nodo:
    def __init__(self, nombre):
        self.nombre = nombre
        self.hijos = []


def normalizar_tokens(tokens):
    resultado = []

    for token in tokens:
        tipo = token["Token"]

        if tipo.startswith("PR_"):
            resultado.append(token["Lexema"])
        elif tipo == "ID":
            resultado.append("id")
        elif tipo == "NUM":
            resultado.append("num")
        elif tipo.startswith("OP_"):
            resultado.append(token["Lexema"])
        elif tipo.startswith("DEL_"):
            resultado.append(token["Lexema"])

    resultado.append("$")
    return resultado


def analizar_sintactico(tokens):
    entrada = normalizar_tokens(tokens)
    posicion = 0
    errores = []

    def actual():
        if posicion < len(entrada):
            return entrada[posicion]
        return "$"

    def avanzar():
        nonlocal posicion
        posicion += 1

    def error(esperado):
        linea = tokens[posicion]["Linea"] if posicion < len(tokens) else tokens[-1]["Linea"]
        errores.append({
            "tipo": "Sintáctico",
            "linea": linea,
            "descripcion": f"Se esperaba {esperado}, pero se encontró '{actual()}'."
        })

    def match(simbolo):
        if actual() == simbolo:
            nodo = Nodo(simbolo)
            avanzar()
            return nodo
        else:
            error(simbolo)
            return Nodo(f"ERROR({simbolo})")

    def P():
        nodo = Nodo("P")
        nodo.hijos.append(L())
        return nodo

    def L():
        nodo = Nodo("L")

        if actual() in ["let", "print", "if", "while"]:
            nodo.hijos.append(S())
            nodo.hijos.append(L())
        elif actual() in ["}", "$"]:
            nodo.hijos.append(Nodo("ε"))
        else:
            error("let, print, if, while, } o $")
            avanzar()

        return nodo

    def S():
        nodo = Nodo("S")

        if actual() == "let":
            nodo.hijos.append(match("let"))
            nodo.hijos.append(match("id"))
            nodo.hijos.append(match("="))
            nodo.hijos.append(E())
            nodo.hijos.append(match(";"))

        elif actual() == "print":
            nodo.hijos.append(match("print"))
            nodo.hijos.append(match("("))
            nodo.hijos.append(E())
            nodo.hijos.append(match(")"))
            nodo.hijos.append(match(";"))

        elif actual() == "if":
            nodo.hijos.append(match("if"))
            nodo.hijos.append(match("("))
            nodo.hijos.append(E())
            nodo.hijos.append(match(")"))
            nodo.hijos.append(match("{"))
            nodo.hijos.append(L())
            nodo.hijos.append(match("}"))

        elif actual() == "while":
            nodo.hijos.append(match("while"))
            nodo.hijos.append(match("("))
            nodo.hijos.append(E())
            nodo.hijos.append(match(")"))
            nodo.hijos.append(match("{"))
            nodo.hijos.append(L())
            nodo.hijos.append(match("}"))

        else:
            error("sentencia válida")
            avanzar()

        return nodo

    def E():
        nodo = Nodo("E")
        nodo.hijos.append(T())
        nodo.hijos.append(EP())
        return nodo

    def EP():
        nodo = Nodo("E'")

        if actual() in ["+", "-", ">", "<"]:
            operador = actual()
            nodo.hijos.append(match(operador))
            nodo.hijos.append(T())

            if operador in ["+", "-"]:
                nodo.hijos.append(EP())

        elif actual() in [")", ";"]:
            nodo.hijos.append(Nodo("ε"))

        else:
            error("operador o cierre de expresión")
            avanzar()

        return nodo

    def T():
        nodo = Nodo("T")

        if actual() == "id":
            nodo.hijos.append(match("id"))
        elif actual() == "num":
            nodo.hijos.append(match("num"))
        else:
            error("id o num")
            avanzar()

        return nodo

    raiz = P()

    if actual() != "$":
        error("fin de entrada")

    return raiz, errores


def obtener_parser_ll1():
    dot = graphviz.Digraph("Parser_LL1")
    dot.attr(rankdir="TB")
    dot.attr("node", shape="box", style="rounded")

    producciones = [
        ("P", "L", "P → L"),
        ("L", "S", "L → S L"),
        ("L", "EpsL", "L → ε"),
        ("S", "Let", "S → let id = E ;"),
        ("S", "Print", "S → print ( E ) ;"),
        ("S", "If", "S → if ( E ) { L }"),
        ("S", "While", "S → while ( E ) { L }"),
        ("E", "T", "E → T E'"),
        ("E", "EP", ""),
        ("EP", "Ops", "E' → + T E' | - T E' | > T | < T | ε"),
        ("T", "Term", "T → id | num"),
    ]

    for origen, destino, etiqueta in producciones:
        dot.node(origen, origen)
        dot.edge(origen, destino, label=etiqueta)

    dot.node("EpsL", "ε", shape="plaintext")
    dot.node("Let", "let id = E ;", shape="plaintext")
    dot.node("Print", "print ( E ) ;", shape="plaintext")
    dot.node("If", "if ( E ) { L }", shape="plaintext")
    dot.node("While", "while ( E ) { L }", shape="plaintext")
    dot.node("Ops", "+ - > <", shape="plaintext")
    dot.node("Term", "id | num", shape="plaintext")

    return dot