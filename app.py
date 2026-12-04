import urllib.parse
import streamlit as st
from PIL import Image

st.set_page_config(
    page_title="Cazador de Mercado — Gratis",
    page_icon="🔎",
    layout="wide",
)


def make_search_url(query: str) -> str:
    return "https://www.google.com/search?q=" + urllib.parse.quote_plus(query)


st.title("🔎 Cazador de Mercado (Versión Cero Costo)")
st.write(
    "Sube la foto de un objeto (por ejemplo, un molino de café) y genera al instante "
    "las búsquedas de **quiénes venden** y **quiénes buscan comprar**, en exactos y equivalentes."
)

uploaded = st.file_uploader("Sube o toma la foto del objeto", type=["jpg", "jpeg", "png", "webp"])

col_a, col_b, col_c = st.columns(3)
with col_a:
    objeto = st.text_input("Objeto principal", placeholder="Ej: molino de cafe de muelas")
with col_b:
    equivalente = st.text_input("Equivalente cercano", placeholder="Ej: moledor de granos electrico")
with col_c:
    ubicacion = st.text_input("Ciudad o zona (opcional)", placeholder="Ej: Dosquebradas / Pereira")

if uploaded is not None:
    st.image(uploaded, caption="Foto cargada", width=260)

if objeto.strip():
    loc = f" {ubicacion.strip()}" if ubicacion.strip() else ""
    obj = objeto.strip()
    eq = equivalente.strip() if equivalente.strip() else f"{obj} similar"

    st.divider()
    col_sell, col_buy = st.columns(2)

    with col_sell:
        st.markdown("## 🏷️ Quiénes venden")
        st.markdown("### Coincidencia exacta")
        q_v_exacto = f'"{obj}" (precio OR tienda OR comprar OR disponible OR envío){loc}'
        st.markdown(f"- [Buscar quienes venden **{obj}**{loc}]({make_search_url(q_v_exacto)})")
        st.code(q_v_exacto, language="text")

        st.markdown("### Equivalente cercano")
        q_v_eq = f'"{eq}" (precio OR tienda OR comprar OR disponible){loc}'
        st.markdown(f"- [Buscar quienes venden **{eq}**{loc}]({make_search_url(q_v_eq)})")
        st.code(q_v_eq, language="text")

    with col_buy:
        st.markdown("## 🎯 Quiénes buscan comprar")
        st.markdown("### Buscan algo exacto")
        q_b_exacto = f'"{obj}" (busco OR compro OR necesito OR cotización OR "al por mayor" OR "quien venda"){loc}'
        st.markdown(f"- [Buscar quienes piden comprar **{obj}**{loc}]({make_search_url(q_b_exacto)})")
        st.code(q_b_exacto, language="text")

        st.markdown("### Buscan equivalente")
        q_b_eq = f'"{eq}" (busco OR compro OR necesito OR cotización OR "al por mayor" OR "quien venda"){loc}'
        st.markdown(f"- [Buscar quienes piden comprar **{eq}**{loc}]({make_search_url(q_b_eq)})")
        st.code(q_b_eq, language="text")

    resumen = (
        f"Objeto: {obj}\n"
        f"Equivalente: {eq}\n"
        f"Ubicación: {ubicacion.strip() or 'General'}\n\n"
        f"Venden (exacto): {q_v_exacto}\n"
        f"Venden (equivalente): {q_v_eq}\n"
        f"Buscan comprar (exacto): {q_b_exacto}\n"
        f"Buscan comprar (equivalente): {q_b_eq}\n"
    )
    st.download_button(
        "⬇️ Descargar búsquedas (.txt)",
        data=resumen,
        file_name="busquedas_mercado.txt",
        mime="text/plain",
    )
