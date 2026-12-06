---
title: Auth (Autenticación)
zp_module: auth
zp_plugin: nexus
zp_group: "Cuentas y seguridad"
zp_enabled: "true"
zp_file: modules/accounts/auth/config.yml
zp_where: "/zn config auth"
---

# Auth (Autenticación)

## Qué hace

<div class="zp-quick" markdown="1">

Haz que los jugadores se registren e inicien sesión con contraseña antes de jugar, y permíteles recuperar una cuenta perdida.

Registro de cuentas, inicio de sesión con contraseña, mundo de cuarentena previo al acceso (`nexus_auth`), registro/inicio automático Mojang premium, cuenta automática Floodgate Bedrock con aviso de primer ingreso, PIN, TOTP y recuperación de cuenta con un código de recuperación de un solo uso o un código de restablecimiento de admin.

</div>

## Permisos

`zn.auth.player` (everyone), `zn.auth.admin` (operators)

## Comandos

`/zn auth [action]`, `/zn auth register <pw>`, `/zn auth login <pw> [totp] [pin]`, `/zn auth logout`, `/zn auth setpassword <pw>`, `/zn auth changepassword <old> <new>`, `/zn auth recovery <generate <pw>|reset <code> <newPw>|status>`, `/zn auth recover`, `/zn auth totp <setup|confirm|disable <pw>>`, `/zn auth pin <set|verify|reset <pw>>`, `remember`, `form`, `menu`, `delacc`, `premium`, `cracked`, `freemium`, `getlogs`, `admin <reload|purge|forcelogin|reset|resetcancel|recovery>`

## Menús y diálogos

Diálogo Paper previo al acceso (`form`), diálogos Paper de usuario/administración, formularios de Floodgate en Bedrock y la pantalla de acceso del mod de cliente.

<figure class="zp-shot" markdown="1">

![Diálogo de acceso que pide la contraseña](../../assets/images/shots/es/auth-login.png)

<figcaption>Diálogo de acceso que pide la contraseña</figcaption>

</figure>

<figure class="zp-shot" markdown="1">

![Diálogo de registro con contraseña y confirmación](../../assets/images/shots/es/auth-register.png)

<figcaption>Diálogo de registro con contraseña y confirmación</figcaption>

</figure>

<figure class="zp-shot" markdown="1">

![Diálogo de recuperación de cuenta](../../assets/images/shots/es/auth-recovery.png)

<figcaption>Diálogo de recuperación de cuenta</figcaption>

</figure>

## Opciones

Todas las opciones se cambian en el juego con `/zn config auth` (diálogo de configuración del módulo) o editando `modules/accounts/auth/config.yml` y ejecutando `/zn reload`. `/zn config search <texto>` encuentra una opción por nombre.

