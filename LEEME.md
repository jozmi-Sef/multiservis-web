# Sitio web Multiservis

- `sitio/`: el sitio listo para subir al hosting.
- `build.py`: textos, datos y plantillas. Ejecutar `python3 build.py` después de cambiar algo.
- `src/`: estilos, JavaScript, fuente e imágenes base.
- `descargar_fotos.py`: copia sus fotos y videos a `media/`. **Ejecútelo antes de reemplazar WordPress**, porque el sitio los usa desde su web actual. Luego `python3 build.py`.

## Antes de publicar
1. Confirmar teléfono y que sea el mismo de WhatsApp, correo, dirección, horario, equipo, garantía, 6 cuotas y visita gratis.
2. Revisar los textos de los 17 servicios con quien ejecuta las obras.
3. Ejecutar `descargar_fotos.py`. Confirmar permiso para mostrar clientes y las cifras de 10 años y 1000 proyectos.
4. Revisión legal de privacidad y del Libro de Reclamaciones (no incluido).
5. En `build.py` poner `BORRADOR = False` y ejecutar. Esto quita el aviso y el `noindex`, y deja URLs limpias.
6. Hacer copia de seguridad del WordPress actual. Comprobar en pruebas las redirecciones de `.htaccess` (hosting Apache) y añadir las de las páginas antiguas de proyectos.
7. Subir el contenido de `sitio/`, incluido `.htaccess`.
8. Enviar `sitemap.xml` en Search Console y medir con PageSpeed Insights.

## Fotos por revisar antes de publicar
- Se dejaron fuera 6 imágenes del sitio actual que por su nombre parecen ser de terceros: la portada de cámaras ("...bogota_colombia") y 5 de gasfitería ("gasfiteria-...").
- Confirmar que las demás (incluidas cam1 a cam5 y las de policarbonato) son propias o tienen licencia.
- Confirmar el nombre que corresponde a cada foto del equipo.

## Para conseguir contactos
- Poner el ID de Google Analytics en `GA_ID` (build.py): registra llamadas, clics a WhatsApp y formularios.
- Crear o actualizar el Perfil de Negocio de Google y pedir reseña al entregar cada obra.
