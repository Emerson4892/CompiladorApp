# mdd.py

import graphviz


def obtener_mdd():
    dot = graphviz.Digraph("MDD_AppScript")
    dot.attr(rankdir="LR")
    dot.attr("node", shape="circle")

    dot.node("inicio", "", shape="point")
    dot.node("q0", "q0\nInicio")

    dot.node("q1", "q1\nID / PR", shape="doublecircle")
    dot.node("q2", "q2\nNUM", shape="doublecircle")
    dot.node("q3", "q3\nOP", shape="doublecircle")
    dot.node("q4", "q4\nDEL", shape="doublecircle")

    dot.edge("inicio", "q0")

    dot.edge("q0", "q1", "letra")
    dot.edge("q1", "q1", "letra | dígito")

    dot.edge("q0", "q2", "dígito")
    dot.edge("q2", "q2", "dígito")

    dot.edge("q0", "q3", "= | + | - | > | <")

    dot.edge("q0", "q4", "; | ( | ) | { | }")

    return dot