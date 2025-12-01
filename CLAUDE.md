# Comunicación Clara Ibermutua - Auditor de Documentos

## Propósito del proyecto

Aplicación web Streamlit que evalúa comunicaciones de Ibermutua (mutua colaboradora con la Seguridad Social española) según criterios de Comunicación Clara. Genera informes estructurados con diagnóstico por criterios y propuestas de mejora.

## Stack tecnológico

- Python 3.11+
- Streamlit (interfaz web)
- Anthropic SDK (Claude Sonnet 3.5 para evaluación)
- python-docx (extracción de archivos Word)

## Arquitectura

```
1. Usuario sube documento (PDF/DOCX) o pega texto
2. Si es DOCX → extracción con python-docx
3. Si es PDF → envío nativo base64 a Claude API
4. Claude evalúa contra prompt de Comunicación Clara
5. Parseo de respuesta estructurada (JSON)
6. Renderizado visual del informe con semáforos
```

## Estructura del proyecto

```
ComunicacionClara/
├── CLAUDE.md                 # Este archivo - contexto para Claude Code
├── README.md                 # Documentación pública
├── requirements.txt          # Dependencias Python
├── .gitignore
├── app.py                    # Entry point Streamlit
├── app_ui_mockup.py          # Referencia visual del diseño UI
├── .streamlit/
│   ├── config.toml           # Tema visual
│   └── secrets.toml          # API keys (no commitear)
├── src/
│   ├── __init__.py
│   ├── config.py             # Constantes y configuración
│   ├── extractors/
│   │   ├── __init__.py
│   │   └── docx_extractor.py # Extracción de texto de Word
│   ├── evaluator/
│   │   ├── __init__.py
│   │   ├── prompt_template.py # Prompt de comunicación clara
│   │   └── claude_client.py   # Cliente API Anthropic
│   └── ui/
│       ├── __init__.py
│       ├── styles.py          # CSS injection
│       ├── components.py      # Widgets reutilizables
│       └── report_renderer.py # Renderizado del informe
└── docs/
    └── prompt_comunicacion_clara.md  # Prompt completo documentado
```

## Flujo de trabajo Git

- Rama principal: main
- Commits frecuentes con mensajes descriptivos en español
- Formato commit: "feat:", "fix:", "docs:", "refactor:", "style:"
- Push automático tras cada funcionalidad completada

## Convenciones de código

- Docstrings en español
- Type hints en todas las funciones
- Constantes en UPPER_CASE en config.py
- Manejo de errores explícito con mensajes usuario-friendly
- Comentarios en español

## Variables de entorno / Secrets

```toml
# .streamlit/secrets.toml (NO commitear)
ANTHROPIC_API_KEY = "sk-ant-..."
```

## Criterios de evaluación (resumen)

El prompt completo está en `docs/prompt_comunicacion_clara.md`

5 pasos de evaluación:
1. **Planificación del mensaje** (6 criterios): destinatario, propósito, contexto, información esencial, acción/plazo, tono
2. **Estructura del contenido** (7 criterios): inicio, cuerpo, conclusión, títulos, párrafos, frases, normativa
3. **Redacción clara** (14 criterios): lenguaje (sintaxis, voz, verbos, vocabulario, siglas, gerundios, conectores, negaciones), estilo (tratamiento, tono, validación), transparencia (temporal, plazos, contacto)
4. **Edición y visualización** (4 criterios): orden, negritas, mayúsculas, jerarquía
5. **Validación final** (3 criterios): comprensión, completitud, naturalidad

Niveles de cumplimiento:
- 🔴 CRÍTICO: Incumplimiento que impide comprensión o genera errores
- 🟡 MEJORABLE: Cumplimiento parcial que dificulta la lectura
- 🟢 CORRECTO: Cumple el criterio adecuadamente

## Estructura del informe esperado

1. **Valoración inicial**: tipo documento, destinatario probable, propósito identificado
2. **Análisis por pasos**: diagnóstico agregado + hallazgos 🔴🟡 con citas y propuestas
3. **Resumen ejecutivo**: valoración global, distribución por pasos, 3 prioridades de corrección

## Tareas completadas

- [x] Scaffold inicial del proyecto
- [x] Mockup UI de referencia (app_ui_mockup.py)
- [x] Crear estructura de carpetas src/
- [x] Configuración Streamlit (config.toml)
- [x] Módulo extractor DOCX
- [x] Cliente Claude con prompt integrado
- [x] app.py funcional con lógica real
- [x] Renderizador de informe dinámico
- [x] Tests básicos
- [x] Descarga de informe en Markdown

## Tareas pendientes

- [ ] Deploy en Streamlit Cloud

## Notas de implementación

- Usar `app_ui_mockup.py` como referencia visual - mantener el mismo diseño
- El informe debe usar st.expander por cada paso
- Métricas agregadas arriba con st.metric personalizados
- Citas textuales en bloques con clase alert-box según nivel
- Permitir descarga del informe en Markdown
- La API key se lee de st.secrets, no del sidebar (el campo visual es solo UX)

## Referencias

- Repositorio: https://github.com/Akitamo/ComunicacionClara
- Documentación Streamlit: https://docs.streamlit.io
- API Anthropic: https://docs.anthropic.com
