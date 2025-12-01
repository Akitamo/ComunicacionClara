import streamlit as st
from datetime import datetime
import html as html_module

def generate_markdown_report(data: dict) -> str:
    """
    Genera el informe de auditoría en formato Markdown para descarga.

    Args:
        data: Diccionario con los resultados de la auditoría

    Returns:
        String con el informe en formato Markdown
    """
    md = []
    md.append("# Informe de Auditoría - Comunicación Clara")
    md.append(f"\n**Fecha de generación:** {datetime.now().strftime('%d/%m/%Y %H:%M')}")
    md.append(f"\n**Generado por:** Auditor CLARA | Ibermutua Edition\n")

    # Resumen ejecutivo
    md.append("---\n")
    md.append("## Resumen Ejecutivo\n")
    md.append(f"**Valoración Global:** {data.get('valoracion_global', 'N/A')}\n")
    md.append(f"**Puntuación:** {data.get('puntuacion_general', 0)}/100\n")
    md.append(f"**Tono Detectado:** {data.get('tono_detectado', 'N/A')}\n")

    metricas = data.get("metricas", {})
    md.append(f"\n**Errores Críticos:** {metricas.get('errores_criticos', 0)}")
    md.append(f"\n**Puntos Mejorables:** {metricas.get('puntos_mejorables', 0)}\n")

    md.append(f"\n### Diagnóstico\n")
    md.append(f"{data.get('resumen_ejecutivo', 'Sin resumen disponible.')}\n")

    # Prioridades de corrección
    priorities = data.get("prioridades_correccion", [])
    if priorities:
        md.append("\n### Prioridades de Corrección\n")
        for i, p in enumerate(priorities, 1):
            nivel = p.get("nivel", "INFO")
            emoji = "🔴" if nivel == "CRÍTICO" else "🟡" if nivel == "MEJORABLE" else "🟢"
            md.append(f"{i}. {emoji} **{p.get('titulo', 'Sin título')}** ({nivel})")
            md.append(f"   - {p.get('descripcion', '')}\n")

    # Pasos de análisis
    pasos = data.get("pasos", {})
    paso_nombres = {
        "planificacion": "1. Planificación del Mensaje",
        "estructura": "2. Estructura del Contenido",
        "redaccion": "3. Redacción Clara",
        "edicion": "4. Edición y Visualización",
        "validacion": "5. Validación Final"
    }

    md.append("\n---\n")
    md.append("## Análisis Detallado por Pasos\n")

    for paso_key, paso_titulo in paso_nombres.items():
        paso_data = pasos.get(paso_key, {})
        md.append(f"\n### {paso_titulo}\n")
        md.append(f"**Estado:** {paso_data.get('estado', 'N/A')}\n")

        hallazgos = paso_data.get("hallazgos", [])
        if hallazgos:
            for h in hallazgos:
                nivel = h.get("nivel", "INFO")
                emoji = "🔴" if nivel == "CRÍTICO" else "🟡" if nivel == "MEJORABLE" else "🟢"
                md.append(f"\n#### {emoji} {h.get('criterio', 'Hallazgo')} ({nivel})\n")
                md.append(f"{h.get('explicacion', '')}\n")

                if h.get("cita_original"):
                    md.append(f"\n> *\"{h.get('cita_original')}\"*\n")

                if h.get("propuesta"):
                    md.append(f"\n💡 **Propuesta de mejora:** {h.get('propuesta')}\n")
        else:
            md.append("✅ No se encontraron problemas en este paso.\n")

    md.append("\n---\n")
    md.append("*Informe generado automáticamente por el Auditor CLARA de Ibermutua*")

    return "\n".join(md)

def get_status_color(status):
    if status == "CRÍTICO":
        return "red"
    elif status == "MEJORABLE":
        return "orange"
    elif status == "CORRECTO":
        return "green"
    return "gray"

def render_kpis(data):
    kpi1, kpi2, kpi3, kpi4 = st.columns(4)
    
    with kpi1:
        val_global = data.get("valoracion_global", "N/A")
        color_cls = "text-orange-600" if val_global == "MEJORABLE" else "text-red-600" if val_global == "CRÍTICO" else "text-green-600"
        bg_cls = "bg-orange-50" if val_global == "MEJORABLE" else "bg-red-50" if val_global == "CRÍTICO" else "bg-green-50"
        
        # Mapping simple colors for inline styles since we don't have full Tailwind
        color_hex = "#f97316" if val_global == "MEJORABLE" else "#ef4444" if val_global == "CRÍTICO" else "#22c55e"
        bg_hex = "#fff7ed" if val_global == "MEJORABLE" else "#fef2f2" if val_global == "CRÍTICO" else "#f0fdf4"
        
        st.markdown(f"""
            <div class="ui-card" style="padding: 1.25rem; margin-bottom: 0;">
                <div style="font-size: 0.75rem; font-weight: 700; color: #94a3b8; text-transform: uppercase; letter-spacing: 0.05em;">Valoración Global</div>
                <div style="font-size: 1.5rem; font-weight: 800; color: {color_hex}; margin-top: 0.25rem;">{val_global}</div>
                <div style="margin-top: 0.5rem;">
                    <span class="badge" style="background-color: {bg_hex}; color: {color_hex}; border: 1px solid {color_hex}40;">Score: {data.get('puntuacion_general', 0)}/100</span>
                </div>
            </div>
        """, unsafe_allow_html=True)
    
    with kpi2:
        st.metric("Tono Detectado", data.get("tono_detectado", "N/A"))
    with kpi3:
        st.metric("Errores Críticos", str(data.get("metricas", {}).get("errores_criticos", 0)), delta_color="inverse")
    with kpi4:
        st.metric("Puntos Mejorables", str(data.get("metricas", {}).get("puntos_mejorables", 0)), delta_color="normal")

    st.write("") # Spacer

