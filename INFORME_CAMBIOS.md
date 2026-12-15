# FAMILY OG — informe de modificación

## Base utilizada

Archivo adjunto: `FAMILY_OG_APPS_FONDO_GITHUB_FIX.zip` (archivo efectivamente aportado). El nombre `FAMILY_OG_SOLO_RUTA.zip` indicado en la solicitud no era el nombre del adjunto.

Servidor existente: `https://panther-servidor.onrender.com`.
Repositorio consultado **solo en lectura**: `rayjosediaz-dev/ultimo-server`, archivo `app/main.py`.

## Contrato comprobado del servidor

- `POST /v1/activate`, JSON `{ "key": "...", "device_id": "..." }`: vincula key y dispositivo, rechaza keys inválidas, vencidas, revocadas o asociadas a otro dispositivo. Responde con un `token` de cliente.
- `GET /v1/license/status`, encabezado `Authorization: Bearer <token>`: revalida con el servidor una sesión existente y responde `valid: true` cuando continúa autorizada.
- El token de cliente tiene un máximo de 30 días según el backend; después se necesita reactivar con la key.
- No se utilizó `/admin/*` ni `/v1/patches/*`; el servidor requiere su propia configuración ya desplegada.

## Cambios

1. `main.m`: retirado `PRUEBA-2026` y la validación local. Se mantuvieron controles, colores y fondo de la pantalla de acceso. Solo se abre el menú con validación remota satisfactoria. Se comunica falta de Internet, licencia rechazada y servidor temporalmente no disponible.
2. `main.m`: integrado Keychain para guardar token de cliente y UUID aleatorio estable de dispositivo. No guarda la key ni secretos de administración. Revalida al iniciar; permite reintentar el token después de un fallo de conectividad.
3. `main.m`: se muestra únicamente **IR A RUTA**. La acción mantiene el diálogo y las operaciones de `Go to Path` existentes, incluidas detección de fichero/carpeta y navegación. No se modifica el motor original de archivos.
4. `README_GITHUB_ES.md`: documentación actualizada.
5. `tests/test_family_og_access.py`: cinco comprobaciones estáticas de la integración.
6. `previews/acceso.png`, `previews/menu.png`: **vistas previas ilustrativas**, no capturas del ejecutable iOS.

## Recursos intocados

- `.github/workflows/build.yml` y `build.sh` siguen listos para la compilación en macOS por GitHub Actions; `Info.plist`, iconos y `FamilyOGBackground.jpg` se preservaron.
- No se ha realizado ningún commit, despliegue ni modificación en `ultimo-server`, Render, Telegram, base de datos o panel administrativo.

## Pruebas realizadas y pendientes

- Correctas: pruebas estáticas de FAMILY OG (5), pruebas `test_localization.py` (12), `test_release_policy.py` (6) y `test_update_source.py` (9); comprobación de sintaxis Bash de `build.sh`.
- Prueba completa `python -m unittest discover -s tests -p 'test_*.py'`: 41 pruebas, 9 fallos y 1 error. Los fallos de compilación de prueba se detuvieron por falta de `/usr/libexec/PlistBuddy`, y una prueba de ciclo de vida por falta de `xcrun` en este entorno Linux. Eso NO prueba que la compilación iOS funcione ni que falle en macOS.
- Pendientes: compilar IPA con macOS/GitHub Actions, prueba real en iPhone, validación con key válida, vencida y revocada contra el servidor (no se usaron claves reales para no activar/bloquear dispositivos).
- GitHub Actions del ZIP conserva el ajuste existente `WQ_SKIP_PREFLIGHT: "1"` para que las comprobaciones heredadas no bloqueen esa compilación. No se ha alterado esa configuración.