| Clave | Tipo | Por defecto | Descripción |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del módulo; se aplica al momento |
| `session-hours` | `integer` | `12` | Duración de la sesión recordada |
| `max-accounts-per-ip` | `integer` | `3` | Cuentas permitidas por dirección; solo cuentan las cuentas cuya IP sigue guardada (`privacy.ip-retention-days`) |
| `min-password-length` | `integer` | `8` | Longitud mínima de contraseña; se recomiendan 8 o más |
| `max-password-length` | `integer` | `64` | Longitud máxima de contraseña |
| `max-failed-attempts` | `integer` | `5` | Intentos fallidos antes del bloqueo |
| `lockout-seconds` | `integer` | `60` | Duración del bloqueo |
| `action-bar-reminder` | `boolean` | `true` | Muestra sobre la barra de objetos un recordatorio para iniciar sesión |
| `form-delay-ticks` | `integer` | `20` | Retardo antes de abrir el formulario de acceso |
| `recovery.offer-after-register` | `boolean` | `true` | Muestra la oferta de un código de recuperación (con botón Más tarde) justo después de registrarse |
| `recovery.code-length` | `integer` | `16` | Caracteres de un código de recuperación, de 13 a 32; 16 da 80 bits aleatorios |
| `recovery.admin-code-minutes` | `integer` | `15` | Minutos que vale un código de restablecimiento de admin; la cuenta no cambia hasta que el jugador lo use |
| `recovery.clear-second-factor` | `boolean` | `true` | Usar un código de recuperación también quita el autenticador y el PIN, así un móvil perdido no deja fuera al jugador |
| `pin.min-length` | `integer` | `4` | Mínimo de dígitos de un PIN, de 4 a 16 (solo números) |
| `pin.max-length` | `integer` | `8` | Máximo de dígitos de un PIN, hasta 16 (solo números) |
| `auto-login-bedrock` | `boolean` | `true` | Inicio automático para cuentas Bedrock verificadas con Floodgate (requiere Geyser `auth-type: floodgate`, misma `key.pem` y `send-floodgate-data: true` en proxies); clientes offline o sin verificar siguen requiriendo contraseña de Nexus |
| `auto-register-bedrock` | `boolean` | `true` | Crea automáticamente cuenta Nexus en el primer ingreso para sesiones Floodgate Bedrock verificadas si `auto-login-bedrock` está activo |
| `auto-login-premium` | `boolean` | `true` | Inicio automático para cuentas premium verificadas con Mojang |
| `auto-register-premium` | `boolean` | `true` | Crea automáticamente cuenta Nexus en el primer ingreso para jugadores Mojang premium verificados si `auto-login-premium` está activo |
| `require-password-for-staff` | `boolean` | `true` | Exige contraseña manual a operadores (`op`) y staff (`zn.admin`, `zn.auth.admin`) incluso cuando el inicio automático Bedrock o Premium está activo |
| `login-timeout-seconds` | `integer` | `60` | Segundos antes de expulsar al jugador sin autenticar |
| `security-effects.blindness` | `boolean` | `true` | Aplica ceguera antes de iniciar sesión |
| `security-effects.slowness` | `boolean` | `true` | Aplica lentitud antes de iniciar sesión |
| `security-effects.invulnerability` | `boolean` | `true` | Protege de daño antes de iniciar sesión |
| `security-effects.mute-chat` | `boolean` | `true` | Bloquea los mensajes de chat de jugadores sin autenticar antes de iniciar sesión |
| `allowed-commands` | `list` | `[/zn auth, /zn help]` | Prefijos de comando permitidos antes de iniciar sesión (admite comandos de varias palabras junto con `/zn auth` y `/zn help`) |
| `mojang.timeout-seconds` | `integer` | `4` | Tiempo máximo de verificación premium |
| `mojang.cache-seconds` | `integer` | `3600` | Caché de verificación premium |
| `mojang.negative-cache-seconds` | `integer` | `60` | Tiempo de caché negativo para consultas a Mojang (segundos) |
| `premium.proxy-trust` | `boolean` | `false` | Confía en la verificación de UUID reenviada por Velocity/BungeeCord cuando procede |
| `premium.direct-verification` | `boolean` | `true` | Verifica cuentas premium directamente contra sesiones de Mojang (se mantiene `true` por defecto a la espera del paso 7 del playtest en vivo; se aplica al momento) |
| `premium.name-protection` | `string` | `kick` | Comportamiento ante conexiones sin verificar que usan un nombre premium (`kick` o `password`) |
| `premium.fail-closed` | `boolean` | `true` | Deniega el inicio automático si no puede completarse la verificación premium |
| `bedrock.linked-accounts` | `boolean` | `true` | Permite el inicio automático en cuentas vinculadas mediante Floodgate |
| `isolated-world.enabled` | `boolean` | `true` | Mantiene a los jugadores sin autenticar en un mundo vacío aislado |
| `isolated-world.name` | `string` | `nexus_auth` | Nombre del mundo aislado (creado al arrancar; sin recarga dinámica bajo Folia) |
| `admin-access.min-code-length` | `integer` | `6` | Caracteres mínimos del código de acceso de administrador |
| `admin-access.max-attempts` | `integer` | `3` | Intentos fallidos del código de administrador antes del bloqueo |
| `admin-access.lockout-seconds` | `integer` | `300` | Segundos de bloqueo tras fallar el código de administrador |
| `warnings.personal-data` | `boolean` | `true` | Muestra una línea en los campos de inicio de sesión, registro y recuperación que pide no escribir datos personales ni reutilizar una contraseña de la vida real |

## Dónde se guardan los datos

`modules/accounts/auth/config.yml`, `data/accounts/auth/auth.yml`, `data/accounts/auth/auth_locations.yml`

## Límites y verificación

Comandos exclusivos para jugadores (con enmascaramiento de credenciales `***` en consola). `security-effects.mute-chat` y `allowed-commands` (incluyendo entradas de varias palabras junto a `/zn auth` y `/zn help`) se aplican antes de iniciar sesión; `premium.name-protection` vale `kick` por defecto en YAML (respaldo interno `password`). `paper-plugin.yml` declara `floodgate` opcional (`join-classpath: true`) para que `CumulusDialogBridge` resuelva Cumulus en ejecución y lea los campos de autenticación por cursor (`asInput()`) sin desplazamiento por etiquetas. El renderizado real en cliente Bedrock y los ingresos Mojang online-mode siguen `NO VERIFICADO` sin prueba en vivo; consulta la [guía de Auth](../auth.md).

## Ver también

- Grupo: **Cuentas y seguridad** ([antibot](antibot.md), [ban](ban.md), [jail](jail.md))
- [Referencia de configuración](../../reference/nexus.md)
