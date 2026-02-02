import streamlit as st
import random
import base64
from pathlib import Path

# Function to load image as base64
def get_base64_image(image_path):
    with open(image_path, "rb") as img_file:
        return base64.b64encode(img_file.read()).decode()

# Page configuration
st.set_page_config(
    page_title="💕 Be My Valentine? 💕",
    page_icon="❤️",
    layout="centered"
)

# Load page 1 background image
page1_bg_path = Path(__file__).parent / "pics" / "pngtree-cute-valentines-day-background-picture-image_15312834.jpg"
page1_bg_base64 = get_base64_image(page1_bg_path) if page1_bg_path.exists() else ""

# Load heart image
heart_img_path = Path(__file__).parent / "pics" / "main-heart-transparent.dim_200x200.png"
heart_img_base64 = get_base64_image(heart_img_path) if heart_img_path.exists() else ""

# Custom CSS for Valentine's theme
st.markdown(f"""
<style>
    /* Import Google Font */
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700;800&display=swap');
    
    /* Main background with translucent image */
    .stApp {{
        background: linear-gradient(135deg, rgba(233, 30, 99, 0.75) 0%, rgba(156, 39, 176, 0.75) 100%),
                    url('data:image/jpeg;base64,{page1_bg_base64}');
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
        background-attachment: fixed;
        min-height: 100vh;
        position: relative;
    }}
    
    .stApp::before {{
        content: "";
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Cpath fill='%23ffffff15' d='M50 30c-5-10-20-15-25-5s5 20 25 35c20-15 30-25 25-35s-20-5-25 5z'/%3E%3C/svg%3E");
        background-size: 80px 80px;
        opacity: 0.3;
        pointer-events: none;
        z-index: 0;
    }}
    
    /* Hide default Streamlit elements */
    #MainMenu {{visibility: hidden;}}
    footer {{visibility: hidden;}}
    header {{visibility: hidden;}}
    
    .block-container {{
        padding-top: 3rem !important;
        max-width: 100% !important;
    }}
    
    /* Page transition animations */
    @keyframes fadeInUp {{
        0% {{
            opacity: 0;
            transform: translateY(30px);
        }}
        100% {{
            opacity: 1;
            transform: translateY(0);
        }}
    }}
    
    @keyframes fadeIn {{
        0% {{ opacity: 0; }}
        100% {{ opacity: 1; }}
    }}
    
    @keyframes scaleIn {{
        0% {{
            opacity: 0;
            transform: scale(0.8);
        }}
        100% {{
            opacity: 1;
            transform: scale(1);
        }}
    }}
    
    /* Main card styling */
    .main-card {{
        background: #ffffff;
        border-radius: 28px;
        padding: 3.5rem 3rem 2.5rem 3rem;
        max-width: 520px;
        margin: 4rem auto;
        box-shadow: 0 10px 40px rgba(0, 0, 0, 0.08);
        text-align: center;
        position: relative;
        z-index: 10;
        animation: fadeInUp 0.8s ease-out;
    }}
    
    /* 3D Heart icon */
    .heart-icon {{
        width: 120px;
        height: 120px;
        margin-bottom: 0;
        display: block;
        filter: drop-shadow(0 6px 12px rgba(194, 24, 91, 0.2));
        animation: heartbeat 1.5s ease-in-out infinite;
    }}
    
    .heart-container {{
        display: flex;
        justify-content: center;
        align-items: center;
        gap: 1rem;
        margin-bottom: 0.5rem;
    }}
    
    .sparkle {{
        font-size: 2rem;
        color: #e91e63;
        opacity: 0.7;
    }}
    
    .sparkle-left {{
        animation: sparkleAnim 2s ease-in-out infinite;
    }}
    
    .sparkle-right {{
        animation: sparkleAnim 2s ease-in-out infinite 0.5s;
    }}
    
    @keyframes sparkleAnim {{
        0%, 100% {{ opacity: 0.5; transform: scale(0.9); }}
        50% {{ opacity: 1; transform: scale(1.1); }}
    }}
    
    .heart-shadow {{
        width: 60px;
        height: 10px;
        background: radial-gradient(ellipse, rgba(0,0,0,0.12) 0%, transparent 70%);
        margin: 0.5rem auto 1.5rem auto;
        border-radius: 50%;
    }}
    
    @keyframes heartbeat {{
        0%, 100% {{ transform: scale(1); }}
        50% {{ transform: scale(1.05); }}
    }}
    
    /* Name styling */
    .name-text {{
        font-family: 'Poppins', sans-serif;
        font-size: 3rem;
        font-weight: 700;
        color: #c2185b;
        margin: 0 0 0.3rem 0;
        line-height: 1.2;
    }}
    
    /* Question styling */
    .question-text {{
        font-family: 'Poppins', sans-serif;
        font-size: 1.5rem;
        font-weight: 500;
        color: #e91e63;
        margin: 0 0 1.5rem 0;
    }}
    
    /* Yes button styling */
    .yes-button {{
        background: linear-gradient(135deg, #c2185b 0%, #ad1457 100%);
        color: white !important;
        font-family: 'Poppins', sans-serif !important;
        font-size: 1.2rem !important;
        font-weight: 600 !important;
        padding: 0.8rem 2.5rem !important;
        border-radius: 8px !important;
        border: none !important;
        cursor: pointer !important;
        box-shadow: 0 4px 15px rgba(194, 24, 91, 0.4);
        transition: all 0.3s ease !important;
        display: inline-flex;
        align-items: center;
        gap: 0.5rem;
    }}
    
    .yes-button:hover {{
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(194, 24, 91, 0.5);
    }}
    
    /* Streamlit button override */
    .stButton > button {{
        background: linear-gradient(135deg, #c2185b 0%, #ad1457 100%) !important;
        color: white !important;
        font-family: 'Poppins', sans-serif !important;
        font-size: 1.1rem !important;
        font-weight: 600 !important;
        padding: 0.7rem 2rem !important;
        border-radius: 8px !important;
        border: none !important;
        box-shadow: 0 4px 15px rgba(194, 24, 91, 0.4) !important;
        transition: all 0.3s ease !important;
        width: auto !important;
        min-width: 150px;
    }}
    
    .stButton > button:hover {{
        transform: translateY(-2px) !important;
        box-shadow: 0 6px 20px rgba(194, 24, 91, 0.5) !important;
        background: linear-gradient(135deg, #ad1457 0%, #880e4f 100%) !important;
    }}
    
    .stButton > button:active {{
        transform: translateY(0) !important;
    }}
    
    /* Disabled No button styling */
    .stButton > button:disabled {{
        background: linear-gradient(135deg, #9e9e9e 0%, #757575 100%) !important;
        color: white !important;
        cursor: not-allowed !important;
        opacity: 0.8 !important;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2) !important;
    }}
    
    /* No button styling - floating */
    .no-btn {{
        background: linear-gradient(135deg, #9e9e9e 0%, #757575 100%);
        color: white !important;
        font-family: 'Poppins', sans-serif;
        font-size: 1rem !important;
        font-weight: 600 !important;
        padding: 0.6rem 1.5rem !important;
        border-radius: 8px !important;
        border: none !important;
        cursor: pointer !important;
        position: fixed;
        transition: left 0.3s ease, top 0.3s ease !important;
        z-index: 9999;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
    }}
    
    .no-btn:hover {{
        background: linear-gradient(135deg, #757575 0%, #616161 100%);
    }}
    
    /* Buttons container */
    .buttons-container {{
        display: flex;
        justify-content: center;
        align-items: center;
        gap: 1rem;
        margin: 1.5rem 0 1rem 0;
    }}
    
    /* Buttons row inside card */
    .buttons-row {{
        display: flex;
        justify-content: center;
        align-items: center;
        gap: 1rem;
        margin: 1.5rem 0 1rem 0;
    }}
    
    /* Yes button in card */
    .yes-btn {{
        background: linear-gradient(135deg, #c2185b 0%, #ad1457 100%);
        color: white !important;
        font-family: 'Poppins', sans-serif;
        font-size: 1.1rem !important;
        font-weight: 600 !important;
        padding: 0.7rem 2rem !important;
        border-radius: 8px !important;
        border: none !important;
        cursor: pointer !important;
        box-shadow: 0 4px 15px rgba(194, 24, 91, 0.4);
        transition: all 0.3s ease !important;
    }}
    
    .yes-btn:hover {{
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(194, 24, 91, 0.5);
        background: linear-gradient(135deg, #ad1457 0%, #880e4f 100%);
    }}
    
    /* No button inline (before escaping) */
    .no-btn-inline {{
        background: linear-gradient(135deg, #9e9e9e 0%, #757575 100%);
        color: white !important;
        font-family: 'Poppins', sans-serif;
        font-size: 1rem !important;
        font-weight: 600 !important;
        padding: 0.6rem 1.5rem !important;
        border-radius: 8px !important;
        border: none !important;
        cursor: pointer !important;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
        transition: left 0.3s ease, top 0.3s ease, transform 0.3s ease !important;
    }}
    
    .no-btn-inline:hover {{
        background: linear-gradient(135deg, #757575 0%, #616161 100%);
    }}
    
    /* No button in card (starts inline, escapes when hovered) */
    .no-btn-card {{
        background: linear-gradient(135deg, #9e9e9e 0%, #757575 100%);
        color: white !important;
        font-family: 'Poppins', sans-serif;
        font-size: 1rem !important;
        font-weight: 600 !important;
        padding: 0.6rem 1.5rem !important;
        border-radius: 8px !important;
        border: none !important;
        cursor: pointer !important;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
        transition: left 0.3s ease, top 0.3s ease !important;
    }}
    
    .no-btn-card:hover {{
        background: linear-gradient(135deg, #757575 0%, #616161 100%);
    }}
    
    /* No button fixed position */
    .no-btn-fixed {{
        background: linear-gradient(135deg, #9e9e9e 0%, #757575 100%);
        color: white !important;
        font-family: 'Poppins', sans-serif;
        font-size: 1rem !important;
        font-weight: 600 !important;
        padding: 0.6rem 1.5rem !important;
        border-radius: 8px !important;
        border: none !important;
        cursor: pointer !important;
        position: fixed;
        left: 55%;
        top: 45%;
        transition: left 0.3s ease, top 0.3s ease !important;
        z-index: 9999;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
    }}
    
    .no-btn-fixed:hover {{
        background: linear-gradient(135deg, #757575 0%, #616161 100%);
    }}
    
    /* No button inline start - appears next to Yes, then escapes */
    .no-btn-inline-start {{
        background: linear-gradient(135deg, #9e9e9e 0%, #757575 100%);
        color: white !important;
        font-family: 'Poppins', sans-serif;
        font-size: 1rem !important;
        font-weight: 600 !important;
        padding: 0.6rem 1.5rem !important;
        border-radius: 8px !important;
        border: none !important;
        cursor: pointer !important;
        position: fixed;
        transition: left 0.3s ease, top 0.3s ease !important;
        z-index: 9999;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
    }}
    
    .no-btn-inline-start:hover {{
        background: linear-gradient(135deg, #757575 0%, #616161 100%);
    }}
    
    /* No button that escapes */
    .no-btn-escape {{
        background: linear-gradient(135deg, #9e9e9e 0%, #757575 100%);
        color: white !important;
        font-family: 'Poppins', sans-serif;
        font-size: 1rem !important;
        font-weight: 600 !important;
        padding: 0.6rem 1.5rem !important;
        border-radius: 8px !important;
        border: none !important;
        cursor: pointer !important;
        position: fixed;
        transition: left 0.3s ease, top 0.3s ease !important;
        z-index: 9999;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
    }}
    
    .no-btn-escape:hover {{
        background: linear-gradient(135deg, #757575 0%, #616161 100%);
    }}
    
    /* Button container for inline centering */
    .button-row {{
        display: flex;
        justify-content: center;
        align-items: center;
        gap: 1rem;
        margin-top: 1rem;
    }}
    
    .yes-btn-custom {{
        background: linear-gradient(135deg, #ff4081 0%, #ec407a 100%);
        color: white !important;
        font-family: 'Poppins', sans-serif;
        font-size: 1rem !important;
        font-weight: 600 !important;
        padding: 0.6rem 1.5rem !important;
        border-radius: 8px !important;
        border: none !important;
        cursor: pointer !important;
        box-shadow: 0 4px 15px rgba(255, 64, 129, 0.3);
        transition: all 0.3s ease;
    }}
    
    .yes-btn-custom:hover {{
        background: linear-gradient(135deg, #f50057 0%, #c2185b 100%);
        transform: scale(1.05);
    }}
    
    .no-btn-inline {{
        background: linear-gradient(135deg, #9e9e9e 0%, #757575 100%);
        color: white !important;
        font-family: 'Poppins', sans-serif;
        font-size: 1rem !important;
        font-weight: 600 !important;
        padding: 0.6rem 1.5rem !important;
        border-radius: 8px !important;
        border: none !important;
        cursor: pointer !important;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
    }}

    /* Hint text */
    .hint-text {{
        font-family: 'Poppins', sans-serif;
        font-size: 0.9rem;
        color: #888;
        margin-top: 1.5rem;
    }}
    
    /* Success styles */
    .success-background {{
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
        z-index: 0;
    }}
    
    .success-card {{
        background: rgba(255, 255, 255, 0.92);
        border-radius: 24px;
        padding: 3rem 2.5rem;
        max-width: 480px;
        margin: 2rem auto;
        box-shadow: 0 20px 60px rgba(0, 0, 0, 0.15);
        text-align: center;
        position: relative;
        z-index: 10;
        backdrop-filter: blur(10px);
        animation: scaleIn 0.6s ease-out;
    }}
    
    .sparkle {{
        font-size: 2rem;
        animation: sparkle 1s ease-in-out infinite;
    }}
    
    @keyframes sparkle {{
        0%, 100% {{ opacity: 1; transform: scale(1); }}
        50% {{ opacity: 0.5; transform: scale(1.2); }}
    }}
    
    .yay-text {{
        font-family: 'Poppins', sans-serif;
        font-size: 2.5rem;
        font-weight: 800;
        background: linear-gradient(90deg, #c2185b, #e91e63);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin: 1rem 0;
        animation: fadeInUp 0.6s ease-out 0.2s both;
    }}
    
    .knew-it-text {{
        font-family: 'Poppins', sans-serif;
        font-size: 1.5rem;
        font-weight: 600;
        background: linear-gradient(90deg, #e91e63, #f06292);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin: 0.5rem 0;
        animation: fadeInUp 0.6s ease-out 0.4s both;
    }}
    
    .happy-text {{
        font-family: 'Poppins', sans-serif;
        font-size: 1.1rem;
        font-weight: 500;
        color: #e91e63;
        margin: 1rem 0;
        animation: fadeInUp 0.6s ease-out 0.6s both;
    }}
    
    /* Footer */
    .footer {{
        position: fixed;
        bottom: 0;
        left: 0;
        width: 100%;
        text-align: center;
        padding: 1rem;
        font-family: 'Poppins', sans-serif;
        font-size: 0.85rem;
        color: rgba(255, 255, 255, 0.7);
        z-index: 100;
    }}
    
    .footer a {{
        color: rgba(255, 255, 255, 0.9);
        text-decoration: none;
    }}
    
    /* Floating hearts */
    .floating-heart {{
        position: fixed;
        font-size: 1.5rem;
        opacity: 0.4;
        animation: floatUp 6s ease-in-out infinite;
        pointer-events: none;
        z-index: 5;
    }}
    
    @keyframes floatUp {{
        0% {{
            transform: translateY(100vh) rotate(0deg);
            opacity: 0;
        }}
        10% {{
            opacity: 0.4;
        }}
        90% {{
            opacity: 0.4;
        }}
        100% {{
            transform: translateY(-10vh) rotate(360deg);
            opacity: 0;
        }}
    }}
</style>
""", unsafe_allow_html=True)

