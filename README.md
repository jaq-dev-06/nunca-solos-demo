# Nunca solos (demo)

Prototipo en Python de un asistente de compañía para personas que viven solas. Charla con la persona todos los días y, si ella lo elige, avisa a un contacto de confianza cuando no responde.

> Proyecto de aprendizaje. Todos los datos que aparecen son inventados.

## Qué hace hoy
- **Charla diaria:** pregunta cómo se siente y, si no hay respuesta, avisa al contacto con la hora de la pregunta.
- **Remedios:** recuerda cada remedio y registra si fue tomado.
- **Comidas:** pregunta qué va a comer y si le gustó; también guarda cuando no responde.
- **Clima:** cuenta el clima de su localidad usando la API gratuita Open-Meteo.
- **Informe del día:** resume todo lo anterior para la familia.

## Cómo usarlo
1. Instalar Python 3 (no necesita librerías externas).
2. Descargar `nunca_solos.py`.
3. Ejecutar en la terminal: `python nunca_solos.py`

Los datos se guardan en archivos JSON (`persona.json` y `registro.json`).

## Lo que practiqué
Diccionarios y listas, funciones, ciclos y condicionales, archivos JSON, manejo de errores con `try/except`, fechas y horas, y consumo de una API web.

## Próximos pasos
- Calendario con cumpleaños y programas
- Preguntas de la familia sobre el día
- Versión web instalable en el celular

## Importante
No es un dispositivo médico ni reemplaza un servicio de emergencias.
