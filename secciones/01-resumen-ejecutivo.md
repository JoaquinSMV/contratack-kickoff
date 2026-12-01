# 1. Resumen ejecutivo

## ¿Qué es el proyecto?
Contratack es una aplicación multiplataforma basada en inteligencia artificial que acompaña a las personas que buscan empleo durante todo el proceso de contratación: desde que encuentran una oferta hasta que firman su contrato. Su lema resume su propuesta: *«Ataca la oferta. Defiende tu contrato.»*

## ¿Qué problema resuelve?
Buscar trabajo en España es un proceso largo y desigual. Los candidatos envían decenas de currículums sin respuesta porque no saben hasta qué punto encajan con cada oferta ni qué deben mejorar, mientras que los sistemas automáticos de filtrado de las empresas descartan muchos CV antes de que un reclutador los lea. Y cuando por fin llega la oferta, pocos trabajadores revisan su contrato con detalle: periodos de prueba excesivos, cláusulas abusivas o salarios por debajo del convenio colectivo pasan desapercibidos porque el lenguaje jurídico resulta difícil y el asesoramiento profesional tiene un coste.

## ¿A quién va dirigido?
A personas que buscan empleo en España, especialmente jóvenes recién titulados y profesionales en cambio de sector.

## ¿Cómo lo resuelve?
Contratack se organiza en dos módulos que comparten una misma arquitectura de procesamiento de documentos:

- **Ataca la oferta (CVMatch):** el usuario sube su CV y una oferta de empleo. Mediante modelos de *embeddings* semánticos y extracción automática de habilidades, la aplicación calcula un porcentaje de encaje, identifica las competencias que faltan y genera, con un modelo de lenguaje (LLM), una versión del CV adaptada a la oferta. Además, un panel de datos muestra las habilidades más demandadas a partir de ofertas reales recopiladas.
- **Defiende tu contrato (LetraPequeña):** el usuario sube su contrato laboral y el sistema detecta y explica en lenguaje sencillo las cláusulas potencialmente abusivas, comprueba la duración del periodo de prueba y compara el salario con el convenio y con el mercado.

## ¿Cuál es el valor diferencial?
Las herramientas existentes cubren solo una parte del proceso: los portales de empleo publican ofertas, los optimizadores de CV mejoran el currículum y el análisis de contratos queda en manos de abogados o sindicatos. Contratack es la única solución que une ambos momentos en una sola aplicación, adaptada a la legislación laboral española, gratuita para el candidato y que explica el porqué de cada recomendación en lugar de dar una respuesta opaca.

## Objetivo principal en este ciclo formativo
Diseñar, desarrollar y desplegar un producto mínimo viable (MVP) funcional de Contratack que integre modelos de inteligencia artificial reales (*embeddings*, clasificación de texto y LLM) dentro de una aplicación completa, y validarlo con usuarios reales antes de la presentación final del curso.
