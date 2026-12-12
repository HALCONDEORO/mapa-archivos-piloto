# Mapa de archivos de España: primer corte

Descarga `index.html` y ábrelo en tu navegador. La vista funciona sin servidor. Solo abre sitios externos al pulsar los enlaces de las fichas oficiales. Esta copia abre sin conexión.

`fuentes.json` es la única fuente editable de datos; `buscador.html.in` es la plantilla de la vista. `index.html` es el resultado generado, autocontenido para abrirlo sin conexión. No edites el resultado a mano.

```sh
python3 scripts/generar.py
python3 scripts/generar.py --check
python3 -m unittest discover -s tests
```

Después de editar datos o plantilla, incluye el HTML regenerado en la propuesta. `--check` compara el resultado completo byte a byte y falla si falta o no coincide. Para incorporar otro archivo oficial, comprueba los enlaces y añade su dominio en el generador. No subas el PDF ni reproduzcas imágenes o nombres de personas.

Usa «Limpiar filtros» para volver a la vista completa. Los filtros se pueden combinar. El panel de cobertura lista las 50 provincias y 2 ciudades autónomas. Un 0 no afirma que no existan documentos. Los recuentos de una ficha de archivo, fondo o serie corresponden a la sede que la custodia, no al ámbito territorial de los documentos. Consulta `AVISO-INE.md` para atribución y `INTEGRACION-TOOLKIT.md` para el contrato propuesto.

- Municipio: nombre actual y código INE. El punto histórico puede ser distinto del municipio.
- Fechas: años de la unidad, rango anual catalogado o inicio sin final verificado. Si no hay cierre, se omite del filtro anual para no insinuar cobertura continua.
- Nivel: libro, unidad o fondo. Un fondo no cuenta como un libro. La signatura y el enlace oficial identifican lo que sí se pudo comprobar.
- Acceso: imágenes abiertas en el cotejo, visor o descarga enlazados sin verificar imágenes, o solo ficha. «Solo ficha» no significa que el documento no exista: para verlo, consulta al archivo.
- Cotejo: 11 y 12 de diciembre de 2026. Un rango de índice no implica cobertura anual comprobada; una guía o consulta con cita no equivale a imágenes abiertas. La muestra no demuestra que estén todos los archivos, series o años de los municipios.

PARES: Ministerio de Cultura, Archivo Histórico Provincial de Álava, ES.01059.AHPA/2.2.2.1, [ficha oficial](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/3539430), consulta 12/12/2026. [Condiciones de reutilización](https://pares.cultura.gob.es/comunes/aviso-legal.html). No se reproducen imágenes, índices nominales ni textos de catálogo. Los apuntes son descripciones propias, no avales de los archivos.

El panel municipal usa 141 municipios de Alicante y 45 de Murcia de la relación INE 2026. Las fuentes provinciales sin código de municipio no suman a ninguno. «Sin fichas en este corte» no indica que el municipio se haya revisado exhaustivamente ni que no conserve documentos. El buscador selecciona por código municipal, no por coincidencia de nombre.
