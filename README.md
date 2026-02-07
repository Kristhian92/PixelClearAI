# ✨ PixelClear AI

![Python](https://img.shields.io/badge/Python-3.14-blue?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=Streamlit&logoColor=white)
![Rembg](https://img.shields.io/badge/AI-Rembg-green?style=for-the-badge)

Una aplicación web moderna y minimalista que utiliza Inteligencia Artificial para eliminar el fondo de cualquier imagen en segundos. Desarrollada como proyecto académico.

## 🚀 Demo en Vivo

¡Prueba la aplicación ahora mismo sin instalar nada!
👇👇👇
**[LINK_DINAMICO_AQUI]**
*(Reemplaza esto con tu link de Streamlit Cloud cuando lo despliegues)*

## 📸 Capturas

| Original                                                         | Resultado (Fondo Eliminado)                                           |
| ---------------------------------------------------------------- | --------------------------------------------------------------------- |
| ![Antes](https://via.placeholder.com/300x200?text=Imagen+Original) | ![Despues](https://via.placeholder.com/300x200?text=Fondo+Transparente) |

## 💡 Desafíos Técnicos Superados

Durante el desarrollo de este proyecto, nos enfrentamos y solucionamos varios retos de ingeniería de software:

1. **Gestión de Modelos de IA Pesados:**

   * *El Desafío:* La librería `rembg` necesita descargar un modelo (`u2net`) de ~170MB. Inicialmente, esto congelaba la interfaz sin dar feedback al usuario.
   * *La Solución:* Implementamos spinners de carga (`st.spinner`) para mejorar la experiencia de usuario (UX) durante el procesamiento.
2. **Compatibilidad de Motores de Inferencia:**

   * *El Desafío:* Error `No onnxruntime backend found` al desplegar.
   * *La Solución:* Configuramos el entorno para instalar específicamente `rembg[cpu]` y asegurar compatibilidad universal sin depender de tarjetas gráficas dedicadas (GPU).
3. **Optimización de Caché y Hashing:**

   * *El Desafío:* Streamlit intentaba cachear objetos de imagen complejos (`PIL.Image`), lanzando un `UnhashableParamError`.
   * *La Solución:* Refactorizamos el código para procesar las imágenes directamente, priorizando la estabilidad sobre el caché en este flujo específico.

## 🛠️ Instalación y Uso Local

Si deseas correr este proyecto en tu propia máquina:

1. **Clonar el repositorio:**
   ```bash
   git clone [https://github.com/TU_USUARIO/PixelClear-AI.git](https://github.com/TU_USUARIO/PixelClear-AI.git)
   cd PixelClear-AI
   ```

# Crear y activar un entorno virtual (Recomendado):

python -m venv .venv

# Windows:

.venv\Scripts\activate

# Mac/Linux:

source .venv/bin/activate

# Instalar dependencias:

pip install -r requirements.txt

# Ejecutar la aplicación:

streamlit run app.py
