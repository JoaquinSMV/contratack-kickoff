# 6. Arquitectura y stack tecnológico propuesto

En este apartado vamos a explicar las decisiones técnicas con las que arrancamos. No es un diseño definitivo, ya que lo iremos afinando en la fase F2 (Diseño de la arquitectura y prototipado UI), pero sí he querido justificar cada elección.

## 6.1 Diagrama de arquitectura

En primer lugar, tal y como nos exige el enunciado, hemos hecho el diagrama de bloques en draw.io. Nos queda de la siguiente forma:

![Arquitectura de Contratack](../assets/arquitectura.png)

*Figura 1. Arquitectura por capas de Contratack.*

La arquitectura es cliente-servidor por capas. Entre la interfaz y todo lo demás ponemos una API REST, con lo cual la parte visual no sabe nada de cómo funcionan los modelos de IA por dentro. Vamos capa por capa:

- Capa de presentación: Una aplicación web progresiva (PWA) hecha con React. Funciona en cualquier navegador y se puede instalar en el móvil como si fuera una app normal. Se comunica con el backend por HTTPS, mandando los datos en JSON y un token JWT (una especie de credencial firmada) que dice qué usuario hace la petición.
- Capa de aplicación: Una API REST hecha con FastAPI y metida en un contenedor Docker. Tiene un servicio por módulo (usuarios, CVMatch, contratos y panel e informes); cada servicio comprueba los datos que le llegan, llama a los modelos de IA que hagan falta y guarda el resultado.
- Capa de inteligencia artificial: He decidido separarla de la API para poder cambiar o mejorar un modelo sin tocar el resto. Dentro tenemos:
  - Extracción de documentos: Saca el texto de los PDF y DOCX con PyMuPDF, y de las fotos con Tesseract OCR (reconocimiento de texto en imágenes).
  - Embeddings semánticos: Convierten el CV y la oferta en vectores de números y calculan lo parecidos que son. De aquí sale el porcentaje de encaje.
  - Extracción de habilidades: Un modelo de spaCy que reconoce entidades, junto con un diccionario de habilidades, para sacar las competencias del CV y de la oferta.
  - Clasificador de cláusulas: Un modelo de scikit-learn que clasifica el texto de cada cláusula, apoyado en reglas legales concretas (por ejemplo, el máximo del periodo de prueba).
  - Generación y explicación (LLM + RAG): El modelo de lenguaje genera el CV adaptado y explica los resultados. En los contratos usamos RAG (generación aumentada por recuperación), es decir, antes de que el modelo responda buscamos los artículos del Estatuto de los Trabajadores y del convenio que tienen que ver, y se los pasamos, para que la explicación salga de la ley y no de lo que el modelo "recuerda".
- Capa de datos: PostgreSQL con la extensión pgvector, que nos deja guardar en la misma base de datos los datos normales (usuarios, ofertas, análisis) y los vectores de los embeddings, y buscar por parecido. Los documentos originales van a un almacenamiento de archivos aparte y se borran solos a los 30 días.
- Pipeline de datos: Un proceso que se ejecuta una vez por semana, recoge ofertas públicas, las limpia, quita las repetidas, saca sus habilidades y las guarda en la base de datos. De aquí se alimenta el panel de habilidades más pedidas.

Por último, los servicios externos que usamos son la autenticación (Supabase Auth, con correo y con Google), la API del modelo de lenguaje (Groq, con Mistral o Gemini de respaldo), las fuentes legales públicas (BOE, convenios colectivos y salario mínimo interprofesional) y los portales de empleo.

### Flujo principal: análisis CV-oferta
Para que se entienda cómo encajan las capas, este sería el recorrido cuando un usuario analiza su CV contra una oferta:

1. El usuario sube su CV y pega la oferta en la aplicación.
2. La API saca el texto de los dos documentos y quita los datos personales (nombre, DNI, dirección) antes de mandar nada fuera.
3. Calculamos los embeddings y lo parecidos que son el CV y la oferta, que es el porcentaje de encaje.
4. Sacamos las habilidades de los dos textos y las comparamos para ver cuáles faltan.
5. El LLM genera el CV adaptado y la explicación de los resultados.
6. Guardamos el resultado en la base de datos y se lo mostramos al usuario.

