# grammar.py

# =========================
# GRAMÁTICA APPSCRIPT
# =========================

GRAMATICA = {
    "P": [["L"]],

    "L": [
        ["S", "L"],
        ["ε"]
    ],

    "S": [
        ["let", "id", "=", "E", ";"],
        ["print", "(", "E", ")", ";"],
        ["if", "(", "E", ")", "{", "L", "}"],
        ["while", "(", "E", ")", "{", "L", "}"]
    ],

    "E": [["T", "E'"]],

    "E'": [
        ["+", "T", "E'"],
        ["-", "T", "E'"],
        [">", "T"],
        ["<", "T"],
        ["ε"]
    ],

    "T": [
        ["id"],
        ["num"]
    ]
}


SIMBOLO_INICIAL = "P"

NO_TERMINALES = list(GRAMATICA.keys())

TERMINALES = [
    "let", "print", "if", "while",
    "id", "num",
    "=", "+", "-", ">", "<",
    ";", "(", ")", "{", "}", "$"
]


# =========================
# BNF
# =========================

BNF = """
<program> ::= <stmt_list>

<stmt_list> ::= <stmt> <stmt_list>
              | ""

<stmt> ::= "let" "id" "=" <expr> ";"
         | "print" "(" <expr> ")" ";"
         | "if" "(" <expr> ")" "{" <stmt_list> "}"
         | "while" "(" <expr> ")" "{" <stmt_list> "}"

<expr> ::= <term> <expr_prime>

<expr_prime> ::= "+" <term> <expr_prime>
               | "-" <term> <expr_prime>
               | ">" <term>
               | "<" <term>
               | ""

<term> ::= "id"
         | "num"
"""


# =========================
# INFORMACIÓN DEL LENGUAJE
# =========================

PALABRAS_RESERVADAS = ["let", "print", "if", "while"]

OPERADORES = ["=", "+", "-", ">", "<"]

DELIMITADORES = [";", "(", ")", "{", "}"]

CATEGORIAS_LEXICAS = {
    "Palabras reservadas": PALABRAS_RESERVADAS,
    "Identificadores": ["id"],
    "Números": ["num"],
    "Operadores": OPERADORES,
    "Delimitadores": DELIMITADORES
}


def obtener_gramatica_texto():
    texto = ""

    for no_terminal, producciones in GRAMATICA.items():
        reglas = []

        for produccion in producciones:
            reglas.append(" ".join(produccion))

        texto += f"{no_terminal} -> {' | '.join(reglas)}\n"

    return texto


def obtener_bnf():
    return BNF


def obtener_categorias_lexicas():
    return CATEGORIAS_LEXICAS