# first_follow.py

def obtener_primeros():
    return {
        "P": ["let", "print", "if", "while"],
        "L": ["let", "print", "if", "while", "ε"],
        "S": ["let", "print", "if", "while"],
        "E": ["id", "num"],
        "E'": ["+", "-", ">", "<", "ε"],
        "T": ["id", "num"]
    }


def obtener_siguientes():
    return {
        "P": ["$"],
        "L": ["$", "}"],
        "S": ["let", "print", "if", "while", "$", "}"],
        "E": [")", ";"],
        "E'": [")", ";"],
        "T": ["+", "-", ">", "<", ")", ";"]
    }


def obtener_tabla_ll1():
    return [
        {
            "No Terminal": "P",
            "let": "P → L",
            "print": "P → L",
            "if": "P → L",
            "while": "P → L"
        },
        {
            "No Terminal": "L",
            "let": "L → S L",
            "print": "L → S L",
            "if": "L → S L",
            "while": "L → S L",
            "}": "L → ε",
            "$": "L → ε"
        },
        {
            "No Terminal": "S",
            "let": "S → let id = E ;",
            "print": "S → print ( E ) ;",
            "if": "S → if ( E ) { L }",
            "while": "S → while ( E ) { L }"
        },
        {
            "No Terminal": "E",
            "id": "E → T E'",
            "num": "E → T E'"
        },
        {
            "No Terminal": "E'",
            "+": "E' → + T E'",
            "-": "E' → - T E'",
            ">": "E' → > T",
            "<": "E' → < T",
            ";": "E' → ε",
            ")": "E' → ε"
        },
        {
            "No Terminal": "T",
            "id": "T → id",
            "num": "T → num"
        }
    ]


obtener_first = obtener_primeros
obtener_follow = obtener_siguientes