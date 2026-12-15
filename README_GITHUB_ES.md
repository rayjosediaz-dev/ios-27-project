# FAMILY OG — paquete limpio para GitHub Actions

Este repositorio compila el código de WQ Files con el script `build.sh`. **No utiliza** `ThreeOneOSFive.xcodeproj` ni el esquema `3105`.

## Subida limpia (importante)

1. En GitHub, abre el repositorio y elimina los archivos del intento anterior, especialmente workflows viejos que ejecuten `xcodebuild -project ThreeOneOSFive.xcodeproj`.
2. Descomprime este ZIP.
3. Sube **todo el contenido** de esta carpeta directamente a la raíz del repositorio. Debes ver `build.sh`, `Info.plist`, `main.m`, `WQCore.m` y `.github/workflows/build.yml` en la raíz/ruta indicada. No metas todo dentro de una carpeta adicional.
4. Abre **Actions → Build FAMILY OG iOS IPA** y ejecuta **Run workflow**, o haz un `push`.
5. Si termina correctamente, abre la ejecución y descarga el artefacto **FAMILY-OG-iOS-IPA**.

## Qué compila

- La app y su icono aparecen como FAMILY OG; la imagen FAMILY OG se usa en la entrada de key y como fondo del menú IR A RUTA.
- El menú principal muestra únicamente **IR A RUTA**; reproduce la función original de ir a una ruta, incluido el cuadro de diálogo, las comprobaciones del archivo/directorio y la navegación. No se muestran el navegador Apps ni las opciones anteriores.
- Los archivos del navegador original permanecen en el proyecto para no alterar innecesariamente la compilación; no son opciones visibles en el menú FAMILY OG.
- La validación local de demostración fue eliminada. La pantalla de acceso usa únicamente `POST https://panther-servidor.onrender.com/v1/activate` y `GET https://panther-servidor.onrender.com/v1/license/status`, endpoints que ya existen en `ultimo-server`.
- El script genera un IPA con firma ad-hoc para pruebas/re-firma. No es un IPA firmado con tu certificado personal de distribución.

## Si falla

Abre el registro de **Build IPA** y comparte el primer mensaje que empieza por `error:`. El workflow ya no invoca `ThreeOneOSFive.xcodeproj`.

## Corrección del error `ThreeOneOSFive.xcodeproj does not exist`

Este paquete ya no invoca ese proyecto Xcode antiguo. El workflow actualizado localiza `build.sh` tanto en la raíz como dentro de `proyecto/` y compila el código fuente real con el SDK de iOS en GitHub Actions.

**Importante:** reemplaza el workflow anterior del repositorio por `.github/workflows/build.yml` incluido en este ZIP. Para que GitHub reconozca el workflow, coloca la carpeta `.github` en la raíz del repositorio. Puedes dejar el código fuente en la raíz o dentro de `proyecto/`. Si conservas un workflow antiguo que ejecute `xcodebuild -project ThreeOneOSFive.xcodeproj`, seguirá apareciendo el mismo error.

El entorno de esta sesión no dispone de Xcode/macOS, así que no puedo certificar una compilación IPA aquí; GitHub Actions hará la compilación real en macOS y publicará el IPA como artefacto.

## Verificación de licencias (solo cliente)

- Al pulsar **ENTRAR**, la app envía la key y un identificador aleatorio estable de instalación al endpoint existente `POST /v1/activate` mediante HTTPS. El identificador y el token de sesión se almacenan en el llavero de iOS (Keychain). La key introducida no se guarda.
- Tras activar, comprueba el token con `GET /v1/license/status` antes de abrir el menú. Cada inicio posterior vuelve a consultar este endpoint antes de abrir.
- Si la licencia está vencida, revocada o asociada a otro dispositivo, el servidor responde denegando acceso. Si no hay red, la app no deja entrar sin una comprobación remota correcta.
- Un token emitido por el servidor expira a los 30 días; cuando eso pase, se deberá introducir la key de nuevo.
- No hay token administrativo ni contraseña en el cliente. No se consulta ningún endpoint de patches, estadísticas o administración. No se ha modificado el servidor.
- La firma ad-hoc del IPA requiere re-firma según el método de instalación. La compilación real y las pruebas en dispositivo iOS requieren GitHub Actions en macOS o un equipo Apple.

## Archivos modificados

- `main.m`: sustitución de la key de demostración por HTTPS + Keychain, revalidación de licencias y menú con solo IR A RUTA. La lógica original de Go to Path se conserva en el nuevo menú.
- `README_GITHUB_ES.md`: instrucciones actualizadas y limitaciones.
- `previews/acceso.png` y `previews/menu.png`: representaciones estáticas de las dos pantallas, NO capturas de una app compilada.

**Sin cambios**: `build.sh`, `.github/workflows/build.yml`, `Info.plist`, imagen `FamilyOGBackground.jpg`, iconos, servidor Render, bot, base de datos y panel administrativo.
