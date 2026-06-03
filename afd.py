import graphviz


def afd_identificador():
    dot = graphviz.Digraph("AFD_Identificador")
    dot.attr(rankdir="LR")
    dot.attr("node", shape="circle")

    dot.node("inicio", "", shape="point")
    dot.node("q0", "q0")
    dot.node("q1", "q1\nID", shape="doublecircle")

    dot.edge("inicio", "q0")
    dot.edge("q0", "q1", "letra")
    dot.edge("q1", "q1", "letra | dígito")

    return dot


def afd_numero():
    dot = graphviz.Digraph("AFD_Numero")
    dot.attr(rankdir="LR")
    dot.attr("node", shape="circle")

    dot.node("inicio", "", shape="point")
    dot.node("q0", "q0")
    dot.node("q1", "q1\nNUM", shape="doublecircle")

    dot.edge("inicio", "q0")
    dot.edge("q0", "q1", "dígito")
    dot.edge("q1", "q1", "dígito")

    return dot


def afd_palabras_reservadas():
    dot = graphviz.Digraph("AFD_Palabras_Reservadas")
    dot.attr(rankdir="LR")
    dot.attr("node", shape="circle")

    dot.node("inicio", "", shape="point")
    dot.node("q0", "q0")
    dot.node("q1", "q1\nPR", shape="doublecircle")

    dot.edge("inicio", "q0")
    dot.edge("q0", "q1", "let | print | if | while")

    return dot


def afd_operadores():
    dot = graphviz.Digraph("AFD_Operadores")
    dot.attr(rankdir="LR")
    dot.attr("node", shape="circle")

    dot.node("inicio", "", shape="point")
    dot.node("q0", "q0")
    dot.node("q1", "q1\nOP", shape="doublecircle")

    dot.edge("inicio", "q0")
    dot.edge("q0", "q1", "= | + | - | > | <")

    return dot


def afd_delimitadores():
    dot = graphviz.Digraph("AFD_Delimitadores")
    dot.attr(rankdir="LR")
    dot.attr("node", shape="circle")

    dot.node("inicio", "", shape="point")
    dot.node("q0", "q0")
    dot.node("q1", "q1\nDEL", shape="doublecircle")

    dot.edge("inicio", "q0")
    dot.edge("q0", "q1", "; | ( | ) | { | }")

    return dot


def obtener_afds():
    return {
        "AFD Identificadores": afd_identificador(),
        "AFD Números": afd_numero(),
        "AFD Palabras reservadas": afd_palabras_reservadas(),
        "AFD Operadores": afd_operadores(),
        "AFD Delimitadores": afd_delimitadores(),
    }
