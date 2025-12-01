import streamlit as st
from src import config
from src.ui import styles, components, report_renderer
from src.extractors import docx_extractor
from src.evaluator.claude_client import ClaudeClient

def main():
    # 1. Page Configuration
    st.set_page_config(
        page_title=config.PAGE_TITLE,
        page_icon=config.PAGE_ICON,
        layout=config.LAYOUT,
        initial_sidebar_state=config.INITIAL_SIDEBAR_STATE
    )
    
    # Load CSS
    styles.load_css()

    # 2. Sidebar & Config
    api_key_input = components.render_sidebar()
    
    # Try to get API key from secrets if not provided in input
    api_key = api_key_input
    if not api_key:
        try:
            api_key = st.secrets.get("ANTHROPIC_API_KEY")
        except:
            pass

    # 3. Header
    components.render_header()

    # 4. State Management
    if 'ui_view_state' not in st.session_state:
        st.session_state.ui_view_state = 'input'
    if 'audit_result' not in st.session_state:
        st.session_state.audit_result = None

    # 5. Main Logic
    if st.session_state.ui_view_state == 'input':
        uploaded_file, text_input = components.render_input_area()
        
        # Action Button
        col_b1, col_b2, col_b3 = st.columns([1, 2, 1])
        with col_b2:
            if st.button("🚀 AUDITAR DOCUMENTO"):
                if not api_key:
                    st.error("⚠️ Necesitas configurar la API Key de Anthropic en el sidebar o en secrets.toml")
                elif not uploaded_file and not text_input.strip():
                    st.warning("⚠️ Por favor, sube un archivo o pega el texto a analizar.")
                else:
                    with st.spinner("🤖 Claude está analizando tu documento..."):
                        try:
                            # Initialize Client
                            client = ClaudeClient(api_key=api_key)
                            
                            content = None
                            file_type = 'text'
                            
                            if uploaded_file:
                                if uploaded_file.name.endswith('.pdf'):
                                    content = uploaded_file.read()
                                    file_type = 'pdf'
                                elif uploaded_file.name.endswith('.docx'):
                                    content = docx_extractor.extract_text_from_docx(uploaded_file)
                                    file_type = 'docx'
                            else:
                                content = text_input
                                file_type = 'text'
                                
                            # Run Audit
                            result = client.audit_document(content, file_type)
                            st.session_state.audit_result = result
                            st.session_state.ui_view_state = 'results'
                            st.rerun()
                            
                        except Exception as e:
                            st.error(f"Error durante el análisis: {str(e)}")

    elif st.session_state.ui_view_state == 'results':
        # Botones de acción
        col_action1, col_action2, col_action3 = st.columns([1, 1, 2])
        with col_action1:
            if st.button("← Nueva Auditoría"):
                st.session_state.ui_view_state = 'input'
                st.session_state.audit_result = None
                st.rerun()

        with col_action2:
            if st.session_state.audit_result:
                markdown_report = report_renderer.generate_markdown_report(st.session_state.audit_result)
                st.download_button(
                    label="📥 Descargar Informe",
                    data=markdown_report,
                    file_name="informe_auditoria_clara.md",
                    mime="text/markdown"
                )

        if st.session_state.audit_result:
            report_renderer.render_report(st.session_state.audit_result)
        else:
            st.error("No hay resultados para mostrar.")

if __name__ == "__main__":
    main()
