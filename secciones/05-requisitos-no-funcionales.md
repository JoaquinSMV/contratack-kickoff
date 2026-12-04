# 5. Requisitos no funcionales

En este apartado vamos a definir cómo tiene que ser Contratack: su rendimiento, seguridad, calidad y límites técnicos. Cada requisito lleva una métrica o un umbral para poder comprobarlo.

Las seis primeras categorías son las que pide el enunciado. Como no se especifica qué poner en el séptimo, introduzco también privacidad, precisión de los modelos, explicabilidad y coste, ya que en un proyecto de IA que trabaja con CV y contratos son cosas que hay que medir:

| ID | Categoría | Descripción | Métrica o umbral | Prioridad |
|---|---|---|---|---|
| RNF-01 | Rendimiento | El análisis de encaje CV-oferta debe completarse en un tiempo que no haga abandonar al usuario. Las páginas deben cargar con rapidez. | Análisis CV-oferta ≤ 10 s en el percentil 95. Análisis de contrato ≤ 30 s. Carga inicial de la página ≤ 3 s en conexión 4G (medido con Lighthouse). | Alta |
| RNF-02 | Seguridad | Las comunicaciones y los datos deben estar protegidos frente a accesos no autorizados. | 100 % del tráfico por HTTPS (TLS 1.2 o superior). Contraseñas cifradas con *hash* bcrypt/argon2. Sesiones con token JWT que caduca en ≤ 24 h. 0 vulnerabilidades críticas en el análisis OWASP ZAP. | Alta |
| RNF-03 | Usabilidad | La aplicación debe poder usarse sin formación previa, incluso por usuarios con competencia digital media (persona Antonio). | Puntuación SUS ≥ 70. Cada flujo principal completable en ≤ 4 pasos. ≥ 90 % de los usuarios de prueba completan un análisis sin ayuda. | Alta |
| RNF-04 | Disponibilidad | La aplicación desplegada debe estar accesible de forma continuada durante el periodo de validación. | Disponibilidad ≥ 99 % mensual (medida con un monitor externo tipo UptimeRobot). | Media |
| RNF-05 | Portabilidad | La aplicación debe funcionar en cualquier dispositivo y navegador moderno sin instalación. | Funcionamiento correcto en las 2 últimas versiones de Chrome, Firefox, Safari y Edge, y en pantallas desde 360 px de ancho. Instalable como PWA. | Alta |
| RNF-06 | Mantenibilidad | El código debe ser fácil de entender, probar y modificar. | Cobertura de pruebas automáticas ≥ 60 % en el backend. Código formateado y validado con *linters* (Ruff / ESLint) en cada *commit*. Despliegue reproducible con Docker. | Media |
| RNF-07 | Privacidad y cumplimiento legal | Los datos personales de CV y contratos deben tratarse conforme al RGPD y la LOPDGDD. | Consentimiento explícito antes de subir documentos. Documentos eliminados automáticamente a los 30 días si el usuario no los guarda. Ningún dato personal enviado a servicios externos sin anonimizar nombre, DNI y dirección. | Alta |
| RNF-08 | Precisión de los modelos de IA | Los resultados de la IA deben ser lo bastante acertados como para ser útiles. | Extracción de habilidades con F1 ≥ 0,80. Detección de cláusulas irregulares con *recall* ≥ 0,75, medidos sobre conjuntos de prueba anotados manualmente. | Alta |
| RNF-09 | Explicabilidad | Cada resultado generado por la IA debe ir acompañado de una explicación comprensible para el usuario. | 100 % de los porcentajes de encaje con desglose por categorías. 100 % de las cláusulas marcadas con explicación y referencia legal. | Media |
| RNF-10 | Coste y eficiencia | El coste de funcionamiento debe ser sostenible para un proyecto sin financiación. | Coste medio por análisis ≤ 0,01 € en llamadas a APIs de IA. Gasto total en APIs ≤ 20 € durante el proyecto. | Media |
