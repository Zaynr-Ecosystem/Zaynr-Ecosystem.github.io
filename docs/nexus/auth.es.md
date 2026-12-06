# Autenticación (módulo `auth`)

El módulo `auth` de Zelly's Nexus proporciona registro de cuentas, inicio de sesión con contraseña, creación automática de cuentas verificadas de Bedrock y Mojang premium, cuarentena previa al acceso y seguridad adicional de dos factores.

## Bloqueo previo al inicio de sesión

`/zn auth logout`, `unregister` y `delacc` devuelven al jugador de inmediato a esta barrera: el mismo mensaje, efectos, límite de tiempo, recordatorio en la barra de acción y formulario de acceso.

El recordatorio de inicio de sesión aparece en el chat una vez por conexión; las repeticiones van a la barra de acción, así el chat no se llena.

Mientras `enabled: true` en `modules/accounts/auth/config.yml` (por defecto):

- Los jugadores sin autenticar quedan confinados en un mundo vacío aislado (`isolated-world.enabled: true`, `isolated-world.name: "nexus_auth"`) con efectos de seguridad (`blindness`, `slowness`, `invulnerability`).
- Se bloquean el movimiento, rotura y colocación de bloques, interacciones, soltar/recoger objetos, daño y clics en inventarios hasta iniciar sesión; el chat queda bloqueado mientras `security-effects.mute-chat: true` (por defecto).
- Antes de autenticarse funcionan `/zn`, `/zn menu`, `/zn help`, `/zn auth` y las entradas configuradas en `allowed-commands` (incluyendo comandos de varias palabras). Dentro de `/zn auth`, solo se permiten `login`, `register`, `recover`, `recovery reset`, `form` y `menu`.
- Los argumentos de `login`, `register`, `setpassword`, `changepassword`, `recovery`, `pin`, `totp` y `unregister` dentro de `/zn auth`, y el código de acceso de `admin reset`, `admin resetcancel` y `admin forcelogin`, se enmascaran con `***` en el registro de consola.
- Si el módulo `auth` falla al arrancar estando habilitado, se rechazan todos los ingresos hasta que vuelva a cargarse tras un reinicio.

## Cuenta automática Bedrock verificada y aviso

Con `auto-login-bedrock: true` y `auto-register-bedrock: true` (ambos `true` por defecto):

1. **Primer ingreso vía Floodgate:** Cuando Floodgate verifica la sesión de Bedrock (`FloodgateSupport.isFloodgateId` / `identify`) y no existe cuenta Nexus para ese UUID, Nexus crea la cuenta automáticamente vinculada a esa identidad Bedrock e inicia la sesión.
2. **Aviso de primer ingreso:** Justo tras crear la cuenta automática, Nexus muestra el aviso traducido (`auth.bedrock_auto_created` en `en` y `es`) explicando claramente que la cuenta se creó automáticamente, que queda vinculada a su identidad de Bedrock y cómo establecer una contraseña opcional (`/zn auth setpassword <contraseña>` o `/zn -> Cuenta`). El aviso se muestra solo en el primer ingreso.
3. **Ingresos posteriores:** Las cuentas Bedrock existentes inician sesión automáticamente sin repetir el aviso de creación inicial.
4. **Cuentas vinculadas de Bedrock:** Siguen `bedrock.linked-accounts: true` (por defecto). En `false`, usan el flujo estándar de contraseña.
5. **Aislamiento frente a impostores offline y ausencia de Floodgate:** Las cuentas se indexan estrictamente por UUID en `AuthService.users`. Un cliente Java offline con prefijo tipo Floodgate como `.Jugador` genera un UUID offline v3, falla la comprobación de Floodgate y de Mojang premium, y queda aislado en `nexus_auth`. Si Floodgate no está instalado, nunca se ejecuta el inicio automático Bedrock. Nota: las pruebas unitarias y de integración validan este flujo; un ingreso real con Floodgate/Geyser en vivo queda sin verificar hasta la prueba en vivo del propietario.
6. **Prerrequisitos obligatorios de Geyser y Floodgate:** `auto-login-bedrock: true` solo es seguro cuando Geyser autentica las sesiones de Bedrock mediante Xbox Live y Floodgate las valida:
   - Configura `auth-type: floodgate` en `config.yml` de Geyser (nunca `offline`).
   - Copia exactamente la misma clave `key.pem` de Floodgate en Geyser (y entre proxy y servidores backend).
   - En proxies Velocity o BungeeCord, activa `send-floodgate-data: true` en la configuración de Floodgate del proxy para que el backend reciba sesiones verificadas de `FloodgateApi`.
   - Mantén un `username-prefix` consistente en Floodgate (por defecto `.`) para evitar colisiones con cuentas Java offline.
7. **Contraseña obligatoria para staff:** Con `require-password-for-staff: true` (por defecto), los operadores (`isOp()`) y las cuentas con `zn.admin` o `zn.auth.admin` quedan excluidos del inicio automático Bedrock y Mojang premium y deben autenticarse con contraseña.

## Registro automático Mojang premium

Con `auto-login-premium: true` y `auto-register-premium: true` (ambos `true` por defecto):