## 6.2 Stack tecnológico

| Capa / Componente | Tecnología propuesta | Justificación |
|---|---|---|
| Frontend | React 18 + TypeScript + Vite + Tailwind CSS, como PWA | React es la librería de interfaces más usada en el mercado y tiene muchísimas librerías y documentación. TypeScript reduce errores al tipar los datos que llegan de la API. Una PWA cumple el requisito multiplataforma (RNF-05) con un único código: funciona en móvil y escritorio sin publicar en tiendas de apps. |
| Backend / API | Python 3.12 + FastAPI | Python es el lenguaje de referencia en IA, por lo que la API y los modelos comparten lenguaje y librerías. FastAPI es asíncrono (adecuado para esperar respuestas del LLM sin bloquear), valida los datos automáticamente y genera la documentación de la API (OpenAPI) sin esfuerzo adicional. |
| Modelos de IA (locales) | sentence-transformers (modelo multilingüe), spaCy, scikit-learn, Tesseract | Los modelos de *embeddings* multilingües preentrenados funcionan bien en español y se ejecutan en CPU, gratis y sin enviar datos fuera, y en el portátil se pueden acelerar con la GPU, aunque no hace falta. spaCy y scikit-learn son estándares, ligeros y bien documentados. |
| Modelo de lenguaje (LLM) | **Groq** (plan gratuito, modelos abiertos como Llama) · respaldo: **Mistral** o **Google Gemini** · local: **Ollama** | Groq ofrece un plan gratuito con modelos abiertos de buena calidad en español y una velocidad de respuesta muy alta, que ayuda a cumplir RNF-01. Su API es compatible con la de OpenAI, por lo que el LLM queda detrás de una capa de abstracción: cambiar de proveedor es cambiar la configuración, sin tocar el código (RNF-10, riesgo R4). Ollama permite ejecutar un modelo pequeño en local para las pruebas con datos sensibles, sin que salgan del equipo. |
| Base de datos | PostgreSQL + pgvector (Supabase) | Una única base de datos para datos relacionales y vectores, lo que evita mantener una base de datos vectorial aparte. Supabase ofrece un plan gratuito suficiente para el proyecto, copias de seguridad y almacenamiento de archivos integrado. |
| Autenticación | Supabase Auth (JWT + Google OAuth) | Implementar la autenticación desde cero es costoso y arriesgado. Supabase Auth ofrece registro, verificación por correo, inicio de sesión con Google y tokens JWT ya probados en producción (RF-01, RF-02, RNF-02). |
| Despliegue / hosting | Frontend en Vercel · Backend en Render (contenedor Docker) | Ambos tienen planes gratuitos, despliegue automático desde GitHub y HTTPS incluido. Con Docker el backend funciona igual en local y en la nube (RNF-06). |
| Pipeline de datos | Scrapy + pandas + GitHub Actions | Scrapy es el framework de referencia para recopilar datos web de forma estructurada y respetando las normas de cada sitio. pandas permite limpiar y transformar los datos. GitHub Actions ejecuta el proceso semanalmente sin necesidad de un servidor propio. |
| Pruebas y calidad | pytest, Vitest, Ruff, ESLint | Herramientas estándar para pruebas automáticas y revisión de estilo en Python y TypeScript, necesarias para cumplir RNF-06. |
| Control de versiones | Git + GitHub | Seguimiento de cambios, historial de commits evaluable y despliegue automático a Vercel y Render. |
| Gestión de proyecto | GitHub Projects (tablero Kanban) | Integra las tareas con el código y los commits en la misma plataforma. Al ser un proyecto individual, no es necesario un software de gestión adicional. |
| Monitorización | UptimeRobot | Monitor gratuito que comprueba cada 5 minutos que la aplicación está accesible y mide la disponibilidad (RNF-04). |
