import streamlit as st

def render_sidebar():
    with st.sidebar:
        # Logo de Ibermutua con CSS para mezclar fondo blanco
        st.markdown("""
            <style>
                [data-testid="stSidebar"] [data-testid="stImage"] img {
                    mix-blend-mode: multiply;
                }
            </style>
        """, unsafe_allow_html=True)

        st.image("logo.png", width=180)

        # Header del Sidebar
        st.markdown("""
            <div style="padding-bottom: 1rem; border-bottom: 1px solid #e2e8f0; margin-bottom: 1.5rem; margin-top: 0.5rem;">
                <h3 style="margin: 0; font-size: 1.1rem; font-weight: 700; color: #1e3a8a;">Auditor CLARA</h3>
                <p style="margin: 0; font-size: 0.75rem; color: #64748b; letter-spacing: 0.05em;">Comunicación Clara</p>
            </div>
        """, unsafe_allow_html=True)

        # Descripción de la aplicación
        st.markdown("""
            <div style="margin-bottom: 1.5rem;">
                <p style="font-size: 0.875rem; color: #475569; line-height: 1.6; margin-bottom: 1rem;">
                    <strong>Comunicación Clara</strong> es una herramienta que evalúa documentos oficiales
                    de Ibermutua según los estándares de lenguaje claro y accesible.
                </p>
            </div>
        """, unsafe_allow_html=True)

        # Qué hace la herramienta
        st.markdown("""
            <div style="background-color: #f8fafc; border: 1px solid #e2e8f0; padding: 1rem; border-radius: 0.5rem; margin-bottom: 1rem;">
                <p style="font-size: 0.75rem; font-weight: 700; color: #64748b; text-transform: uppercase; margin-bottom: 0.75rem;">¿Qué analiza?</p>
                <ul style="margin: 0; padding-left: 1.25rem; font-size: 0.8rem; color: #475569; line-height: 1.8;">
                    <li>Claridad del mensaje</li>
                    <li>Estructura y organización</li>
                    <li>Lenguaje técnico vs. accesible</li>
                    <li>Tono y empatía</li>
                    <li>Información completa</li>
                </ul>
            </div>
        """, unsafe_allow_html=True)

        # Niveles de evaluación
        st.markdown("""
            <div style="background-color: #eff6ff; border: 1px solid #dbeafe; padding: 1rem; border-radius: 0.5rem;">
                <p style="font-size: 0.75rem; font-weight: 700; color: #1e40af; text-transform: uppercase; margin-bottom: 0.75rem;">Niveles de evaluación</p>
                <div style="font-size: 0.8rem; line-height: 1.8;">
                    <div style="color: #dc2626;">🔴 <strong>Crítico</strong>: Impide comprensión</div>
                    <div style="color: #d97706;">🟡 <strong>Mejorable</strong>: Dificulta lectura</div>
                    <div style="color: #16a34a;">🟢 <strong>Correcto</strong>: Cumple criterios</div>
                </div>
            </div>
        """, unsafe_allow_html=True)

        # Retornamos None ya que la API key se lee de secrets
        return None

def render_header():
    col_header, col_badge = st.columns([4, 1])
    with col_header:
        st.title("Auditoría de Documentos")
        st.markdown("<p style='color: #64748b; margin-top: -10px;'>Validación de notificaciones y cartas oficiales según normativa de comunicación clara.</p>", unsafe_allow_html=True)

    with col_badge:
        # Badge de estado del sistema (Visual)
        st.markdown("""
            <div style="text-align: right; padding-top: 10px;">
                <span class="badge" style="background-color: #dcfce7; color: #166534; border: 1px solid #bbf7d0;">
                    🟢 Sistema Online
                </span>
            </div>
        """, unsafe_allow_html=True)

    st.markdown("<hr style='margin: 1.5rem 0; border: 0; border-top: 1px solid #e2e8f0;'>", unsafe_allow_html=True)

def render_input_area():
    col_upload, col_text = st.columns(2)

    uploaded_file = None
    text_input = ""

    # Columna Izquierda: Subida de Archivo
    with col_upload:
        with st.container(border=True):
            st.markdown("#### 📂 Cargar Documento")
            st.caption("Formatos aceptados: PDF, DOCX")
            uploaded_file = st.file_uploader("Subir archivo", type=['pdf', 'docx'], label_visibility="collapsed")

    # Columna Derecha: Texto Directo
    with col_text:
        with st.container(border=True):
            st.markdown("#### ✍️ Pegar Texto")
            st.caption("Análisis rápido sin adjuntos")
            text_input = st.text_area("Input Texto", height=150, label_visibility="collapsed", placeholder="Pega aquí el texto del documento a analizar...")

    return uploaded_file, text_input
