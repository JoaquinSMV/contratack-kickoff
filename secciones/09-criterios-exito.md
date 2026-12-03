# 9. Criterios de éxito del proyecto

En este apartado vamos a definir qué tiene que cumplirse para dar el proyecto por bueno. Consideraremos que Contratack ha salido bien si, el día de la presentación final (15/06/2027), se cumple lo siguiente:

| ID | Criterio de éxito | Cómo se mide |
|---|---|---|
| CE1 | El **100 %** de los requisitos funcionales de prioridad alta y al menos el **75 %** de los de prioridad media están implementados y superan sus criterios de aceptación. | Lista de comprobación de los criterios de aceptación de la sección 4. |
| CE2 | Los modelos de IA alcanzan las métricas de calidad definidas: **F1 ≥ 0,80** en la extracción de habilidades y **recall ≥ 0,75** en la detección de cláusulas irregulares. | Evaluación sobre los conjuntos de prueba anotados (T5.2). |
| CE3 | El análisis CV-oferta se completa en **≤ 10 segundos** en el 95 % de los casos. | Registro de tiempos de respuesta de la API en producción. |
| CE4 | La aplicación obtiene una puntuación **SUS ≥ 70** y al menos el **90 %** de los usuarios de prueba completa un análisis sin ayuda. | Cuestionario SUS y observación en las pruebas de usabilidad (T5.3). |
| CE5 | La aplicación está desplegada y accesible mediante una URL pública con una **disponibilidad ≥ 99 %** durante el último mes del proyecto. | Informe de UptimeRobot. |
| CE6 | Al menos **20 usuarios reales** han probado la aplicación con una **valoración media ≥ 4 sobre 5**. | Valoraciones registradas en la aplicación (RF-19) y formulario de validación. |
| CE7 | El análisis de seguridad no detecta **ninguna vulnerabilidad crítica ni alta** y se cumplen todas las medidas de privacidad de RNF-07. | Informe de OWASP ZAP y revisión de la lista de medidas RGPD. |
| CE8 | La documentación técnica está completa y **un desarrollador externo puede desplegar el proyecto** siguiendo únicamente las instrucciones del README. | Prueba de despliegue realizada por un compañero del ciclo. |
| CE9 | El gasto total en servicios externos **no supera los 20 €** y el proyecto se entrega **dentro de los plazos** del Gantt, con una desviación máxima de 2 semanas en el total. | Facturación de los proveedores y comparación de fechas reales con el Gantt. |
