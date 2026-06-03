import graphviz


def conway_programa():
    dot = graphviz.Digraph("Conway_Programa")
    dot.attr(rankdir="LR")
    dot.attr("node", shape="box", style="rounded")

    dot.node("i", "Inicio", shape="circle")
    dot.node("l", "<stmt_list>")
    dot.node("f", "Fin", shape="doublecircle")

    dot.edge("i", "l")
    dot.edge("l", "f")

    return dot


def conway_lista_sentencias():
    dot = graphviz.Digraph("Conway_Lista_Sentencias")
    dot.attr(rankdir="LR")
    dot.attr("node", shape="box", style="rounded")

    dot.node("i", "Inicio", shape="circle")
    dot.node("s", "<stmt>")
    dot.node("f", "Fin", shape="doublecircle")

    dot.edge("i", "s")
    dot.edge("s", "s", label="repetir 0 o más")
    dot.edge("i", "f", label="ε")
    dot.edge("s", "f")

    return dot


def conway_sentencia():
    dot = graphviz.Digraph("Conway_Sentencia")
    dot.attr(rankdir="LR")
    dot.attr("node", shape="box", style="rounded")

    dot.node("i", "Inicio", shape="circle")
    dot.node("f", "Fin", shape="doublecircle")

    # let id = E ;
    dot.node("let", "let")
    dot.node("id1", "id")
    dot.node("eq", "=")
    dot.node("e1", "<expr>")
    dot.node("sc1", ";")

    dot.edge("i", "let")
    dot.edge("let", "id1")
    dot.edge("id1", "eq")
    dot.edge("eq", "e1")
    dot.edge("e1", "sc1")
    dot.edge("sc1", "f")

    # print ( E ) ;
    dot.node("print", "print")
    dot.node("lp1", "(")
    dot.node("e2", "<expr>")
    dot.node("rp1", ")")
    dot.node("sc2", ";")

    dot.edge("i", "print")
    dot.edge("print", "lp1")
    dot.edge("lp1", "e2")
    dot.edge("e2", "rp1")
    dot.edge("rp1", "sc2")
    dot.edge("sc2", "f")

    # if ( E ) { L }
    dot.node("if", "if")
    dot.node("lp2", "(")
    dot.node("e3", "<expr>")
    dot.node("rp2", ")")
    dot.node("lb1", "{")
    dot.node("l1", "<stmt_list>")
    dot.node("rb1", "}")

    dot.edge("i", "if")
    dot.edge("if", "lp2")
    dot.edge("lp2", "e3")
    dot.edge("e3", "rp2")
    dot.edge("rp2", "lb1")
    dot.edge("lb1", "l1")
    dot.edge("l1", "rb1")
    dot.edge("rb1", "f")

    # while ( E ) { L }
    dot.node("while", "while")
    dot.node("lp3", "(")
    dot.node("e4", "<expr>")
    dot.node("rp3", ")")
    dot.node("lb2", "{")
    dot.node("l2", "<stmt_list>")
    dot.node("rb2", "}")

    dot.edge("i", "while")
    dot.edge("while", "lp3")
    dot.edge("lp3", "e4")
    dot.edge("e4", "rp3")
    dot.edge("rp3", "lb2")
    dot.edge("lb2", "l2")
    dot.edge("l2", "rb2")
    dot.edge("rb2", "f")

    return dot


def conway_expresion():
    dot = graphviz.Digraph("Conway_Expresion")
    dot.attr(rankdir="LR")
    dot.attr("node", shape="box", style="rounded")

    dot.node("i", "Inicio", shape="circle")
    dot.node("t", "<term>")
    dot.node("op", ">, <, +, -")
    dot.node("t2", "<term>")
    dot.node("f", "Fin", shape="doublecircle")

    dot.edge("i", "t")
    dot.edge("t", "f", label="ε")
    dot.edge("t", "op")
    dot.edge("op", "t2")
    dot.edge("t2", "f")

    return dot


def conway_termino():
    dot = graphviz.Digraph("Conway_Termino")
    dot.attr(rankdir="LR")
    dot.attr("node", shape="box", style="rounded")

    dot.node("i", "Inicio", shape="circle")
    dot.node("id", "id")
    dot.node("num", "num")
    dot.node("f", "Fin", shape="doublecircle")

    dot.edge("i", "id")
    dot.edge("id", "f")

    dot.edge("i", "num")
    dot.edge("num", "f")

    return dot


def obtener_conway():
    return {
        "Conway <program>": conway_programa(),
        "Conway <stmt_list>": conway_lista_sentencias(),
        "Conway <stmt>": conway_sentencia(),
        "Conway <expr>": conway_expresion(),
        "Conway <term>": conway_termino()
    }