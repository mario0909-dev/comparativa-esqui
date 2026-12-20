# Esquiar desde Salamanca

Web con todas las estaciones de esquí de España (y Grandvalira, en Andorra) vistas desde Salamanca: tiempo en coche, km, cotas, pendiente media, forfait, estado de la nieve y planes de un día, fin de semana o viaje. Incluye la comparativa de pistas con La Covatilla, perfiles dibujados a escala y un comparador interactivo.

Datos de pistas: [Alpturn](https://alpturn.com/) (OpenStreetMap vía OpenSkiMap, ODbL). Parte de nieve: infonieve.es (20/12/2026). Distancias aproximadas salvo La Covatilla. Datos orientativos: consulta siempre la web oficial de cada estación.

## Actualización automática

El estado de la nieve vive en `data/parte.json` y lo actualiza cada mañana de temporada una tarea programada de Claude, que sigue `CLAUDE.md` y el comando `/actualizar-nieve`. Para actualizarlo a mano con Claude Code: abre el repositorio y escribe `/actualizar-nieve`. Antes de publicar, ejecuta `python3 scripts/validar.py`.
