import re

from grammar import PALABRAS_RESERVADAS as PR_GRAMATICA, OPERADORES as OP_GRAMATICA


PALABRAS_RESERVADAS = {palabra: f"PR_{palabra.upper()}" for palabra in PR_GRAMATICA}

OPERADORES = {
    op: f"OP_{nombre}"
    for op, nombre in {
        "=": "ASSIGN",
        "+": "PLUS",
        "-": "MINUS",
        ">": "GT",
        "<": "LT",
    }.items()
    if op in OP_GRAMATICA
}

DELIMITADORES = {
    ";": "DEL_SEMICOLON",
    "(": "DEL_LPAREN",
    ")": "DEL_RPAREN",
    "{": "DEL_LBRACE",
    "}": "DEL_RBRACE",
}

PATRON = (
    r"let|print|if|while|"
    r"[a-zA-Z][a-zA-Z0-9]*|"
    r"\d+|"
    r"[=+\-><]|"
    r"[;(){}]"
)


def _clasificar_lexema(lexema, numero_linea, tokens, tabla_simbolos):
    if lexema in PALABRAS_RESERVADAS:
        tokens.append({
            "Lexema": lexema,
            "Token": PALABRAS_RESERVADAS[lexema],
            "Linea": numero_linea,
        })
        return None

    if lexema in OPERADORES:
        tokens.append({
            "Lexema": lexema,
            "Token": OPERADORES[lexema],
            "Linea": numero_linea,
        })
        return None

    if lexema in DELIMITADORES:
        tokens.append({
            "Lexema": lexema,
            "Token": DELIMITADORES[lexema],
            "Linea": numero_linea,
        })
        return None

    if re.fullmatch(r"\d+", lexema):
        tokens.append({
            "Lexema": lexema,
            "Token": "NUM",
            "Linea": numero_linea,
        })
        return None

    if re.fullmatch(r"[a-zA-Z][a-zA-Z0-9]*", lexema):
        tokens.append({
            "Lexema": lexema,
            "Token": "ID",
            "Linea": numero_linea,
        })
        if lexema not in tabla_simbolos:
            tabla_simbolos[lexema] = {
                "Tipo": "Variable",
                "Primera_Linea": numero_linea,
            }
        return None

    return lexema


def analizar_lexico(codigo):
    tokens = []
    tabla_simbolos = {}
    errores = []
    lineas = codigo.split("\n")

    for numero_linea, linea in enumerate(lineas, start=1):
        posicion = 0

        for lexema in re.findall(PATRON, linea):
            inicio = linea.find(lexema, posicion)
            if inicio > posicion:
                invalidos = linea[posicion:inicio]
                if invalidos.strip():
                    errores.append({
                        "tipo": "Léxico",
                        "linea": numero_linea,
                        "descripcion": f"Símbolos inválidos: {invalidos!r}",
                    })

            no_reconocido = _clasificar_lexema(
                lexema, numero_linea, tokens, tabla_simbolos
            )
            if no_reconocido:
                errores.append({
                    "tipo": "Léxico",
                    "linea": numero_linea,
                    "descripcion": f"Lexema no reconocido: {no_reconocido!r}",
                })

            posicion = inicio + len(lexema)

        if posicion < len(linea) and linea[posicion:].strip():
            errores.append({
                "tipo": "Léxico",
                "linea": numero_linea,
                "descripcion": f"Símbolos inválidos al final: {linea[posicion:]!r}",
            })

    return tokens, tabla_simbolos, errores, len(lineas)
