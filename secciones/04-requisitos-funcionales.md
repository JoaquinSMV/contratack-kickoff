# 4. Requisitos funcionales

En este apartado vamos a definir qué debe hacer Contratack, escrito desde el punto de vista del usuario. Para ello, he seguido las recomendaciones de la norma IEEE 830: cada requisito lleva un identificador, una prioridad y un criterio de aceptación que se pueda comprobar.

Para leer las tablas hay que tener en cuenta lo siguiente:

**Prioridades:** **Alta** = imprescindible para el producto mínimo viable (MVP) · **Media** = importante, se implementa tras el MVP · **Baja** = deseable si el tiempo lo permite.

**Módulos:** **USR** = Gestión de usuarios · **CVM** = Ataca la oferta (CVMatch) · **CON** = Defiende tu contrato (LetraPequeña) · **DAT** = Datos y panel de mercado · **INF** = Informes e historial.

## 4.1 Gestión de usuarios (USR)

| ID | Nombre | Descripción | Prioridad | Criterio de aceptación | Módulo |
|---|---|---|---|---|---|
| RF-01 | Registro de usuario | El usuario puede crear una cuenta con correo electrónico y contraseña, o con su cuenta de Google. | Alta | Tras completar el registro, el usuario recibe un correo de verificación y puede iniciar sesión. No se permiten dos cuentas con el mismo correo. | USR |
| RF-02 | Inicio y cierre de sesión | El usuario registrado puede iniciar y cerrar sesión de forma segura. | Alta | Con credenciales válidas accede a su panel; con credenciales incorrectas se muestra un error sin indicar cuál de los dos campos falla. | USR |
| RF-03 | Gestión del perfil | El usuario puede consultar y editar sus datos básicos (nombre, sector de interés, provincia). | Media | Los cambios guardados se muestran correctamente al recargar la página. | USR |
| RF-04 | Eliminación de cuenta y datos | El usuario puede eliminar su cuenta y todos los documentos asociados (derecho de supresión del RGPD). | Alta | Tras confirmar la eliminación, la cuenta, los CV, los contratos y los informes desaparecen de la base de datos y del almacenamiento. | USR |

## 4.2 Ataca la oferta — CVMatch (CVM)

| ID | Nombre | Descripción | Prioridad | Criterio de aceptación | Módulo |
|---|---|---|---|---|---|
| RF-05 | Subida de CV | El usuario puede subir su currículum en formato PDF o DOCX. | Alta | El sistema acepta archivos PDF/DOCX de hasta 5 MB, extrae su texto y muestra un aviso si el archivo no es legible. | CVM |
| RF-06 | Introducción de la oferta | El usuario puede pegar el texto de una oferta de empleo o introducir su URL. | Alta | El sistema obtiene el texto de la oferta y muestra el título del puesto y la empresa detectados para que el usuario los confirme. | CVM |
| RF-07 | Cálculo del porcentaje de encaje | El sistema compara el CV con la oferta mediante *embeddings* semánticos y muestra un porcentaje de encaje de 0 a 100 %. | Alta | Se muestra el porcentaje junto con un desglose por categorías (habilidades técnicas, habilidades transversales, experiencia y formación). | CVM |
| RF-08 | Detección de habilidades que faltan | El sistema extrae las habilidades que pide la oferta y señala cuáles no aparecen en el CV. | Alta | Se muestra una lista de habilidades encontradas y otra de habilidades que faltan, ordenadas por importancia en la oferta. | CVM |
| RF-09 | Generación de CV adaptado | El sistema genera, con un modelo de lenguaje, una versión del CV adaptada a la oferta sin inventar experiencia ni formación. | Alta | El CV generado puede descargarse en PDF; solo reformula y reordena información presente en el CV original. | CVM |
| RF-10 | Simulación de entrevista | El sistema genera preguntas de entrevista probables para la oferta y da feedback a las respuestas escritas del usuario. | Baja | Se generan al menos 5 preguntas relacionadas con la oferta y se devuelve feedback a cada respuesta. | CVM |

## 4.3 Defiende tu contrato — LetraPequeña (CON)

| ID | Nombre | Descripción | Prioridad | Criterio de aceptación | Módulo |
|---|---|---|---|---|---|
| RF-11 | Subida de contrato | El usuario puede subir su contrato laboral en PDF, DOCX o fotografía. | Media | El sistema extrae el texto (con reconocimiento óptico de caracteres en el caso de las fotografías) y lo divide en cláusulas. | CON |
| RF-12 | Detección de cláusulas irregulares | El sistema clasifica cada cláusula como correcta, a revisar o potencialmente irregular, y explica el motivo en lenguaje sencillo. | Media | Cada cláusula marcada muestra su nivel de riesgo, una explicación y la referencia legal correspondiente (p. ej. artículo del Estatuto de los Trabajadores). | CON |
| RF-13 | Comprobación del periodo de prueba | El sistema detecta la duración del periodo de prueba y comprueba si supera el máximo legal según el tipo de contrato y la titulación. | Media | Si el periodo supera el máximo del artículo 14 del Estatuto de los Trabajadores, se muestra un aviso destacado. | CON |
| RF-14 | Comparación salarial | El sistema compara el salario del contrato con el salario mínimo interprofesional y con la media del mercado para ese puesto. | Media | Se muestra la diferencia en euros y en porcentaje respecto a ambas referencias. | CON |

## 4.4 Datos, informes e historial (DAT / INF)

| ID | Nombre | Descripción | Prioridad | Criterio de aceptación | Módulo |
|---|---|---|---|---|---|
| RF-15 | Recopilación de ofertas | El sistema recopila periódicamente ofertas de empleo públicas y extrae sus habilidades para alimentar la base de datos. | Alta | Un proceso programado añade ofertas nuevas al menos una vez por semana, sin duplicados. | DAT |
| RF-16 | Panel de habilidades demandadas | El usuario puede consultar un panel con las habilidades más demandadas, filtrando por sector y provincia. | Media | El panel muestra al menos un ranking de las 20 habilidades más pedidas y su evolución temporal, y responde a los filtros. | DAT |
| RF-17 | Historial de análisis | El usuario puede consultar todos sus análisis anteriores (CV y contratos) con fecha y resultado. | Media | El historial lista los análisis ordenados por fecha y permite abrir cada uno. | INF |
| RF-18 | Exportación de informes | El usuario puede descargar el informe de cualquier análisis en PDF. | Media | El PDF incluye el resultado, el desglose y las recomendaciones mostradas en pantalla. | INF |
| RF-19 | Valoración de resultados | El usuario puede valorar la utilidad de cada análisis (de 1 a 5 estrellas) y dejar un comentario. | Baja | La valoración se guarda asociada al análisis y se usa para medir la satisfacción (OE6). | INF |

## 4.5 Resumen

| Prioridad | Nº de requisitos | Requisitos |
|---|---|---|
| Alta (MVP) | 9 | RF-01, RF-02, RF-04, RF-05, RF-06, RF-07, RF-08, RF-09, RF-15 |
| Media | 8 | RF-03, RF-11, RF-12, RF-13, RF-14, RF-16, RF-17, RF-18 |
| Baja | 2 | RF-10, RF-19 |
| **Total** | **19** | |

He decidido que el MVP sea la gestión de usuarios y el módulo *Ataca la oferta*, y dejar *Defiende tu contrato* con prioridad media para hacerlo después, ya que al hacer el proyecto yo solo el mayor riesgo es abarcar demasiado (ver riesgo R1).
