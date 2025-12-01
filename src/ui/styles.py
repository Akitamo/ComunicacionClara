import streamlit as st

def load_css():
    st.markdown("""
    <style>
    /* Tipografía y Fondo */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
    
    .stApp {
        background-color: #ffffff; /* Blanco para panel principal */
        font-family: 'Inter', sans-serif;
        color: #1e293b; /* Slate-800 */
    }

    /* Sidebar con fondo gris */
    [data-testid="stSidebar"] {
        background-color: #f1f5f9; /* Slate-100 */
    }

    /* --- COMPONENTES UI --- */
    
    /* Tarjetas Blancas (Contenedores) */
    .ui-card {
        background-color: white;
        padding: 1.5rem;
        border-radius: 0.75rem; /* rounded-xl */
        border: 1px solid #e2e8f0; /* border-slate-200 */
        box-shadow: 0 1px 2px 0 rgba(0, 0, 0, 0.05);
        margin-bottom: 1rem;
    }

    /* Métricas (KPIs) - Sobreescribiendo estilo nativo de Streamlit */
    div[data-testid="stMetric"] {
        background-color: white;
        border: 1px solid #e2e8f0;
        padding: 1rem;
        border-radius: 0.75rem;
        box-shadow: 0 1px 2px 0 rgba(0, 0, 0, 0.05);
    }
    div[data-testid="stMetricLabel"] {
        font-size: 0.75rem;
        color: #64748b; /* Slate-500 */
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }
    div[data-testid="stMetricValue"] {
        font-size: 1.875rem; /* 3xl */
        font-weight: 700;
        color: #0f172a; /* Slate-900 */
    }

    /* Botón Principal */
    .stButton > button {
        width: 100%;
        background-color: #2563eb; /* Blue-600 */
        color: white;
        font-weight: 600;
        padding: 0.75rem 1rem;
        border-radius: 0.5rem;
        border: none;
        box-shadow: 0 4px 6px -1px rgba(37, 99, 235, 0.2);
        transition: all 0.2s;
    }
    .stButton > button:hover {
        background-color: #1d4ed8; /* Blue-700 */
        transform: translateY(-1px);
        box-shadow: 0 10px 15px -3px rgba(37, 99, 235, 0.3);
    }

    /* Pestañas (Tabs) */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background-color: transparent;
        padding-bottom: 0px;
    }
    .stTabs [data-baseweb="tab"] {
        height: 3rem;
        white-space: pre-wrap;
        background-color: transparent;
        border-radius: 0.5rem 0.5rem 0 0;
        color: #64748b;
        font-weight: 500;
        font-size: 0.875rem;
        padding: 0 1.5rem;
        border: none;
    }
    .stTabs [aria-selected="true"] {
        background-color: white;
        color: #2563eb; /* Blue-600 */
        font-weight: 600;
        border-bottom: 2px solid #2563eb;
        box-shadow: 0 -4px 6px -1px rgba(0,0,0,0.01);
    }
    
    /* Inputs de texto y área */
    .stTextInput > div > div > input, .stTextArea > div > div > textarea {
        background-color: #ffffff;
        border: 1px solid #cbd5e1;
        border-radius: 0.5rem;
        color: #334155;
    }

    /* Estilos personalizados para las alertas de hallazgos (HTML Injection classes) */
    .alert-box {
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid;
        margin-bottom: 1rem;
    }
    .alert-critical {
        background-color: #fef2f2; /* red-50 */
        border-color: #ef4444; /* red-500 */
    }
    .alert-improvable {
        background-color: #fff7ed; /* orange-50 */
        border-color: #f97316; /* orange-500 */
    }
    .alert-correct {
        background-color: #f0fdf4; /* green-50 */
        border-color: #22c55e; /* green-500 */
    }
    .badge {
        display: inline-flex;
        align-items: center;
        padding: 0.125rem 0.625rem;
        border-radius: 9999px;
        font-size: 0.75rem;
        font-weight: 600;
        margin-left: 0.5rem;
    }
    </style>
    """, unsafe_allow_html=True)
