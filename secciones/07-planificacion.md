# 7. Diagrama de planificación

En este apartado vamos a ver cómo vamos a repartir el trabajo a lo largo del curso 2026-2027, desde el Kick-Off en diciembre hasta la presentación final en junio.

Al hacer el proyecto yo solo y a la vez que el resto de módulos, he calculado una dedicación de unas **10-11 horas por semana**, con algo más en las semanas de entrega. He puesto las fases una detrás de otra para centrarme en un bloque cada vez, y las fechas cuadran con las de los objetivos específicos (apartado 3.2).

## 7.1 Diagrama de Gantt

El diagrama de Gantt con las seis fases que pide el enunciado nos queda así:

![Diagrama de Gantt de Contratack](../assets/gantt.svg)

*Figura 2. Diagrama de Gantt del proyecto Contratack.*

| Fase | Nombre | Inicio | Fin | Duración | Responsable | Objetivos que cubre |
|---|---|---|---|---|---|---|
| F1 | Kick-Off y definición de requisitos | 01/12/2026 | 06/12/2026 | 1 semana | Joaquín Salvador Martín | OE1 |
| F2 | Diseño de la arquitectura y prototipado UI | 07/12/2026 | 10/01/2027 | 5 semanas | Joaquín Salvador Martín | Ninguno directo (prepara OE3-OE5) |
| F3 | Desarrollo del backend, base de datos y motor de IA | 11/01/2027 | 28/02/2027 | 7 semanas | Joaquín Salvador Martín | OE2, OE3 |
| F4 | Desarrollo del frontend y lógica de negocio | 01/03/2027 | 11/04/2027 | 6 semanas | Joaquín Salvador Martín | OE4 |
| F5 | Integración, pruebas y corrección de errores | 12/04/2027 | 16/05/2027 | 5 semanas | Joaquín Salvador Martín | OE5 |
| F6 | Despliegue, documentación técnica y presentación final | 17/05/2027 | 15/06/2027 | 4,5 semanas | Joaquín Salvador Martín | OE6, OE7 |

Los hitos principales son:
- 06/12/2026: entrega del DIP, fin de F1.
- 28/02/2027: MVP de CVMatch. El módulo *Ataca la oferta* funciona de principio a fin en el backend. Es el punto de control más importante: si hay retraso, se aplica el plan de contingencia del riesgo R1 (sección 8).
- 15/06/2027: presentación final.

A la fase F2 le he dado más semanas pero menos horas por semana, ya que coincide con las vacaciones de Navidad.

## 7.2 Desglose de tareas (WBS simplificado)

