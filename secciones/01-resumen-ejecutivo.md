# 1. Resumen ejecutivo

## ¿Qué es el proyecto?
Contratack es una aplicación multiplataforma con inteligencia artificial que acompaña a la persona que busca trabajo durante todo el proceso, desde que encuentra una oferta hasta que firma el contrato. El lema del proyecto lo resume bastante bien: *"Ataca la oferta. Defiende tu contrato."*

## ¿Qué problema resuelve?
Buscar trabajo en España es un proceso largo. Mandamos decenas de currículums sin recibir respuesta y no sabemos hasta qué punto encajamos con cada oferta ni qué deberíamos mejorar. Encima, muchas empresas usan filtros automáticos que descartan el CV antes de que lo lea una persona.

Y cuando por fin llega una oferta, casi nadie se lee el contrato con detalle. Periodos de prueba más largos de lo permitido, cláusulas abusivas o salarios por debajo del convenio colectivo pasan desapercibidos, ya que el lenguaje jurídico cuesta entenderlo y un abogado cuesta dinero.

## ¿A quién va dirigido?
A personas que buscan empleo en España, sobre todo jóvenes recién titulados y personas que quieren cambiar de sector.

## ¿Cómo lo resuelve?
La aplicación tiene dos módulos que comparten la misma forma de procesar los documentos:

- Ataca la oferta (CVMatch): El usuario sube su CV y una oferta de empleo. Con *embeddings* (convertir el texto en números para poder compararlo) y extracción automática de habilidades, la aplicación calcula un porcentaje de encaje, nos dice qué competencias faltan y genera con un modelo de lenguaje (LLM) una versión del CV adaptada a esa oferta. También tendrá un panel con las habilidades más pedidas, sacado de ofertas reales.
- Defiende tu contrato (LetraPequeña): El usuario sube su contrato de trabajo y la aplicación le marca las cláusulas que pueden ser abusivas, explicándolas con palabras sencillas, comprueba la duración del periodo de prueba y compara el salario con el convenio y con el mercado.

## ¿Cuál es el valor diferencial?
Lo que existe ahora cubre solo una parte del proceso. Los portales de empleo publican ofertas, hay herramientas que mejoran el CV y, para revisar un contrato, hay que ir a un abogado o a un sindicato.

Contratack junta los dos momentos en una sola aplicación, pensada para la legislación laboral española y gratuita para el candidato. También he decidido que cada resultado vaya siempre con su explicación, para que el usuario sepa por qué la aplicación le dice lo que le dice.

## ¿Cuál es el objetivo principal del proyecto en este ciclo formativo?
Diseñar, desarrollar y desplegar un producto mínimo viable (MVP) de Contratack que funcione de principio a fin, usando modelos de inteligencia artificial reales (*embeddings*, clasificación de texto y un LLM), y probarlo con usuarios reales antes de la presentación final del curso.