- Los servidores en online-mode, proxies confiables (`premium.proxy-trust: true`) y verificaciones directas con Mojang (`premium.direct-verification: true`, `premium.fail-closed: true`) crean la cuenta automáticamente al entrar por primera vez, inician sesión y muestran el aviso para configurar una contraseña opcional (`/zn auth setpassword`).
- Las conexiones no verificadas que usan un nombre Mojang premium siguen `premium.name-protection`: `kick` en el archivo por defecto `modules/accounts/auth/config.yml` (respaldo interno `password` si se omite la clave). Con `password`, a quien aún no tiene cuenta se le pide registrarse y a quien la tiene, iniciar sesión. La verificación online en vivo con Mojang requiere un servidor real en online-mode durante las pruebas.
- Nota sobre `premium.direct-verification`: el valor por defecto distribuido se mantiene en `true` a la espera de la verificación en vivo con una cuenta real de Mojang (el paso 7 del playtest decide si permanece activo por defecto). Un cambio se aplica al momento.

## Funciones de seguridad del jugador

La pantalla de registro y el aviso de contraseña corta muestran el mínimo actual, para que el jugador sepa qué escribir.

| Función | Comando | Resumen |
|---|---|---|
| Registro / Acceso | `/zn auth register <pw>`, `/zn auth login <pw> [totp] [pin]` | Longitud `min-password-length: 8` a `max-password-length: 64`, `5` intentos fallidos, bloqueo `60s` |
| Crear / Cambiar contraseña | `/zn auth setpassword <pw>`, `/zn auth changepassword <antigua> <nueva>` | Asigna contraseña a cuentas automáticas o modifica la actual |
| Memoria de sesión | `/zn auth remember <on\|off>` | Recuerda sesión durante `session-hours: 12` validando IP |
| Código de recuperación | `/zn auth recovery generate <contraseña>`, `recovery reset <código> <nueva>`, `recovery status`, `/zn auth recover` | Código de recuperación de un solo uso; ver [Recuperación de cuenta](#recuperacion-de-cuenta) |
| PIN secundario | `/zn auth pin set <pin>`, `/zn auth pin verify <pin>`, `/zn auth pin reset` | Paso opcional de PIN numérico |
| TOTP 2FA | `/zn auth totp setup`, `/zn auth totp confirm <código>`, `/zn auth totp disable` | Código temporal basado en autenticador |

## Recuperación de cuenta

Dos formas de volver a entrar cuando se olvida la contraseña. Ninguna necesita correo ni un servicio externo.

| Método | Quién | Cómo |
|---|---|---|
| Código de recuperación | El jugador, antes de necesitarlo | `/zn auth` > Código de recuperación (pide la contraseña actual), o `/zn auth recovery generate <contraseña>`. Se muestra una sola vez un código de 16 caracteres con el botón **Copiar código**. Anótalo. |
| Código de admin | Un admin, a petición | `/zn auth admin reset <jugador> <códigoDeAcceso>`, o `/zn auth` > Restablecer acceso. El admin ve una sola vez un código válido 15 minutos y se lo da al dueño de la cuenta. |

Para usar un código, el jugador elige **No puedo entrar** en el formulario de acceso (también en la pantalla de acceso del mod de cliente) o escribe `/zn auth recover`, y en una sola pantalla pone el código, la contraseña nueva y su repetición. En comando: `/zn auth recovery reset <código> <nuevaContraseña>`. Los guiones, espacios y mayúsculas del código no importan.

Qué hace un código usado:

- Pone la contraseña nueva, quita el autenticador (TOTP) y el PIN (`recovery.clear-second-factor`), apaga "recordarme" y cierra la sesión.
- Sirve una sola vez. Un código erróneo, usado o vencido recibe la misma respuesta, y los intentos fallidos cuentan para el mismo bloqueo que las contraseñas erróneas (`max-failed-attempts`, `lockout-seconds`).
- Cambiar la contraseña anula todos los códigos, así que hay que crear uno nuevo después.
- En el siguiente acceso se avisa al jugador de cuándo se restableció la cuenta y, con un código de admin, quién lo hizo.

El menú de la cuenta muestra si hay código, cuándo se creó y cuándo se usó por última vez (`/zn auth recovery status` en el chat). Crear un código nuevo reemplaza el anterior. Con `recovery.offer-after-register: true` se ofrece un primer código al jugador nuevo (con botón **Más tarde**).

El código se muestra en un diálogo, nunca en el chat, salvo en clientes que no pueden mostrar diálogos: ahí aparece en el chat con un aviso, porque el cliente puede guardar el chat en su registro. Las acciones sensibles (crear un código, quitar el autenticador, quitar el PIN) piden antes la contraseña actual.

### Borrar tu propia cuenta

`/zn auth` > **Borrar mi cuenta** (último botón, en rojo) pide tu contraseña actual y luego una confirmación. Hace lo mismo que `/zn auth unregister <contraseña>`: se borra tu cuenta, se cierra tu sesión y te registras de nuevo para volver. Una contraseña incorrecta no cambia nada y cuenta para el bloqueo habitual. Para borrar todo lo que el servidor guarda de ti, un admin usa [`/zn data delete`](privacy.md).

### Si pierdes todo

Olvidaste la contraseña y además perdiste el código de recuperación. Nexus aún no tiene recuperación por correo, así que el camino es un admin del servidor:

1. Pide a un admin que restablezca tu acceso, por un canal que ya use y en el que confíe (en persona, o tu Discord conocido).
2. El admin ejecuta `/zn auth admin reset <tu nombre> <códigoDeAcceso>` (o **Restablecer acceso** en el menú Auth) y te da el código. Vale 15 minutos por defecto (`recovery.admin-code-minutes`).
3. En el formulario de inicio de sesión pulsa **No puedo entrar**, escribe ese código y una contraseña nueva dos veces. Se quitan tu autenticador y tu PIN.
4. Entra y crea un código de recuperación nuevo desde el menú Cuenta; guárdalo.

Si ningún admin puede ayudar, el dueño del servidor puede restablecer una cuenta de operador desde la consola. Sin un código de un admin la cuenta sigue bloqueada: nadie puede leer tu contraseña antigua.

### Para admins

- Confirma quién lo pide por un canal que ya conozcas, por ejemplo la cuenta de Discord del propio jugador o alguien que lo conozca en persona, antes de dar un código. Quien tenga el código puede quedarse con la cuenta.
- El código se muestra una vez y vale `recovery.admin-code-minutes` minutos. Nada cambia en la cuenta hasta que el jugador lo use; `/zn auth admin resetcancel <jugador> <códigoDeAcceso>` lo borra. Dar otro código anula el anterior.
- Hace falta el código de acceso de admin de [`/zn authdata`](privacy.es.md). Desde la consola no hace falta. Las cuentas de operador (op o `zn.auth.admin`) solo se restablecen desde la consola, nadie puede restablecer su propia cuenta, y se pueden restablecer jugadores desconectados.
- `/zn auth admin recovery [página]` (o Cuenta > Resumen de recuperación) lista qué cuentas tienen código, cuándo se creó y se usó por última vez, y los restablecimientos pendientes. Nunca muestra un código.
- Cada emisión, cancelación, uso y código de acceso fallido se escribe en `logs/audit/auth-access-<fecha>.log` con hora, actor, objetivo y resultado. Ningún registro guarda códigos ni contraseñas, y la consola del servidor enmascara el código de acceso.

<figure class="zp-shot" markdown>
![Mensaje de chat que rechaza restablecer el acceso porque no se aceptó el código de acceso de admin (Vanilla)](../assets/images/shots/es/auth-reset-denied.png)
<figcaption>Restablecimiento rechazado · Vanilla</figcaption>
</figure>

<figure class="zp-shot" markdown>
![Mensaje de chat que rechaza restablecer el acceso porque no se aceptó el código de acceso de admin (Mod)](../assets/images/shots/es/auth-reset-denied.mod.png)
<figcaption>Restablecimiento rechazado · Mod</figcaption>
</figure>

### Notas de seguridad

- Un código tiene 80 bits aleatorios (16 caracteres, `recovery.code-length` de 13 a 32) de una fuente aleatoria segura. Se guarda solo como hash bcrypt, igual que una contraseña, y se compara en tiempo constante.
- Cada campo de inicio de sesión, registro, contraseña, PIN y recuperación muestra una línea corta que pide no escribir nombre real, dirección ni teléfono y no reutilizar una contraseña de la vida real (`warnings.personal-data`, activado por defecto).
- La primera versión no tiene recuperación por correo. Quien perdió la contraseña y el código pide ayuda a un admin.

## Administración

Los operadores (`zn.auth.admin`) disponen de `/zn auth delacc <jugador>`, `premium [jugador]`, `passwordonly <jugador>`, `autodetect <jugador>`, `getlogs <jugador>`, `admin reload`, `admin purge [días]`, `admin forcelogin <jugador> <códigoDeAcceso>`, `admin reset <jugador> <códigoDeAcceso>`, `admin resetcancel <jugador> <códigoDeAcceso>` y `admin recovery [página]`. Cada cambio de modo registra actor, modo anterior y modo nuevo en la auditoría de cuenta; los accesos forzados y los restablecimientos van al registro de auditoría de acceso. Si el jugador está desconectado, `premium`, `passwordonly`, `autodetect`, `getlogs` y `admin forcelogin` lo dicen y no cambian nada.

### Modos de cuenta

Cada cuenta tiene un modo que controla cómo funciona la comprobación extra de la conexión. La contraseña es siempre la capa base; una conexión verificada se puede aceptar como comodidad adicional.

| Comando | Efecto |
|---|---|
| `premium [jugador]` | La conexión se verifica con Mojang, así que el jugador se salta la contraseña. |
| `autodetect <jugador>` | Por defecto. El servidor decide en cada entrada si la conexión está verificada. |
| `passwordonly <jugador>` | Pide siempre la contraseña, incluso con una conexión verificable. |


`delacc` borra solo la cuenta, esté conectado o no. Para borrar todo lo de una persona usa [`/zn data delete`](privacy.md).