def render_finding(finding):
    """Renderiza un hallazgo individual en un bloque unificado."""
    level = finding.get("nivel", "INFO")
    icon = "🔴" if level == "CRÍTICO" else "🟡" if level == "MEJORABLE" else "🟢"

    criterio = str(finding.get('criterio', 'Hallazgo') or 'Hallazgo')
    explicacion = str(finding.get('explicacion', '') or '')
    cita_original = str(finding.get('cita_original', '') or '')
    propuesta = str(finding.get('propuesta', '') or '')

    # Colores según nivel
    if level == "CRÍTICO":
        border_color = "#dc2626"
        bg_color = "#fef2f2"
        title_color = "#991b1b"
    elif level == "MEJORABLE":
        border_color = "#d97706"
        bg_color = "#fffbeb"
        title_color = "#92400e"
    else:
        border_color = "#16a34a"
        bg_color = "#f0fdf4"
        title_color = "#166534"

    # Construir contenido del bloque
    content_parts = []

    if explicacion:
        content_parts.append(f'<p style="margin: 0.5rem 0; color: #374151; font-size: 0.9rem;">{html_module.escape(explicacion)}</p>')

    if cita_original:
        content_parts.append(f'<p style="margin: 0.5rem 0; padding: 0.5rem; background: rgba(0,0,0,0.05); border-radius: 4px; font-style: italic; color: #6b7280; font-size: 0.85rem;">"{html_module.escape(cita_original)}"</p>')

    if propuesta:
        content_parts.append(f'<div style="margin-top: 0.75rem; padding: 0.75rem; background: #eff6ff; border-radius: 4px; border-left: 3px solid #3b82f6;"><span style="color: #1d4ed8; font-weight: 600; font-size: 0.85rem;">💡 Propuesta de mejora:</span><p style="margin: 0.25rem 0 0 0; color: #1e40af; font-size: 0.85rem;">{html_module.escape(propuesta)}</p></div>')

    content_html = "".join(content_parts)

    # Renderizar bloque unificado
    st.markdown(f"""
        <div style="border-left: 4px solid {border_color}; background: {bg_color}; padding: 1rem; margin-bottom: 1rem; border-radius: 0 8px 8px 0;">
            <div style="font-weight: 700; color: {title_color}; font-size: 0.95rem; margin-bottom: 0.5rem;">
                {icon} {html_module.escape(criterio)}
            </div>
            {content_html}
        </div>
    """, unsafe_allow_html=True)

def render_step_tab(step_data):
    if not step_data:
        st.info("No hay datos para este paso.")
        return

    status = step_data.get("estado", "N/A")
    st.markdown(f"**Estado del Paso:** {status}")
    
    hallazgos = step_data.get("hallazgos", [])
    if not hallazgos:
        st.success("No se encontraron problemas en este paso.")
    else:
        for finding in hallazgos:
            render_finding(finding)

def render_report(data):
    render_kpis(data)
    
    tab_names = ["📑 Resumen Ejecutivo", "1. Planificación", "2. Estructura", "3. Redacción", "4. Edición", "5. Validación"]
    tabs = st.tabs(tab_names)
    
    # 1. Resumen Ejecutivo
    with tabs[0]:
        resumen = str(data.get('resumen_ejecutivo', 'Sin resumen disponible.') or 'Sin resumen disponible.')
        st.info(f"**Diagnóstico Sintético:** {resumen}")

        st.subheader("Prioridades de Corrección")

        priorities = data.get("prioridades_correccion", [])
        if priorities:
            for p in priorities:
                p_adapted = {
                    "nivel": p.get("nivel") or "MEJORABLE",
                    "criterio": p.get("titulo") or "Sin título",
                    "explicacion": p.get("descripcion") or ""
                }
                render_finding(p_adapted)
        else:
            st.success("No hay prioridades críticas detectadas.")

    # 2. Planificación
    with tabs[1]:
        render_step_tab(data.get("pasos", {}).get("planificacion"))
        
    # 3. Estructura
    with tabs[2]:
        render_step_tab(data.get("pasos", {}).get("estructura"))
        
    # 4. Redacción
    with tabs[3]:
        render_step_tab(data.get("pasos", {}).get("redaccion"))
        
    # 5. Edición
    with tabs[4]:
        render_step_tab(data.get("pasos", {}).get("edicion"))
        
    # 6. Validación
    with tabs[5]:
        render_step_tab(data.get("pasos", {}).get("validacion"))