| Fase | Tarea | Descripción | Responsable | Horas est. |
|---|---|---|---|---|
| F1 | T1.1 Investigación y elección de la idea | Análisis del problema, de soluciones existentes y del valor diferencial. | Joaquín Salvador Martín | 3 |
| F1 | T1.2 Público objetivo | Segmentación, User Personas y mapas de empatía. | Joaquín Salvador Martín | 4 |
| F1 | T1.3 Objetivos y requisitos | Objetivos SMART, requisitos funcionales y no funcionales. | Joaquín Salvador Martín | 6 |
| F1 | T1.4 Arquitectura inicial y planificación | Diagrama de arquitectura, stack, Gantt, WBS y riesgos. | Joaquín Salvador Martín | 6 |
| F1 | T1.5 Maquetación y revisión del DIP | Formato, revisión ortográfica, exportación a PDF y entrega. | Joaquín Salvador Martín | 4 |
| F1 | T1.6 Preparación de la presentación del Kick-Off | Diapositivas y ensayo de la exposición oral. | Joaquín Salvador Martín | 4 |
| | | | **Subtotal F1** | **27** |
| F2 | T2.1 Modelo de datos | Diagrama entidad-relación y definición de tablas (usuarios, ofertas, análisis, cláusulas). | Joaquín Salvador Martín | 6 |
| F2 | T2.2 Diseño de la API | Definición de los *endpoints* REST en formato OpenAPI. | Joaquín Salvador Martín | 5 |
| F2 | T2.3 Wireframes y prototipo UI | Bocetos y prototipo navegable en Figma de los flujos principales. | Joaquín Salvador Martín | 12 |
| F2 | T2.4 Selección y prueba de modelos de IA | Comparativa de modelos de *embeddings* y de LLM en español con una muestra de CV y ofertas. | Joaquín Salvador Martín | 10 |
| F2 | T2.5 Configuración del entorno | Repositorio, Docker, integración continua (GitHub Actions) y proyecto en Supabase. | Joaquín Salvador Martín | 6 |
| | | | **Subtotal F2** | **39** |
| F3 | T3.1 Base de datos y autenticación | Creación de tablas, migraciones e integración de Supabase Auth en la API. | Joaquín Salvador Martín | 10 |
| F3 | T3.2 Pipeline de ofertas | Scraper, limpieza, deduplicado y carga semanal de ofertas. | Joaquín Salvador Martín | 16 |
| F3 | T3.3 Extracción de texto | Lectura de PDF y DOCX, OCR de imágenes y anonimización de datos personales. | Joaquín Salvador Martín | 8 |
| F3 | T3.4 Extracción de habilidades | Diccionario de habilidades, modelo spaCy y etiquetado manual de 50 ofertas para evaluar. | Joaquín Salvador Martín | 14 |
| F3 | T3.5 Motor de encaje | Cálculo de *embeddings*, similitud y porcentaje de encaje con desglose por categorías. | Joaquín Salvador Martín | 12 |
| F3 | T3.6 Generación del CV adaptado | Integración del LLM con instrucciones que impiden inventar información. | Joaquín Salvador Martín | 10 |
| F3 | T3.7 Endpoints y pruebas de CVMatch | API del módulo y pruebas automáticas con pytest. | Joaquín Salvador Martín | 8 |
| | | | **Subtotal F3** | **78** |
| F4 | T4.1 Base del frontend | Estructura de la PWA, navegación, registro e inicio de sesión. | Joaquín Salvador Martín | 10 |
| F4 | T4.2 Vistas de CVMatch | Subida de CV, introducción de la oferta y pantalla de resultados. | Joaquín Salvador Martín | 12 |
| F4 | T4.3 Conjunto de contratos | Recopilación y anotación de 30 contratos y plantillas oficiales. | Joaquín Salvador Martín | 10 |
| F4 | T4.4 Clasificador de cláusulas | Modelo de clasificación y reglas legales (periodo de prueba, salario mínimo). | Joaquín Salvador Martín | 14 |
| F4 | T4.5 RAG legal | Indexación del Estatuto de los Trabajadores y generación de explicaciones. | Joaquín Salvador Martín | 10 |
| F4 | T4.6 Vistas de contratos | Subida del contrato e informe de cláusulas. | Joaquín Salvador Martín | 8 |
| F4 | T4.7 Panel, historial y exportación | Panel de habilidades demandadas, historial de análisis e informes en PDF. | Joaquín Salvador Martín | 10 |
| | | | **Subtotal F4** | **74** |
| F5 | T5.1 Pruebas de integración | Pruebas de extremo a extremo de los flujos principales. | Joaquín Salvador Martín | 10 |
| F5 | T5.2 Evaluación de los modelos | Medición de F1 y *recall* frente a los conjuntos de prueba (RNF-08). | Joaquín Salvador Martín | 8 |
| F5 | T5.3 Pruebas de usabilidad | Sesiones con 10 usuarios y cuestionario SUS (RNF-03). | Joaquín Salvador Martín | 8 |
| F5 | T5.4 Auditoría de seguridad | Análisis con OWASP ZAP y revisión de la gestión de datos personales. | Joaquín Salvador Martín | 4 |
| F5 | T5.5 Corrección de errores | Resolución de los fallos detectados en las pruebas. | Joaquín Salvador Martín | 12 |
| | | | **Subtotal F5** | **42** |
| F6 | T6.1 Despliegue en producción | Publicación en Vercel y Render, dominio, HTTPS y monitorización. | Joaquín Salvador Martín | 6 |
| F6 | T6.2 Validación con usuarios | Prueba con al menos 20 usuarios y recogida de valoraciones. | Joaquín Salvador Martín | 6 |
| F6 | T6.3 Documentación técnica | README de instalación y despliegue, y documentación de la API. | Joaquín Salvador Martín | 8 |
| F6 | T6.4 Memoria final | Documento final del proyecto con resultados y conclusiones. | Joaquín Salvador Martín | 8 |
| F6 | T6.5 Presentación y difusión | Presentación final, vídeo de demostración y publicación en LinkedIn. | Joaquín Salvador Martín | 8 |
| | | | **Subtotal F6** | **36** |
| | | | **TOTAL DEL PROYECTO** | **296 horas** |

## 7.3 Resumen de esfuerzo por fase

| Fase | Horas | % del total (redondeado) | Semanas | Horas/semana |
|---|---|---|---|---|
| F1 | 27 | 9 % | 1 | 27 |
| F2 | 39 | 13 % | 5 | 7,8 |
| F3 | 78 | 26 % | 7 | 11,1 |
| F4 | 74 | 25 % | 6 | 12,3 |
| F5 | 42 | 14 % | 5 | 8,4 |
| F6 | 36 | 12 % | 4,5 | 8 |
| **Total** | **296** | **100 %** | **28,5** | **10,4 (media)** |

Las fases F3 y F4 se llevan la mitad de las horas, ya que es donde desarrollamos los modelos de IA. F1 tiene muchas horas en una sola semana porque coincide con la entrega de este documento.
