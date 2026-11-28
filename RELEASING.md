# Preparar y publicar una versión

1. Elige la versión que identifica la compilación aprobada. Usa SemVer: MAJOR para cambios incompatibles, MINOR para funciones compatibles y PATCH para correcciones. Las candidatas pueden llevar un sufijo, como `-rc.1`. El nombre de etiqueta lleva el prefijo `v`. Alinea la etiqueta con los metadatos de Studio.
2. Verifica el instalador en un perfil de Windows limpio y en un perfil de actualización. Comprueba que el instalador archive la biblioteca anterior sin modificarla, que Mis proyectos empiece vacío y que un JSON ficticio importado se conserve tras reiniciar Studio. Revisa los archivos empaquetados y sus avisos de terceros. Excluye mapas de código, credenciales, datos de prueba internos y datos de usuarios.
3. Copia [la plantilla de notas](RELEASE_NOTES_TEMPLATE.md) fuera de la copia de trabajo y complétala con resultados reales. Actualiza el changelog. Selecciona el instalador Windows x64 aprobado y ejecuta:

   ```powershell
   python scripts/release.py ETIQUETA RUTA_INSTALADOR RUTA_NOTAS
   ```

   Se imprimirá la ruta de una carpeta temporal con un EXE de nombre canónico, su SHA-256 y las notas. Verifica su contenido antes de autorizar la subida.
4. Con autorización expresa para el push, sube la documentación revisada y su etiqueta anotada al repositorio público. Confirma el commit y la etiqueta. Con autorización expresa para subir los archivos de la release, vuelve a ejecutar el script con `--upload-draft`. Usa GitHub CLI autenticado con una cuenta autorizada. El script comprueba la existencia de la etiqueta remota y crea un borrador.
5. Verifica los archivos del borrador en GitHub y confirma la autorización para publicarlo. Publica desde la interfaz de GitHub. La página oficial leerá las versiones públicas por la API de Releases.

Registra un incremento de versión para corregir un instalador que ya esté publicado. Conserva el instalador y su suma originales como referencia.

## Beta de Windows 0.4.0

Usa `v0.4.0` para mantener la versión exacta del instalador ya compilado. Añade `--prerelease` al preparar esta beta. Al crear el borrador, la opción conserva la etiqueta y marca la entrada como pre-release. Comprueba primero que esa etiqueta no esté asociada a otra compilación publicada.

```powershell
python scripts/release.py v0.4.0 $RutaInstalador BETA-0.4.0.md --prerelease
```

La web de descargas comprueba la etiqueta, el estado público de pre-release y la presencia de los dos archivos oficiales antes de ofrecer la descarga directa.
