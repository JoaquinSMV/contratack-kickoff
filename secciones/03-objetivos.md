# 3. Objetivos del proyecto

En este apartado vamos a fijar qué queremos conseguir con el proyecto, en tres niveles: el objetivo general, los objetivos específicos y las restricciones y supuestos de los que partimos.

## 3.1 Objetivo general

**Desarrollar y desplegar una aplicación web multiplataforma basada en modelos de inteligencia artificial que permita a las personas que buscan empleo en España medir y mejorar el encaje de su currículum con una oferta de trabajo y detectar cláusulas irregulares en su contrato laboral antes de firmarlo.**

Este objetivo se puede comprobar: al terminar el proyecto deberemos tener una aplicación accesible desde internet en la que un usuario pueda hacer los dos análisis (CV frente a oferta y análisis de contrato) de principio a fin.

## 3.2 Objetivos específicos

Para los objetivos específicos hemos seguido el criterio SMART, que significa que cada uno tiene que ser específico, medible, alcanzable, relevante y con fecha:

| # | Objetivo específico | Indicador de éxito | Fecha estimada |
|---|---|---|---|
| OE1 | Definir el alcance, los requisitos y la planificación del proyecto en el Documento de Inicio de Proyecto (DIP). | DIP entregado en plazo con todas las secciones obligatorias y validado por el profesor. | 06/12/2026 |
| OE2 | Construir un conjunto de datos de ofertas de empleo reales del mercado español para alimentar el módulo CVMatch y el panel de habilidades demandadas. | ≥ 2.000 ofertas recopiladas, limpiadas y almacenadas en la base de datos, con habilidades extraídas. | 31/01/2027 |
| OE3 | Implementar el motor de encaje CV-oferta mediante *embeddings* semánticos y extracción de habilidades. | Porcentaje de encaje calculado en < 10 s y coincidencia ≥ 80 % entre las habilidades detectadas y una muestra de 50 ofertas etiquetadas manualmente. | 28/02/2027 |
| OE4 | Implementar el módulo de análisis de contratos laborales capaz de detectar cláusulas irregulares y explicarlas en lenguaje sencillo. | Detección correcta (*recall*) ≥ 75 % de las cláusulas irregulares en un conjunto de prueba de 30 contratos anotados. | 31/03/2027 |
| OE5 | Desarrollar una interfaz web *responsive* que permita completar cada flujo en pocos pasos. | Flujo completo en ≤ 4 pasos; puntuación SUS (System Usability Scale) ≥ 70 en pruebas con 10 usuarios. | 30/04/2027 |
| OE6 | Desplegar la aplicación en la nube y validarla con usuarios reales. | Aplicación accesible por URL pública, con ≥ 20 usuarios de prueba y valoración media ≥ 4/5. | 31/05/2027 |
| OE7 | Documentar técnicamente el proyecto y presentarlo públicamente. | README que permita a un tercero desplegar el proyecto; presentación final realizada y publicación del proyecto en LinkedIn. | 15/06/2027 |

## 3.3 Restricciones y supuestos

### Restricciones
- Tiempo: El proyecto debe completarse dentro del curso académico 2026-2027, compaginándolo con el resto de módulos del ciclo. La fase de Kick-Off dispone de solo 5 días.
- Equipo: El proyecto al final lo tengo que desarrollar yo solo, así que me toca hacer todos los roles (gestión, análisis, desarrollo, ciencia de datos, pruebas y documentación). Esto limita mucho las horas y me obliga a elegir qué hago primero.
- Presupuesto: Coste cero o mínimo. Solo se usarán herramientas gratuitas, *tiers* gratuitos de servicios en la nube y créditos educativos; el gasto en APIs de modelos de lenguaje no superará 20 € durante todo el proyecto, y se prevé que sea de 0 € usando el plan gratuito de Groq.
- Tecnología: Trabajo con un portátil con una NVIDIA GeForce RTX 5060 Laptop (8 GB de memoria de vídeo) y 32 GB de RAM. Con eso puedo hacer ajustes ligeros de modelos y ejecutar un LLM pequeño en local con Ollama, pero no da para entrenar modelos grandes desde cero, así que usaremos modelos preentrenados.
- Legales: La aplicación tratará datos personales (CV y contratos), por lo que debe cumplir el RGPD y la LOPDGDD. La recopilación de ofertas debe respetar los términos de uso de cada portal. La aplicación orienta, pero no sustituye el asesoramiento jurídico profesional.
- Ámbito: El análisis de contratos se limita a contratos laborales sujetos a la legislación española y en idioma español.

### Supuestos
- Partimos de que los servicios gratuitos elegidos (alojamiento, base de datos y APIs de IA) mantendrán sus condiciones durante todo el desarrollo.
- Partimos de que existen suficientes ofertas de empleo públicas y accesibles para construir el conjunto de datos.
- Partimos de que es posible conseguir al menos 30 contratos laborales reales anonimizados o plantillas oficiales (por ejemplo, los modelos del SEPE) para construir el conjunto de prueba del módulo de contratos.
- Partimos de que se podrá contar con al menos 10-20 usuarios de prueba (compañeros de clase, familiares y contactos) para validar la aplicación.
- Partimos de que el profesor validará la idea sin cambios sustanciales de alcance.
