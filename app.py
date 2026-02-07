import streamlit as st
from rembg import remove
from PIL import Image
from io import BytesIO

# 1. Configuración de página
st.set_page_config(page_title="PixelClear AI", page_icon="✨", layout="wide")

# 2. Gestión del Estado (Para que el botón X funcione)
if 'uploader_key' not in st.session_state:
    st.session_state.uploader_key = 0


def reiniciar_app():
    # Incrementamos la clave para "engañar" al uploader y resetearlo
    st.session_state.uploader_key += 1
    st.rerun()


# 3. Estilos CSS Modernos
st.markdown("""
    <style>
    .stApp {
        background-color: #0e1117;
    }
    h1, h2, h3 {
        color: #FF4B4B !important; 
    }
    /* Estilo para el botón de Cerrar */
    div.stButton > button:first-child {
        background-color: #FF4B4B;
        color: white;
        border-radius: 10px;
        border: none;
        font-weight: bold;
    }
    div.stButton > button:hover {
        background-color: #ff3333;
        color: white;
    }
    /* Estilo especial para el botón X (haciéndolo gris oscuro) */
    .close-btn > button {
        background-color: #333333 !important;
    }
    </style>
    """, unsafe_allow_html=True)

# 4. Título
st.title("✨ PixelClear AI")
st.markdown("### Elimina el fondo de tus imágenes con Inteligencia Artificial")
st.markdown("---")

# 5. Interfaz Principal
col1, col2 = st.columns(2)

# Uploader con clave dinámica (Esto permite resetearlo)
my_upload = st.sidebar.file_uploader(
    "Sube tu imagen (JPG/PNG)",
    type=["png", "jpg", "jpeg"],
    key=f"uploader_{st.session_state.uploader_key}"
)

if my_upload:
    image = Image.open(my_upload)

    with col1:
        st.info("📸 Original")
        st.image(image, use_container_width=True)

    # Botón mágico
    if st.sidebar.button("✨ Eliminar Fondo"):
        with col2:
            st.success("🦁 ¡Fondo Eliminado!")

            with st.spinner("La IA está trabajando..."):
                processed_image = remove(image)
                st.image(processed_image, use_container_width=True)

                # Preparar descarga
                buf = BytesIO()
                processed_image.save(buf, format="PNG")
                byte_im = buf.getvalue()

                # Botones de Acción (Descargar y Cerrar)
                c1, c2 = st.columns(2)
                with c1:
                    st.download_button(
                        label="⬇️ Descargar PNG",
                        data=byte_im,
                        file_name="pixelclear_resultado.png",
                        mime="image/png"
                    )
                with c2:
                    # Botón X para cerrar
                    if st.button("❌ Cerrar / Limpiar"):
                        reiniciar_app()

else:
    # Pantalla de inicio
    st.markdown("""
    <div style="text-align: center; padding: 50px;">
        <h2>👈 Sube una imagen para empezar</h2>
        <p style="color: gray;">Soporta alta resolución. Rápido y Privado.</p>
    </div>
    """, unsafe_allow_html=True)
