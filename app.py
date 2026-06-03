import streamlit as st
import graphviz
import pandas as pd

from lexer import analizar_lexico
from parser_ll1 import analizar_sintactico
from afd import obtener_afds
from conway import obtener_conway
from tokens import obtener_tokens
from mdd import obtener_mdd
from grammar import obtener_gramatica_texto, obtener_bnf, obtener_categorias_lexicas
from first_follow import obtener_first, obtener_follow, obtener_tabla_ll1


CODIGO_EJEMPLO = """let x = 5 ;
if ( x > 2 ) {
    print ( x ) ;
}"""


st.set_page_config(
    page_title="AppScript Compiler",
    page_icon="",
    layout="wide",
)

if "codigo" not in st.session_state:
    st.session_state.codigo = ""

if "analisis" not in st.session_state:
    st.session_state.analisis = None


def dibujar_arbol(nodo):
    dot = graphviz.Digraph("Arbol_Sintactico")
    dot.attr(rankdir="TB")
    dot.attr("node", shape="box", style="rounded,filled", fillcolor="lightblue")

    contador = [0]

    def recorrer(n):
        nodo_id = f"n{contador[0]}"
        contador[0] += 1
        dot.node(nodo_id, str(n.nombre))
        for hijo in n.hijos:
            hijo_id = recorrer(hijo)
            dot.edge(nodo_id, hijo_id)
        return nodo_id

    recorrer(nodo)
    return dot


def mostrar_diagramas(diagramas):
    for nombre, dot in diagramas.items():
        st.markdown(f"**{nombre}**")
        st.graphviz_chart(dot)


st.title("AppScript Compiler")
st.markdown(
    "Compilador educativo del lenguaje **AppScript**. "
    "Ingresa código fuente, ejecuta el análisis léxico y sintáctico, "
    "y consulta los resultados en las pestañas inferiores."
)

if st.button("Cargar ejemplo"):
    st.session_state.codigo = CODIGO_EJEMPLO

codigo_usuario = st.text_area(
    "Código fuente AppScript",
    key="codigo",
    height=220,
    placeholder="Escribe tu código aquí o pulsa «Cargar ejemplo»…",
)

col_analisis, _ = st.columns([1, 5])

with col_analisis:
    iniciar = st.button("Iniciar análisis", type="primary", use_container_width=True)

if iniciar:
    if not codigo_usuario.strip():
        st.warning("Debe ingresar código fuente.")
    else:
        tokens, tabla_simbolos, err_lexicos, total_lineas = analizar_lexico(
            codigo_usuario
        )

        raiz_arbol = None
        err_sintacticos = []

        if not err_lexicos:
            raiz_arbol, err_sintacticos = analizar_sintactico(tokens)

        st.session_state.analisis = {
            "tokens": tokens,
            "tabla_simbolos": tabla_simbolos,
            "err_lexicos": err_lexicos,
            "err_sintacticos": err_sintacticos,
            "errores_totales": err_lexicos + err_sintacticos,
            "raiz_arbol": raiz_arbol,
            "total_lineas": total_lineas,
        }

if st.session_state.analisis:
    datos = st.session_state.analisis
    st.divider()
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Líneas", datos["total_lineas"])
    c2.metric("Tokens", len(datos["tokens"]))
    c3.metric("Identificadores", len(datos["tabla_simbolos"]))
    c4.metric("Errores", len(datos["errores_totales"]))

st.divider()

(
    tab_tokens,
    tab_simbolos,
    tab_errores,
    tab_arbol,
    tab_afd,
    tab_mdd,
    tab_conway,
    tab_first_follow,
    tab_ll1,
    tab_docs,
) = st.tabs([
    "Tokens",
    "Tabla de símbolos",
    "Errores",
    "Árbol sintáctico",
    "AFD",
    "MDD",
    "Conway",
    "FIRST / FOLLOW",
    "Tabla LL(1)",
    "Documentación",
])

