# Contrato de integración, propuesta v1

El Toolkit consumiría un fichero local del catálogo, descargado de un corte versionado y verificado. El buscador y la integración parten de `fuentes.json`; `index.html` es un artefacto reproducible, no un origen de datos. El contrato no introduce llamadas en el Toolkit ni cambia Gramps.

- `codigo_territorio`: dos dígitos INE. `relacion_territorial` distingue municipio identificado de la sede que custodia una colección. Sede no equivale a alcance documental.
- `ine`: cinco dígitos INE, o vacío si el catálogo no permite atribuir ese registro a un único municipio. `punto` es el texto de la localidad, punto histórico o custodia, no un identificador. El consumidor no debe resolver alias de lugares por su cuenta.
- `archivo`, `nivel`, `signatura`, `url`, `fecha_cotejo`: mantienen la procedencia. Signatura no global: combinar archivo, nivel y signatura o localizador oficial exacto. Una guía o fondo no identifica un asiento. Dos filas del mismo archivo/folio tampoco prueban identidad de acta.
- `desde`, `hasta`, `precision_fecha`, `fecha_apta_para_filtro`: un año solo corresponde a resultados con intervalo explícito admisible; fechas de un órgano o guía no delimitan unidades ni acreditan cobertura continua. No convertir fechas ausentes en 0 ni en presente.
- `acceso`: estados de búsqueda, no grados de evidencia genealógica. Un enlace indicado por el archivo no acredita imagen abierta; imagen abierta no acredita lectura ni filiación.
- `territorios-ine.json` es la referencia territorial, no una segunda copia del inventario. Las cuentas por territorio salen del inventario, por relación indicada.

Ruta propuesta: un lector puro, local y de solo lectura en la capa de localización del Toolkit. Filtra por código, nivel y fechas verificables; devuelve referencia y próximo paso como pista. No resuelve identidad, no escribe árbol, no normaliza URLs en bloque. Antes de declarar integración: PR de Toolkit con pruebas negativas, revisión independiente del head y los checks exigidos por ese repositorio. No hay integración publicada en este corte.
