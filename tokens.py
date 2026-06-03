from grammar import PALABRAS_RESERVADAS, OPERADORES, DELIMITADORES


def obtener_tokens():
    return {
        "Palabras reservadas": {
            palabra: f"PR_{palabra.upper()}"
            for palabra in PALABRAS_RESERVADAS
        },
        "Identificadores": {
            "id": "Secuencia que inicia con letra, seguida de letras o dígitos"
        },
        "Números": {
            "num": "Secuencia de uno o más dígitos"
        },
        "Operadores": {
            op: f"OP_{nombre}"
            for op, nombre in {
                "=": "ASSIGN",
                "+": "PLUS",
                "-": "MINUS",
                ">": "GT",
                "<": "LT",
            }.items()
            if op in OPERADORES
        },
        "Delimitadores": {
            sim: f"DEL_{nombre}"
            for sim, nombre in {
                ";": "SEMICOLON",
                "(": "LPAREN",
                ")": "RPAREN",
                "{": "LBRACE",
                "}": "RBRACE",
            }.items()
            if sim in DELIMITADORES
        },
    }
