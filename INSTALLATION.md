# Instalación en Windows

1. Abre [GitHub Releases](https://github.com/hans-07/eduforge-releases/releases) y elige una versión publicada. Revisa las notas de la versión.
2. Descarga el instalador para Windows x64 y el archivo contiguo terminado en `.exe.sha256`.
3. En PowerShell, desde la carpeta de descarga, calcula la suma del instalador y lee la publicada. Reemplaza los nombres de ejemplo por los archivos descargados.

   ```powershell
   Get-FileHash -Algorithm SHA256 -LiteralPath '.\instalador.exe'
   Get-Content -LiteralPath '.\instalador.exe.sha256'
   ```

4. Ejecuta el instalador solo si coinciden los 64 caracteres hexadecimales de ambas sumas. La suma verifica la integridad del archivo. Obtén ambos archivos desde la release oficial.

Para recuperar proyectos de un lanzador antiguo, exporta los respaldos JSON desde esa edición e impórtalos desde la biblioteca de escritorio. Al ejecutar el instalador se archiva la biblioteca anterior en `%APPDATA%\org.eduforge.studio.respaldo-N` y Studio empieza con Mis proyectos vacío. Si quieres continuar un proyecto, exporta su respaldo JSON antes de instalar e impórtalo desde la biblioteca.
