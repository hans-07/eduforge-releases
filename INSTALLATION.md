# Instalación en Windows

1. Abre [GitHub Releases](https://github.com/hans-07/eduforge-releases/releases) y busca EduForge Studio 0.4.0 Beta, etiquetada `v0.4.0` y marcada como **Pre-release**, cuando esté disponible. Lee las notas.
2. Descarga el instalador para Windows x64 y el archivo contiguo terminado en `.exe.sha256`.
3. En PowerShell, desde la carpeta de descarga, calcula la suma del instalador y lee la publicada. Reemplaza los nombres de ejemplo por los archivos descargados.

   ```powershell
   Get-FileHash -Algorithm SHA256 -LiteralPath '.\instalador.exe'
   Get-Content -LiteralPath '.\instalador.exe.sha256'
   ```

4. Ejecuta el instalador solo si coinciden los 64 caracteres hexadecimales de ambas sumas. La suma verifica la integridad del archivo. Obtén ambos archivos desde la release oficial.

Si ya usas Studio, guarda los proyectos que quieras seguir editando antes de reinstalar. Pulsa **Guardar proyecto** y elige una carpeta para cada archivo `.eduforge`. También puedes importar los respaldos JSON que generaban ediciones anteriores. Al reinstalar se archiva la biblioteca anterior en `%APPDATA%\org.eduforge.studio.respaldo-N`. Abre tus archivos guardados desde la biblioteca nueva.
