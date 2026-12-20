---
description: Actualiza data/parte.json con el parte de nieve de hoy y lo publica
---

Actualiza el estado de la nieve de la web siguiendo las reglas de CLAUDE.md.

1. Lee `data/estaciones.json` para tener la lista de `id` y `data/parte.json` para ver el parte anterior.
2. Descarga el parte de hoy de https://www.infonieve.es/parte-de-nieve/ con WebFetch. Pide la tabla completa: estado, km abiertos/total y espesor en cm de cada estación de España y de Grandvalira. Si el resultado viene cortado, vuelve a pedirlo con `offset` hasta tener todas.
3. Para cada `id` de `estaciones.json`, rellena `estado`, `km_abiertos`, `espesor_cm` y `nota`. Si una estación no aparece, deja su entrada anterior sin cambios y anótalo para el resumen.
   - Si infonieve marca «Uso turístico», usa `turistico`.
   - En La Covatilla, si sigue sin pistas abiertas, conserva la nota de uso turístico solo si el parte lo confirma.
   - Si encuentras una reapertura o apertura prevista, ponla en `nota` con la fecha (por ejemplo «Reapertura prevista el 22/12»).
4. Pon `fecha` con la fecha del parte (AAAA-MM-DD), `actualizado_en` con la fecha y hora actual de Madrid en formato ISO (obtenla con `TZ=Europe/Madrid date -Iseconds`) y `actualizado_por` con `"claude-code"`. La web muestra estos datos como «Última actualización».
5. Ejecuta `python3 scripts/validar.py`. Si falla, corrige y vuelve a ejecutarlo. No publiques nada que no pase la validación.
6. Si el parte no ha cambiado respecto al anterior salvo la fecha, actualiza igualmente la fecha.
7. Haz commit (`Parte de nieve AAAA-MM-DD: N abiertas`) y `git push` a `main`.
8. Termina con un resumen de 2-3 líneas: cuántas abiertas, la más cercana a Salamanca que esté abierta y cualquier estación que no hayas podido actualizar.
