# Esquiar desde Salamanca

Web estática (GitHub Pages, rama `main`, carpeta raíz) que compara las estaciones de esquí de España vistas desde Salamanca y las pistas de La Covatilla con las del resto. Pública en https://mario0909-dev.github.io/comparativa-esqui/

## Estructura

- `index.html`: toda la página (HTML, CSS y JS en un archivo). Carga los datos con `fetch` desde `data/`.
- `data/parte.json`: **estado diario de la nieve**. Es el único archivo que cambia en las actualizaciones automáticas.
- `data/estaciones.json`: ficha fija de cada estación (zona, coordenadas, km, cotas, pendiente media, nivel, forfait, distancia y tiempo desde Salamanca). Solo cambia de temporada en temporada.
- `data/pistas.json`: datos pista a pista (longitud, desnivel, pendiente, tramo más duro) de Alpturn/OpenStreetMap. Casi nunca cambia.
- `scripts/validar.py`: valida los tres JSON. **Ejecútalo siempre antes de hacer commit.**
- `.claude/commands/actualizar-nieve.md`: procedimiento para actualizar el parte.

## Reglas

- Nunca inventes datos. Si una fuente no da un valor, déjalo en `null` (o como estaba, en `estaciones.json`) y dilo en el resumen.
- Fuente del parte: https://www.infonieve.es/parte-de-nieve/ (el parte oficial de cada estación sirve para confirmar).
- Los `id` de `parte.json` deben coincidir exactamente con los de `estaciones.json`. En infonieve, «Sierra de Béjar» es `Covatilla` y «Valle Laciana - Leitariegos» es `Leitariegos`.
- Estados válidos: `abierta`, `turistico`, `cerrada`, `sin_servicio`. Si no está abierta, `km_abiertos` y `espesor_cm` van a `null`.
- `actualizado_en` (fecha y hora ISO de Madrid) y `actualizado_por` (`claude-code` o `manual`) se muestran en la web como «Última actualización»: ponlos siempre que cambies `parte.json`.
- `nota`: texto breve en español (máx. 90 caracteres) solo si aporta algo del día, como una reapertura prevista o el uso turístico. Si no, cadena vacía.
- No toques `index.html` en una actualización de parte. Los textos de la sección «Nieve hoy» se generan solos a partir de `parte.json`.
- Commits en español, con este formato: `Parte de nieve AAAA-MM-DD: N abiertas`.
- Para probar en local: `python3 -m http.server` y abrir http://localhost:8000 (abrir el archivo directamente no carga los JSON).