# Floating hearts HTML
floating_hearts_html = """
<div class="floating-heart" style="left: 5%; animation-delay: 0s;">🤍</div>
<div class="floating-heart" style="left: 15%; animation-delay: 1s;">🤍</div>
<div class="floating-heart" style="left: 25%; animation-delay: 2s;">🤍</div>
<div class="floating-heart" style="left: 45%; animation-delay: 0.5s;">🤍</div>
<div class="floating-heart" style="left: 65%; animation-delay: 1.5s;">🤍</div>
<div class="floating-heart" style="left: 75%; animation-delay: 2.5s;">🤍</div>
<div class="floating-heart" style="left: 85%; animation-delay: 3s;">🤍</div>
<div class="floating-heart" style="left: 95%; animation-delay: 0.8s;">🤍</div>
"""

# Initialize session state
if 'said_yes' not in st.session_state:
    st.session_state.said_yes = False
if 'no_position' not in st.session_state:
    st.session_state.no_position = {'x': 75, 'y': 55}

# Check URL query params for Yes click
query_params = st.query_params
if query_params.get("yes") == "true":
    st.session_state.said_yes = True
    st.query_params.clear()
    st.rerun()

def say_yes():
    st.session_state.said_yes = True

# Display floating hearts
st.markdown(floating_hearts_html, unsafe_allow_html=True)

