import streamlit as st
import base64
import os
from pathlib import Path

st.set_page_config(
    page_title="En Memoria de Frida",
    page_icon="💛",
    layout="wide"
)

# CSS minimalista para Streamlit
st.markdown("""
<style>
    .stApp {
        background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
    }
    .main .block-container {
        padding-top: 0;
        padding-bottom: 0;
        max-width: 100%;
    }
    header[data-testid="stHeader"] {
        background: transparent;
    }
    footer {visibility: hidden;}
    #MainMenu {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# Ruta a las imágenes optimizadas
IMG_DIR = Path(__file__).parent / "optimized"

def load_image_base64(img_path):
    with open(img_path, "rb") as f:
        return base64.b64encode(f.read()).decode()

# Obtener lista de imágenes
if IMG_DIR.exists():
    images = sorted([f for f in IMG_DIR.iterdir() if f.suffix.lower() in ['.jpg', '.jpeg', '.png']])
else:
    images = []
    st.error("No se encontró la carpeta 'optimized'. Asegúrate de que las imágenes estén en la misma carpeta que este script.")

# HTML de la galería
html_content = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>En Memoria de Frida</title>
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,700;1,400&family=Lato:wght@300;400&display=swap');
        
        * { margin: 0; padding: 0; box-sizing: border-box; }
        
        body {
            background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
            color: #f0ebe5;
            font-family: 'Lato', 'Segoe UI', system-ui, sans-serif;
            min-height: 100vh;
        }
        
        .hero {
            min-height: 60vh;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            text-align: center;
            padding: 2rem;
            background: radial-gradient(ellipse at 50% 30%, rgba(201,169,110,0.08) 0%, transparent 70%);
        }
        
        .hero h1 {
            font-family: 'Playfair Display', Georgia, serif;
            font-size: clamp(2.5rem, 8vw, 5rem);
            font-weight: 400;
            color: #c9a96e;
            margin-bottom: 0.5rem;
        }
        
        .hero .subtitle {
            font-family: 'Playfair Display', Georgia, serif;
            font-style: italic;
            font-size: clamp(1rem, 3vw, 1.5rem);
            color: #d4a5a5;
            margin-bottom: 1rem;
        }
        
        .hero .dates {
            font-size: 0.9rem;
            color: #a89f95;
            letter-spacing: 0.15em;
            text-transform: uppercase;
        }
        
        .tribute {
            max-width: 700px;
            margin: 0 auto;
            padding: 3rem 2rem;
            text-align: center;
        }
        
        .tribute-text {
            font-family: 'Playfair Display', Georgia, serif;
            font-style: italic;
            font-size: clamp(1rem, 2vw, 1.2rem);
            line-height: 1.8;
            color: #e8ddd3;
            margin-bottom: 2rem;
        }
        
        .divider {
            width: 60px;
            height: 1px;
            background: #c9a96e;
            margin: 2rem auto;
            opacity: 0.6;
        }
        
        .gallery-section {
            padding: 2rem 1rem 4rem;
        }
        
        .gallery-section h2 {
            font-family: 'Playfair Display', Georgia, serif;
            font-size: 1.8rem;
            text-align: center;
            color: #c9a96e;
            margin-bottom: 2rem;
        }
        
        .gallery {
            columns: 3;
            column-gap: 10px;
            max-width: 1200px;
            margin: 0 auto;
        }
        
        @media (max-width: 900px) { .gallery { columns: 2; } }
        @media (max-width: 500px) { .gallery { columns: 1; max-width: 400px; } }
        
        .gallery-item {
            break-inside: avoid;
            margin-bottom: 10px;
            border-radius: 6px;
            overflow: hidden;
            position: relative;
            cursor: pointer;
            transition: transform 0.3s ease, box-shadow 0.3s ease;
        }
        
        .gallery-item:hover {
            transform: scale(1.02);
            box-shadow: 0 8px 25px rgba(201,169,110,0.3);
        }
        
        .gallery-item img {
            width: 100%;
            display: block;
        }
        
        .footer {
            text-align: center;
            padding: 3rem 2rem;
            color: #a89f95;
            font-size: 0.85rem;
            border-top: 1px solid rgba(201,169,110,0.15);
        }
        
        .footer .heart {
            color: #d4a5a5;
            font-size: 1.2rem;
            display: inline-block;
            animation: heartbeat 1.5s ease-in-out infinite;
        }
        
        @keyframes heartbeat {
            0%, 100% { transform: scale(1); }
            15% { transform: scale(1.2); }
            30% { transform: scale(1); }
            45% { transform: scale(1.15); }
        }
        
        .petals {
            position: fixed;
            top: 0; left: 0;
            width: 100%; height: 100%;
            pointer-events: none;
            z-index: 0;
            overflow: hidden;
        }
        
        .petal {
            position: absolute;
            background: #c9a96e;
            opacity: 0.3;
            border-radius: 50% 0 50% 0;
            animation: fall linear infinite;
        }
        
        @keyframes fall {
            0% { transform: translateY(-10vh) rotate(0deg); opacity: 0; }
            10% { opacity: 0.3; }
            90% { opacity: 0.3; }
            100% { transform: translateY(110vh) rotate(720deg); opacity: 0; }
        }
    </style>
</head>
<body>
    <div class="petals" id="petals"></div>
    
    <section class="hero">
        <h1>Frida</h1>
        <p class="subtitle">Siempre en nuestros corazones</p>
        <p class="dates">En memoria con amor</p>
    </section>
    
    <section class="tribute">
        <p class="tribute-text">
            Cada foto cuenta una historia, cada momento capturado es un pedacito de alegría que nos dejaste. 
            Tu risa, tu juego, tu mirada tierna... todo vive en estos recuerdos que atesoramos para siempre.
        </p>
        <div class="divider"></div>
        <p class="tribute-text">
            No hay distancia que pueda borrar lo que vivimos juntos. 
            Eres y serás parte de nuestra historia, siempre presente en cada recuerdo.
        </p>
    </section>
    
    <section class="gallery-section">
        <h2>Sus Momentos</h2>
        <div class="gallery" id="gallery">
            GALLERY_PLACEHOLDER
        </div>
    </section>
    
    <footer class="footer">
        <p>Con todo nuestro amor <span class="heart">❤</span> Siempre juntos</p>
    </footer>
    
    <script>
        const petalsContainer = document.getElementById('petals');
        for (let i = 0; i < 12; i++) {
            const petal = document.createElement('div');
            petal.className = 'petal';
            petal.style.left = Math.random() * 100 + '%';
            petal.style.animationDuration = (8 + Math.random() * 12) + 's';
            petal.style.animationDelay = (Math.random() * 15) + 's';
            petal.style.width = (8 + Math.random() * 8) + 'px';
            petal.style.height = petal.style.width;
            petalsContainer.appendChild(petal);
        }
    </script>
</body>
</html>
"""

# Generar HTML con imágenes embebidas
gallery_items = ""
for img in images:
    b64 = load_image_base64(img)
    gallery_items += f'''
        <div class="gallery-item">
            <img src="data:image/jpeg;base64,{b64}" alt="{img.stem}">
        </div>
    '''

final_html = html_content.replace("GALLERY_PLACEHOLDER", gallery_items)

# Renderizar
st.components.v1.html(final_html, height=2000, scrolling=True)
