# 6. Arquitectura y stack tecnológico propuesto

Esta sección recoge las decisiones técnicas iniciales. No es un diseño definitivo, sino una propuesta justificada que se refinará en la fase F2 (Diseño de la arquitectura y prototipado UI).

## 6.1 Diagrama de arquitectura

![Arquitectura de Contratack](../assets/arquitectura.png)

*Figura 1. Arquitectura por capas de Contratack.*

Contratack sigue una **arquitectura cliente-servidor en capas**, con una API REST que separa la interfaz de la lógica de negocio y de los modelos de IA:

1. **Capa de presentación.** Una aplicación web progresiva (PWA) en React que funciona en cualquier navegador y puede instalarse en el móvil como una app nativa. Se comunica con el backend mediante peticiones HTTPS con datos en JSON y un token JWT que identifica al usuario.
2. **Capa de aplicación.** Una API REST en FastAPI, empaquetada en un contenedor Docker, que contiene un servicio por módulo: usuarios, CVMatch, contratos y panel e informes. Cada servicio valida los datos de entrada, orquesta los modelos de IA y guarda los resultados.
3. **Capa de inteligencia artificial.** Los componentes de IA son independientes de la API para poder sustituirlos o mejorarlos sin tocar el resto:
   - **Extracción de documentos:** obtiene el texto de los PDF/DOCX (PyMuPDF) y de las fotografías (Tesseract OCR).
   - **Embeddings semánticos:** convierten el CV y la oferta en vectores numéricos y calculan su similitud. Es la base del porcentaje de encaje.
   - **Extracción de habilidades:** un modelo de reconocimiento de entidades (spaCy) combinado con un diccionario de habilidades identifica las competencias de CV y ofertas.
   - **Clasificador de cláusulas:** un modelo de clasificación de texto (scikit-learn sobre *embeddings*) combinado con reglas legales explícitas (p. ej. el máximo del periodo de prueba) marca las cláusulas irregulares.
   - **Generación y explicación (LLM + RAG):** un modelo de lenguaje genera el CV adaptado y explica cada resultado. Para el análisis de contratos se usa recuperación aumentada (RAG): antes de responder, el sistema busca los artículos relevantes del Estatuto de los Trabajadores y del convenio, y se los proporciona al modelo para que sus explicaciones se basen en la ley y no en su memoria.
4. **Capa de datos.** PostgreSQL con la extensión **pgvector**, que permite guardar en la misma base de datos tanto los datos relacionales (usuarios, ofertas, análisis) como los vectores de los *embeddings*, y hacer búsquedas por similitud. Los documentos originales se guardan en un almacenamiento de archivos separado y se eliminan automáticamente a los 30 días.
5. **Pipeline de datos.** Un proceso programado semanalmente recopila ofertas públicas, las limpia, elimina duplicados, extrae sus habilidades y las carga en la base de datos. Alimenta el panel de habilidades demandadas y mejora la extracción de habilidades.

**Servicios externos:** autenticación (Supabase Auth con correo y Google), API del modelo de lenguaje (Groq, con Mistral o Gemini como respaldo), fuentes legales públicas (BOE, convenios colectivos, salario mínimo interprofesional) y portales de empleo.

### Flujo principal: análisis CV-oferta
1. El usuario sube su CV y pega la oferta en la PWA.
2. La API extrae el texto de ambos documentos y elimina los datos personales identificativos (nombre, DNI, dirección) antes de cualquier llamada externa.
3. Se calculan los *embeddings* y la similitud entre CV y oferta (porcentaje de encaje).
4. Se extraen las habilidades de ambos textos y se comparan (habilidades que faltan).
5. El LLM genera el CV adaptado y la explicación de los resultados.
6. El resultado se guarda en la base de datos y se muestra al usuario.

## 6.2 Stack tecnológico

| Capa / Componente | Tecnología propuesta | Justificación |
|---|---|---|
| Frontend | React 18 + TypeScript + Vite + Tailwind CSS, como PWA | React es la librería de interfaces más usada en el mercado y tiene un gran ecosistema. TypeScript reduce errores al tipar los datos que llegan de la API. Una PWA cumple el requisito multiplataforma (RNF-05) con un único código: funciona en móvil y escritorio sin publicar en tiendas de apps. |
| Backend / API | Python 3.12 + FastAPI | Python es el lenguaje de referencia en IA, por lo que la API y los modelos comparten lenguaje y librerías. FastAPI es asíncrono (adecuado para esperar respuestas del LLM sin bloquear), valida los datos automáticamente y genera la documentación de la API (OpenAPI) sin esfuerzo adicional. |
| Modelos de IA (locales) | sentence-transformers (modelo multilingüe), spaCy, scikit-learn, Tesseract | Los modelos de *embeddings* multilingües preentrenados funcionan bien en español y se ejecutan en CPU, gratis y sin enviar datos fuera, lo que respeta la restricción de no disponer de GPU. spaCy y scikit-learn son estándares, ligeros y bien documentados. |
| Modelo de lenguaje (LLM) | **Groq** (plan gratuito, modelos abiertos como Llama) · respaldo: **Mistral** o **Google Gemini** · local: **Ollama** | Groq ofrece un plan gratuito con modelos abiertos de buena calidad en español y una velocidad de respuesta muy alta, que ayuda a cumplir RNF-01. Su API es compatible con la de OpenAI, por lo que el LLM queda detrás de una capa de abstracción: cambiar de proveedor es cambiar la configuración, sin tocar el código (RNF-10, riesgo R4). Ollama permite ejecutar un modelo pequeño en local para las pruebas con datos sensibles, sin que salgan del equipo. |
| Base de datos | PostgreSQL + pgvector (Supabase) | Una única base de datos para datos relacionales y vectores, lo que evita mantener una base de datos vectorial aparte. Supabase ofrece un plan gratuito suficiente para el proyecto, copias de seguridad y almacenamiento de archivos integrado. |
| Autenticación | Supabase Auth (JWT + Google OAuth) | Implementar la autenticación desde cero es costoso y arriesgado. Supabase Auth ofrece registro, verificación por correo, inicio de sesión con Google y tokens JWT ya probados en producción (RF-01, RF-02, RNF-02). |
| Despliegue / hosting | Frontend en Vercel · Backend en Render (contenedor Docker) | Ambos tienen planes gratuitos, despliegue automático desde GitHub y HTTPS incluido. Docker garantiza que el backend funciona igual en local y en la nube (RNF-06). |
| Pipeline de datos | Scrapy + pandas + GitHub Actions | Scrapy es el framework de referencia para recopilar datos web de forma estructurada y respetando las normas de cada sitio. pandas permite limpiar y transformar los datos. GitHub Actions ejecuta el proceso semanalmente sin necesidad de un servidor propio. |
| Pruebas y calidad | pytest, Vitest, Ruff, ESLint | Herramientas estándar para pruebas automáticas y revisión de estilo en Python y TypeScript, necesarias para cumplir RNF-06. |
| Control de versiones | Git + GitHub | Seguimiento de cambios, historial de commits evaluable y despliegue automático a Vercel y Render. |
| Gestión de proyecto | GitHub Projects (tablero Kanban) | Integra las tareas con el código y los commits en la misma plataforma. Al ser un proyecto individual, no es necesario un software de gestión adicional. |
| Monitorización | UptimeRobot | Monitor gratuito que comprueba cada 5 minutos que la aplicación está accesible y mide la disponibilidad (RNF-04). |
