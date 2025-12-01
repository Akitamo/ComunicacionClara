import streamlit as st

# -----------------------------------------------------------------------------
# 1. CAPA DE ESTILOS (CSS INJECTION)
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="Auditor CLARA | Ibermutua",
    page_icon="📝",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Diseño "Pixel Perfect" trasladado de Tailwind a CSS nativo
st.markdown("""
    <style>
    /* Tipografía y Fondo */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
    
    .stApp {
        background-color: #f8fafc; /* Slate-50 */
        font-family: 'Inter', sans-serif;
        color: #1e293b; /* Slate-800 */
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
    }
    </style>
""", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# 2. BARRA LATERAL (SIDEBAR) - NAVEGACIÓN Y CONFIGURACIÓN
# -----------------------------------------------------------------------------
with st.sidebar:
    # Header del Sidebar
    st.markdown("""
        <div style="padding-bottom: 1.5rem; border-bottom: 1px solid #e2e8f0; margin-bottom: 1.5rem;">
            <div style="display: flex; align-items: center; gap: 0.75rem;">
                <div style="background-color: #eff6ff; padding: 0.5rem; border-radius: 0.5rem;">
                    <span style="font-size: 1.25rem;">📄</span>
                </div>
                <div>
                    <h3 style="margin: 0; font-size: 1rem; font-weight: 700; color: #1e3a8a;">Auditor CLARA</h3>
                    <p style="margin: 0; font-size: 0.75rem; color: #64748b; letter-spacing: 0.05em;">IBERMUTUA EDITION</p>
                </div>
            </div>
        </div>
    """, unsafe_allow_html=True)
    
    # Controles Visuales (Sin lógica real)
    st.markdown('<p style="font-size: 0.75rem; font-weight: 700; color: #94a3b8; text-transform: uppercase; margin-bottom: 0.5rem;">Configuración Motor</p>', unsafe_allow_html=True)
    
    st.selectbox("Modelo IA", ["Claude 3.5 Sonnet", "GPT-4o"], key="model_select")
    st.text_input("API Key", type="password", placeholder="sk-...", help="Campo visual de configuración")
    
    st.markdown("""
        <div style="margin-top: 1.5rem; background-color: #eff6ff; border: 1px solid #dbeafe; padding: 1rem; border-radius: 0.5rem;">
            <div style="display: flex; align-items: center; gap: 0.5rem; margin-bottom: 0.5rem;">
                <span style="font-size: 1rem;">⚡</span>
                <span style="font-size: 0.875rem; font-weight: 600; color: #1e40af;">Modo Auditoría</span>
            </div>
            <p style="margin: 0; font-size: 0.75rem; color: #1e3a8a; line-height: 1.4;">
                Framework de 5 pasos activado.<br>Criterios de Ibermutua cargados.
            </p>
        </div>
    """, unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# 3. HEADER PRINCIPAL
# -----------------------------------------------------------------------------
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

# -----------------------------------------------------------------------------
# 4. ZONA DE ENTRADA (INPUT UI)
# -----------------------------------------------------------------------------
# Uso de session state solo para controlar la vista (Input vs Resultados)
if 'ui_view_state' not in st.session_state:
    st.session_state.ui_view_state = 'input'

if st.session_state.ui_view_state == 'input':
    
    col_upload, col_text = st.columns(2)
    
    # Tarjeta Izquierda: Subida de Archivo
    with col_upload:
        st.markdown('<div class="ui-card" style="height: 100%;">', unsafe_allow_html=True)
        st.subheader("📂 Cargar Documento")
        st.markdown("<p style='font-size: 0.875rem; color: #64748b; margin-bottom: 1rem;'>Formatos aceptados: PDF, DOCX</p>", unsafe_allow_html=True)
        st.file_uploader("Subir archivo", label_visibility="collapsed")
        
        # Área visual de drag & drop simulada
        st.markdown("""
            <div style="border: 2px dashed #cbd5e1; border-radius: 0.5rem; padding: 2rem; text-align: center; margin-top: 1rem; background-color: #f8fafc;">
                <span style="font-size: 2rem; color: #94a3b8;">☁️</span>
                <p style="color: #64748b; font-size: 0.875rem; margin-top: 0.5rem;">Arrastra tu archivo aquí</p>
            </div>
        """, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    # Tarjeta Derecha: Texto Directo
    with col_text:
        st.markdown('<div class="ui-card" style="height: 100%;">', unsafe_allow_html=True)
        st.subheader("✍️ Pegar Texto")
        st.markdown("<p style='font-size: 0.875rem; color: #64748b; margin-bottom: 1rem;'>Análisis rápido sin adjuntos</p>", unsafe_allow_html=True)
        
        # Placeholder de texto jurídico para el ejemplo visual
        placeholder_text = """En virtud del expediente 44/B, se le comunica que se ha procedido a la denegación del devengo de la prestación por no cumplir los requisitos establecidos en el Artículo 44 de la LGSS..."""
        st.text_area("Input Texto", value=placeholder_text, height=220, label_visibility="collapsed")
        st.markdown('</div>', unsafe_allow_html=True)

    # Botón de Acción (Centrado)
    col_b1, col_b2, col_b3 = st.columns([1, 2, 1])
    with col_b2:
        # Al hacer click, cambiamos el estado visual para mostrar el dashboard
        if st.button("🚀 AUDITAR DOCUMENTO"):
            st.session_state.ui_view_state = 'results'
            st.rerun()

# -----------------------------------------------------------------------------
# 5. ZONA DE RESULTADOS (DASHBOARD UI)
# -----------------------------------------------------------------------------
elif st.session_state.ui_view_state == 'results':
    
    # Botón para volver atrás (UI control)
    if st.button("← Nueva Auditoría"):
        st.session_state.ui_view_state = 'input'
        st.rerun()

    st.markdown("<h3 style='margin-top: 1rem; margin-bottom: 1.5rem;'>📊 Resultados del Análisis</h3>", unsafe_allow_html=True)

    # --- TOP KPIS ---
    kpi1, kpi2, kpi3, kpi4 = st.columns(4)
    
    with kpi1:
        # Custom HTML KPI para "Valoración Global"
        st.markdown("""
            <div class="ui-card" style="padding: 1.25rem; margin-bottom: 0;">
                <div style="font-size: 0.75rem; font-weight: 700; color: #94a3b8; text-transform: uppercase; letter-spacing: 0.05em;">Valoración Global</div>
                <div style="font-size: 1.5rem; font-weight: 800; color: #f97316; margin-top: 0.25rem;">MEJORABLE</div>
                <div style="margin-top: 0.5rem;">
                    <span class="badge" style="background-color: #fff7ed; color: #c2410c;">Riesgo Medio</span>
                </div>
            </div>
        """, unsafe_allow_html=True)
    
    with kpi2:
        st.metric("Tono Detectado", "Burocrático", "Excesivamente Formal", delta_color="off")
    with kpi3:
        st.metric("Errores Críticos", "1", "Requiere Acción", delta_color="inverse")
    with kpi4:
        st.metric("Puntos Mejorables", "4", "Optimizable", delta_color="normal")

    st.write("") # Espaciador

    # --- PESTAÑAS DE CONTENIDO ---
    tab_names = ["📑 Resumen Ejecutivo", "1. Planificación", "2. Estructura", "3. Redacción", "4. Edición", "5. Validación"]
    tabs = st.tabs(tab_names)

    # 1. TAB: RESUMEN EJECUTIVO (Diseño de Alertas)
    with tabs[0]:
        st.markdown("""
            <div class="ui-card">
                <div style="background-color: #eff6ff; border-left: 4px solid #3b82f6; padding: 1rem; border-radius: 4px; color: #1e3a8a; font-size: 0.9rem; line-height: 1.6;">
                    <strong>Diagnóstico Sintético:</strong> El documento cumple con la estructura administrativa pero falla en la empatía y claridad. El uso de términos como "devengo" o "hecho causante" genera barreras cognitivas para el trabajador promedio.
                </div>

                <h4 style="margin-top: 2rem; margin-bottom: 1rem; color: #334155; text-transform: uppercase; font-size: 0.8rem; font-weight: 700; letter-spacing: 0.05em;">Prioridades de Corrección</h4>

                <!-- Hallazgo Crítico -->
                <div class="alert-box alert-critical">
                    <div style="display: flex; align-items: start; gap: 0.75rem;">
                        <span style="font-size: 1.25rem;">🚫</span>
                        <div>
                            <div style="font-weight: 700; color: #991b1b; font-size: 0.95rem;">Plazo de reclamación indefinido</div>
                            <div style="color: #7f1d1d; font-size: 0.9rem; margin-top: 0.25rem;">
                                No se especifica fecha exacta. Cita "plazos legales vigentes", lo que genera indefensión jurídica al usuario.
                            </div>
                        </div>
                    </div>
                </div>

                <!-- Hallazgo Mejorable -->
                <div class="alert-box alert-improvable">
                    <div style="display: flex; align-items: start; gap: 0.75rem;">
                        <span style="font-size: 1.25rem;">⚠️</span>
                        <div>
                            <div style="font-weight: 700; color: #9a3412; font-size: 0.95rem;">Abuso de Voz Pasiva</div>
                            <div style="color: #7c2d12; font-size: 0.9rem; margin-top: 0.25rem;">
                                Se utiliza "Se le comunica" 3 veces. Se recomienda usar la voz activa "Le comunicamos" para mayor cercanía.
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        """, unsafe_allow_html=True)

    # 2. TAB: REDACCIÓN (Ejemplo de Tabla de Comparación)
    with tabs[3]: # Índice 3 es "Redacción"
        st.markdown("""
            <div class="ui-card">
                <h4 style="margin-top: 0; color: #1e293b;">Análisis Detallado de Redacción</h4>
                <p style="color: #64748b; font-size: 0.9rem; margin-bottom: 1.5rem;">Comparativa de términos y sugerencias de lenguaje claro.</p>
                
                <table style="width: 100%; border-collapse: collapse; font-size: 0.9rem;">
                    <thead>
                        <tr style="background-color: #f1f5f9; text-align: left;">
                            <th style="padding: 0.75rem; color: #475569; font-weight: 600;">Criterio</th>
                            <th style="padding: 0.75rem; color: #475569; font-weight: 600;">Original (Problemático)</th>
                            <th style="padding: 0.75rem; color: #475569; font-weight: 600;">Propuesta Clara</th>
                            <th style="padding: 0.75rem; color: #475569; font-weight: 600;">Nivel</th>
                        </tr>
                    </thead>
                    <tbody style="border-top: 1px solid #e2e8f0;">
                        <tr style="border-bottom: 1px solid #f1f5f9;">
                            <td style="padding: 0.75rem; color: #334155;">Vocabulario</td>
                            <td style="padding: 0.75rem; color: #64748b; font-style: italic;">"Denegación del devengo"</td>
                            <td style="padding: 0.75rem; color: #166534; font-weight: 500;">"Rechazo del pago"</td>
                            <td style="padding: 0.75rem;"><span class="badge" style="background-color: #fee2e2; color: #991b1b;">CRÍTICO</span></td>
                        </tr>
                        <tr style="border-bottom: 1px solid #f1f5f9;">
                            <td style="padding: 0.75rem; color: #334155;">Sintaxis</td>
                            <td style="padding: 0.75rem; color: #64748b; font-style: italic;">"Habiendo sido notificado..."</td>
                            <td style="padding: 0.75rem; color: #166534; font-weight: 500;">"Tras recibir la notificación..."</td>
                            <td style="padding: 0.75rem;"><span class="badge" style="background-color: #ffedd5; color: #9a3412;">MEJORABLE</span></td>
                        </tr>
                    </tbody>
                </table>
            </div>
        """, unsafe_allow_html=True)
    
    # Resto de tabs con placeholders visuales
    with tabs[1]:
        st.info("Visualización del Paso 1: Planificación (Mockup)")
    with tabs[2]:
        st.info("Visualización del Paso 2: Estructura (Mockup)")