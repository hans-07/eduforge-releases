# EduForge Studio 0.4.0 Beta

Versión preliminar del editor para Windows x64, publicada el 28 de noviembre de 2026 como [pre-release en GitHub](https://github.com/hans-07/eduforge-releases/releases/tag/v0.4.0).

## Cambios

- Los cuatro controles de Orden de capas tienen un alto uniforme.
- En una reinstalación, la biblioteca anterior se archiva y la biblioteca activa comienza vacía. Antes de instalar, usa Guardar proyecto para conservar un archivo editable de cada proyecto que quieras continuar.

## Instalación

- Instalador: `EduForge-Studio-v0.4.0-windows-x64-setup.exe` (305.400.703 bytes).
- Integridad: `EduForge-Studio-v0.4.0-windows-x64-setup.exe.sha256`.
- SHA-256 del instalador: `412cc5fa66ef0f2f22652bc4ac2a9b164618389473971e41e880635015423a41`.
- El instalador carece de firma digital. Studio utiliza Microsoft Edge WebView2.

Consulta la [guía de instalación](https://github.com/hans-07/eduforge-releases/blob/main/INSTALLATION.md) para verificar la suma y abrir proyectos guardados.

## Verificación

El 28 de noviembre de 2026 se comprobó el SHA-256 y se ejecutaron una instalación limpia y una reinstalación en un perfil aislado de Windows x64. La instalación limpia dejó vacía la biblioteca. La reinstalación archivó la base SQLite ficticia y sus archivos auxiliares byte por byte y conservó un respaldo anterior. Se comprobó que el ejecutable instalado y el cargador de WebView2 coincidían con los archivos compilados.

En una prueba posterior se observó la apertura de la ventana del editor instalado. WebView2 falló en el perfil aislado y la prueba funcional quedó incompleta. La actualización desde una versión anterior diferente y el consumo de RAM siguen pendientes de verificación.