with tab_tokens:
    st.subheader("Listado de tokens")
    if st.session_state.analisis:
        tokens = st.session_state.analisis["tokens"]
        if tokens:
            st.dataframe(tokens, use_container_width=True)
        else:
            st.info("No se generaron tokens.")
    else:
        st.info("Ejecuta «Iniciar análisis» para ver los tokens generados.")

with tab_simbolos:
    st.subheader("Tabla de símbolos")
    if st.session_state.analisis:
        tabla = st.session_state.analisis["tabla_simbolos"]
        if tabla:
            incluir_valor = any("Valor" in info for info in tabla.values())

            filas = []
            for identificador, info in tabla.items():
                fila = {
                    "Identificador": identificador,
                    "Tipo": info.get("Tipo", ""),
                    "Línea": info.get("Primera_Linea", ""),
                }
                if incluir_valor:
                    fila["Valor"] = info.get("Valor", "")
                filas.append(fila)

            columnas = ["Identificador", "Tipo", "Línea"]
            if incluir_valor:
                columnas.append("Valor")

            df_simbolos = pd.DataFrame(filas, columns=columnas)
            st.dataframe(df_simbolos, use_container_width=True, hide_index=True)
        else:
            st.info("No hay identificadores en el código analizado.")
    else:
        st.info("Ejecuta «Iniciar análisis» para ver la tabla de símbolos.")

with tab_errores:
    st.subheader("Errores encontrados")
    if st.session_state.analisis:
        errores = st.session_state.analisis["errores_totales"]
        if errores:
            for error in errores:
                st.error(
                    f"[{error['tipo']}] Línea {error['linea']}: {error['descripcion']}"
                )
        else:
            st.success("No se encontraron errores léxicos ni sintácticos.")
    else:
        st.info("Ejecuta «Iniciar análisis» para revisar los errores.")

with tab_arbol:
    st.subheader("Árbol sintáctico")
    if st.session_state.analisis:
        datos = st.session_state.analisis
        if datos["raiz_arbol"] and not datos["err_sintacticos"]:
            st.graphviz_chart(dibujar_arbol(datos["raiz_arbol"]))
        elif datos["err_sintacticos"]:
            st.warning("No se puede generar el árbol por errores sintácticos.")
        elif datos["err_lexicos"]:
            st.warning("No se puede generar el árbol por errores léxicos.")
        else:
            st.info("No hay árbol disponible para este código.")
    else:
        st.info("Ejecuta «Iniciar análisis» para generar el árbol sintáctico.")

with tab_afd:
    st.subheader("Autómatas finitos deterministas (AFD)")
    mostrar_diagramas(obtener_afds())

with tab_mdd:
    st.subheader("Máquina discriminadora determinista (MDD)")
    st.graphviz_chart(obtener_mdd())

with tab_conway:
    st.subheader("Diagramas de Conway")
    mostrar_diagramas(obtener_conway())

with tab_first_follow:
    st.subheader("Conjuntos FIRST y FOLLOW")
    col_first, col_follow = st.columns(2)
    with col_first:
        st.markdown("**FIRST**")
        st.json(obtener_first())
    with col_follow:
        st.markdown("**FOLLOW**")
        st.json(obtener_follow())

with tab_ll1:
    st.subheader("Tabla predictiva LL(1)")
    st.dataframe(pd.DataFrame(obtener_tabla_ll1()), use_container_width=True)

with tab_docs:
    st.subheader("Documentación del lenguaje AppScript")

    st.markdown("#### Gramática")
    st.code(obtener_gramatica_texto(), language="text")

    st.markdown("#### BNF")
    st.code(obtener_bnf(), language="bnf")

    st.markdown("#### Categorías léxicas")
    st.json(obtener_categorias_lexicas())

    st.markdown("#### Definición formal de tokens")
    st.json(obtener_tokens())
