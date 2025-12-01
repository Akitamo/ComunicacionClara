# Auditor CLARA | Ibermutua Edition

Aplicación web que evalúa comunicaciones de Ibermutua según los criterios de **Comunicación Clara**. Genera informes estructurados con diagnóstico por criterios y propuestas de mejora.

## Características

- **Evaluación automatizada** de documentos contra 34 criterios de comunicación clara
- **Soporte multi-formato**: PDF, DOCX y texto plano
- **Informe visual** con semáforos de cumplimiento (🔴 Crítico / 🟡 Mejorable / 🟢 Correcto)
- **Análisis en 5 pasos**: Planificación, Estructura, Redacción, Edición y Validación
- **Descarga del informe** en formato Markdown
- **Interfaz intuitiva** construida con Streamlit

## Requisitos

- Python 3.11+
- API Key de Anthropic (Claude)

## Instalación

1. Clona el repositorio:
```bash
git clone https://github.com/Akitamo/ComunicacionClara.git
cd ComunicacionClara
```

2. Instala las dependencias:
```bash
pip install -r requirements.txt
```

3. Configura tu API Key de Anthropic:

**Opción A** - Archivo de secrets (recomendado):
```bash
# Crea el archivo .streamlit/secrets.toml
echo 'ANTHROPIC_API_KEY = "sk-ant-tu-api-key"' > .streamlit/secrets.toml
```

**Opción B** - Ingresa la API Key en el sidebar de la aplicación

## Uso

Ejecuta la aplicación:
```bash
streamlit run app.py
```

La aplicación estará disponible en `http://localhost:8501`

### Flujo de trabajo

1. Sube un documento (PDF/DOCX) o pega el texto a analizar
2. Haz clic en "AUDITAR DOCUMENTO"
3. Revisa el informe con las métricas y hallazgos por paso
4. Descarga el informe en Markdown si lo necesitas

## Estructura del proyecto

```
ComunicacionClara/
├── app.py                    # Entry point Streamlit
├── app_ui_mockup.py          # Referencia visual del diseño
├── requirements.txt          # Dependencias Python
├── .streamlit/
│   ├── config.toml           # Tema visual
│   └── secrets.toml          # API keys (no commitear)
├── src/
│   ├── config.py             # Constantes y configuración
│   ├── extractors/
│   │   └── docx_extractor.py # Extracción de texto de Word
│   ├── evaluator/
│   │   ├── prompt_template.py # Prompt de comunicación clara
│   │   └── claude_client.py   # Cliente API Anthropic
│   └── ui/
│       ├── styles.py          # CSS injection
│       ├── components.py      # Widgets reutilizables
│       └── report_renderer.py # Renderizado del informe
├── docs/
│   └── prompt_comunicacion_clara.md  # Prompt documentado
└── tests/
    ├── test_basic.py          # Test de imports
    └── test_docx.py           # Test de extracción DOCX
```

## Criterios de evaluación

La auditoría evalúa **34 criterios** organizados en 5 pasos:

| Paso | Criterios | Enfoque |
|------|-----------|---------|
| 1. Planificación | 6 | Destinatario, propósito, contexto, información esencial |
| 2. Estructura | 7 | Inicio, cuerpo, conclusión, títulos, párrafos |
| 3. Redacción | 14 | Sintaxis, vocabulario, conectores, tono, transparencia |
| 4. Edición | 4 | Orden visual, negritas, mayúsculas, jerarquía |
| 5. Validación | 3 | Comprensión, completitud, naturalidad |

### Niveles de cumplimiento

- 🔴 **CRÍTICO**: Incumplimiento que impide comprensión o genera errores
- 🟡 **MEJORABLE**: Cumplimiento parcial que dificulta la lectura
- 🟢 **CORRECTO**: Cumple el criterio adecuadamente

## Tests

Ejecuta los tests básicos:
```bash
python tests/test_basic.py
python tests/test_docx.py
```

## Deploy en Streamlit Cloud

1. Sube el repositorio a GitHub
2. Ve a [share.streamlit.io](https://share.streamlit.io)
3. Conecta tu repositorio
4. Configura el secret `ANTHROPIC_API_KEY` en la configuración de la app
5. Despliega

## Tecnologías

- **[Streamlit](https://streamlit.io)** - Framework de interfaz web
- **[Anthropic Claude](https://anthropic.com)** - Modelo de IA para evaluación
- **[python-docx](https://python-docx.readthedocs.io)** - Extracción de documentos Word

## Licencia

Este proyecto es de uso interno para Ibermutua.

## Contacto

Para soporte o preguntas sobre el proyecto, contacta al equipo de desarrollo.