if not st.session_state.said_yes:
    # Main card content
    st.markdown(f"""
    <div class="main-card">
        <div class="heart-container">
            <span class="sparkle sparkle-left">✦</span>
            <img src="data:image/png;base64,{heart_img_base64}" class="heart-icon" alt="heart">
            <span class="sparkle sparkle-right">✦</span>
        </div>
        <div class="heart-shadow"></div>
        <h1 class="name-text" style="color: #ad1457;">Harini,</h1>
        <p class="question-text">will you be my Valentine?</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Centered buttons using Streamlit columns
    col1, col2, col3 = st.columns([2, 1, 2])
    with col2:
        bcol1, bcol2 = st.columns(2)
        with bcol1:
            if st.button("❤️ Yes!", key="yes_btn"):
                st.session_state.said_yes = True
                st.rerun()
        with bcol2:
            st.button("No", key="no_btn", disabled=True)
    
    # Hint text
    st.markdown("""
    <p class="hint-text" style="text-align: center;">(Hint: "No" won't work... 💕)</p>
    """, unsafe_allow_html=True)

else:
    # Success state - She said YES!
    # Load collage image as base64
    collage_path = Path(__file__).parent / "pics" / "Untitled.png"
    if collage_path.exists():
        collage_base64 = get_base64_image(collage_path)
        st.markdown(f"""
        <style>
            .stApp {{
                background: linear-gradient(rgba(233, 30, 99, 0.7), rgba(156, 39, 176, 0.7)), 
                            url('data:image/png;base64,{collage_base64}') !important;
                background-size: cover !important;
                background-position: center !important;
                background-repeat: no-repeat !important;
            }}
            .stApp::before {{
                display: none !important;
            }}
        </style>
        """, unsafe_allow_html=True)
    
    st.markdown(f"""
    <div class="success-card">
        <div style="display: flex; justify-content: center; align-items: center; gap: 0.5rem;">
            <span class="sparkle">✨</span>
            <img src="data:image/png;base64,{heart_img_base64}" class="heart-icon" alt="heart" style="margin: 0;">
            <span class="sparkle">✨</span>
        </div>
        <h1 class="yay-text">Yay! <span style="-webkit-text-fill-color: initial; background: none;">🥳</span></h1>
        <p class="knew-it-text">I knew you'd say yes ❤️</p>
        <p class="happy-text">❤️ Happy Valentine's Day, CHINNA! ❤️</p>
    </div>
    """, unsafe_allow_html=True)

# Footer
st.markdown("""
<div class="footer">
    © 2026. Built with ❤️ by your Sweetheart -Akul
</div>
""", unsafe_allow_html=True)
