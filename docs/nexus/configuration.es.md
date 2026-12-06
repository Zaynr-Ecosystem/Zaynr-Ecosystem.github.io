# Configuración

La configuración global está en `config.yml`. Cada módulo tiene su propia carpeta,
`modules/<group>/<module>/config.yml`, y empieza con un interruptor `enabled` (una instalación nueva activa todos los módulos; `/zn recommended modules` activa el conjunto recomendado de la tabla y un módulo suelto se cambia en `/zn config`). `/zn reload` aplica los cambios de idioma de inmediato y los interruptores de módulos también se aplican al momento. Cuando una clave permanece inactiva (como campos sujetos a economía), la tabla lo indica explícitamente. Los hubs de jugador son `/zn user` y `/zn admin`; cada pantalla admite diálogos de Paper en Java 26.x y formularios de Floodgate en Bedrock.

## config.yml

| Clave | Por defecto | Notas |
|---|---|---|
| `config-version` | `3` | Versión del esquema; se actualiza automáticamente |
| `language` | `en` | Traducción activa: `en` o `es` |
| `bedrock_forms` | `true` | Los jugadores de Bedrock ven formularios de Floodgate cuando Floodgate está instalado |
| `links.first-setup-guide` | URL de la guía FTC | La abre el botón del centro de administración con un clic `open_url` |
| `links.maintainer` | `Zar` | Nombre que aparece como "Mantenedor y creador" en Acerca de |
| `about.detected-integrations` | LuckPerms, Vault, PlaceholderAPI, floodgate, Geyser-Spigot, ProtocolLib | Plugins que aparecen en Integraciones de Acerca de si están instalados |
| `screens.enabled` | `true` | `false`: los jugadores solo ven la razón, o los mensajes vanilla de lista blanca y servidor lleno |
| `screens.date-format` | `yyyy-MM-dd HH:mm` | Patrón de `<date>` y `<expires>` |
| `screens.links.help-url` | vacío | `<help-url>`; una línea con un enlace vacío se oculta |
| `screens.links.appeal-url` | vacío | `<appeal-url>` |
| `screens.links.store-url` | vacío | `<store-url>` |
| `screens.links.discord-url` | vacío | `<discord-url>` |
| `screens.templates.<screen>` | vacío | Texto propio de `ban`, `tempban`, `kick`, `suspend`, `stop`, `restart`, `whitelist`, `maintenance` o `full`; vacío usa el del idioma |
| `screens.whitelist.maintenance_mode` | `false` | Con la lista blanca activa, muestra la pantalla de mantenimiento en vez de la de lista blanca |
| `use-menus` | `true` | `/zn` solo abre el menú de usuario; con `false` muestra la ayuda en color. Todos los comandos funcionan en ambos modos |
| `teleport-action-bar` | `true` | Cuenta atrás sobre la barra de objetos en cualquier espera de teletransporte (hogar, warp, spawn, back, RTP, base del clan), indica qué lo cancela y "Listo" al llegar |
| `menus.origin-ttl-seconds` | `10` | Cuánto recuerda un menú abierto desde la pantalla del mod o desde Guard de dónde vino, para que Atrás en su primera pantalla vuelva allí |
| `setup_notice` | `true` | Los administradores ven el aviso de primera configuración hasta que se aplica la configuración recomendada o esta clave es `false` |
| `setup_reminder_days` | `7` | Días antes de volver a recordar a un administrador que no terminó la primera configuración; `0` = no recordar |
| `apply_recommended_on_start` | `false` | Aplica `recommended all` en el siguiente arranque y luego vuelve a `false` |
| `admin_tiers.enabled` | `false` | Separa las capacidades de administración por nivel. En `false`, `zn.admin` concede todas |
| `console_control` | `"full"` | Lo que la consola del servidor puede hacer con `/zn config`: `full`, `toggles` (listar, activar, desactivar, leer) u `off` |
| `colorblind_default` | `false` | Preferencia de paleta para daltonismo por defecto antes de los ajustes por jugador |
| `dialog_max_row_width` | `600` | Anchura máxima de una fila de botones en los diálogos vanilla, en píxeles de pantalla. Los botones crecen para que quepa su texto hasta este límite: 600 cabe en escala de la interfaz 3 a 1920x1080; usa 460 si tus jugadores usan la escala 4. Un valor que aún no cabe muestra `ver ayuda` (o el número de entradas) en el botón y el valor completo en la ayuda emergente |
| `guide.*` | ver [Guía del jugador](guide.md) | Guía en el juego: `enabled`, `mode`, `offer_on_first_join`, `offer_delay_ticks`, `book.lock`, `book.remove_when_finished`, `book.max_requests`, `book.cooldown_seconds` |
| `updater.check-on-boot` | `true` | Comprueba actualizaciones al arrancar |
| `updater.repository` | `Zaynr-Ecosystem/Zelly-s-Nexus` | Repositorio de GitHub (`dueño/nombre`) cuyas etiquetas se comprueban |
| `privacy.pii.enabled` | `true` | Busca correos, teléfonos, tarjetas y direcciones en el texto de los jugadores. Ver [privacidad](privacy.md) |
| `privacy.pii.warn` | `true` | Muestra una línea en los campos de texto que pide no escribir datos personales |
| `privacy.pii.text-mode` | `mask` | Texto de diálogos, formularios y comandos con datos personales: `warn`, `mask` o `block` |
| `privacy.pii.chat-mode` | `warn` | Chat público con datos personales: `warn`, `mask` o `block` |
| `privacy.pii.screen-commands` | `true` | Filtrar también los comandos que guardan texto |
| `privacy.pii.detect-email` | `true` | Detectar correos, también escritos como nombre (at) sitio dot com |
| `privacy.pii.detect-phone` | `true` | Detectar teléfonos; las coordenadas, fechas y cantidades de objetos no cuentan |
| `privacy.pii.detect-card` | `true` | Detectar números de tarjeta (13 a 19 dígitos que pasan la comprobación) |
| `privacy.pii.detect-address` | `true` | Detectar direcciones postales |
| `privacy.pii.min-phone-digits` | `7` | Un número con menos dígitos nunca es un teléfono (6 a 12) |
| `privacy.ip-retention-days` | `90` | Las IP guardadas se eliminan pasados estos días; `0` las guarda siempre. Ver [privacidad](privacy.md) |
| `privacy.login-history-days` | `90` | Se borran las líneas del historial de acceso de las cuentas de auth más antiguas que esto; `0` las guarda |
| `privacy.ban-history-days` | `0` | Se borran del historial de baneos las expulsiones, levantamientos y baneos terminados más antiguos que esto; `0` los guarda |
| `privacy.audit-days` | `365` | Se borran los registros de acceso de admin y del filtro de datos personales más antiguos que esto; `0` los guarda |
| `mydata.export-enabled` | `true` | Los jugadores pueden escribir una copia de sus datos con `/zn mydata export` |
| `mydata.export-cooldown-seconds` | `60` | Segundos que un jugador espera entre dos exportaciones |
| `network.update-checks` | `true` | Permite toda búsqueda de una versión nueva. Ver [privacidad](privacy.md#llamadas-de-red-salientes) |
| `network.mojang-lookup` | `true` | Permite preguntar a `api.mojang.com` si un nombre que entra es una cuenta premium |
| `network.metrics-enabled` | `true` | Permite las estadísticas anónimas que se envían a `bstats.org` (se aplica al reiniciar) |
| `privacy.keep-active-bans` | `true` | `/zn data delete` conserva el registro de un baneo en vigor |
| `theme.prefix` | `<#C3A6FF>[ZN]</#C3A6FF>` | Prefijo MiniMessage de cada respuesta en el chat; `""` lo oculta |
| `theme.colors.<rol>` | ver abajo | Colores hex (`#RRGGBB`) compartidos por los mensajes y los diálogos |
| `theme.tones.<tono>` | `info`, `muted`, `error`, `accent`, `muted` | Color de los tonos `info`, `hint`, `error`, `title` y `entry` (un nombre de rol o un hex) |
| `theme.values.color` / `error_color` | `highlight` | Color de los valores (nombres, números) dentro de un mensaje |
| `theme.symbols.on` / `off` / `colorblind_on` / `colorblind_off` | `✔` `✖` `◆` `◇` | Símbolos de estado en los botones de activar/desactivar |
| `logs.file-enabled` | `true` | Escribe el log del plugin en `logs/nexus-<fecha>.log`, un archivo por día |
| `logs.retention-days` | `14` | Los logs diarios más antiguos se borran al iniciar; `0` los conserva todos |
| `auto_reload.enabled` | `true` | Recarga automáticamente la configuración al editar archivos en disco |
| `auto_reload.check_interval_seconds` | `3` | Intervalo de sondeo del vigilante de archivos |
| `auto_reload.notify_admins` | `true` | Informa a los administradores de recargas automáticas |
| `unsafe_defaults_notified` | ausente | Marca que se escribe tras el aviso único de consola sobre ajustes poco seguros |
| `recommended_config_applied` | ausente | Marca que se escribe cuando `recommended config` termina bien |
| `recommended_modules_applied` | ausente | Marca que se escribe cuando `recommended modules` termina bien |
| `recommended_<module>_applied` | ausente | Marca que se escribe cuando la configuración recomendada de ese módulo termina bien |

Roles de color del tema y valores por defecto (paleta pastel retro): `text` `#F2F2F2`, `muted` `#B0B0B8`, `dim` `#777780`, `info` `#8FD3FF`, `success` `#8FEDB7`, `warning` `#FFE08A`, `error` `#FF8A8A`, `highlight` `#FFB38A`, `accent` `#C3A6FF`, `accent2` `#FF9ECF`, `shadow` `#4F7FC4`, `colorblind_on` `#56B4E9`, `colorblind_off` `#E69F00`. Los cambios se aplican con `/zn reload`.

Los diálogos de Paper son la interfaz nativa para jugadores de Java, usando `DialogAfterAction.NONE` con `ClickCallback.UNLIMITED_USES` (con bloqueo idempotente por jugador y acción en acciones destructivas) y cerrando directamente mediante `Audience#closeDialog()` sin tocar inventarios. Los diálogos se usan siempre. Los jugadores de Bedrock reciben formularios cuando Floodgate está presente y `bedrock_forms` es `true`.

Los ajustes del mod de cliente opcional se describen en la [sección de la comunidad](../community/server-settings.md).

### Menús de diálogo y búsqueda

Se aplican al momento y se editan en `/zn config` > Ajustes globales. Ajuste de cliente recomendado: escala de la interfaz 3.

| Clave | Valor | Notas |
|---|---|---|
| `dialog.sprites` | `true` | Dibujo del objeto antes del texto de cada botón en los diálogos vanilla (clientes 1.21.9 o superiores) |
| `dialog.sprite_heads` | `true` | Cabeza del jugador en los botones que lo nombran |
| `dialog.sprite_min_protocol` | `773` | Los clientes por debajo de este protocolo (conocido por ViaVersion) no ven dibujos; 773 es 1.21.9 |
| `dialog.button_width` | `220` | Anchura de los botones, de 150 a 300 píxeles. Todos los botones de una pantalla miden lo mismo; una fila nunca pasa de `dialog_max_row_width` |
| `dialog.body_width` | `400` | Anchura del texto sobre los botones, en píxeles |
| `dialog.page_size` | `12` | Ajustes por página en el editor de configuración |
| `dialog.text_max_length` | `256` | Caracteres que admite una caja de texto |
| `dialog.text_lines` | `4` | Líneas visibles de las cajas de MOTD, mensajes y motivos |
| `dialog.colors.on` | `#55FF55` | Color de los interruptores activados |
| `dialog.colors.off` | `#AAAAAA` | Color de los interruptores apagados |
| `dialog.colors.number` | `#55FFFF` | Color de los números en los botones |
| `dialog.colors.text` | `#FFFF55` | Color de los textos en los botones |
| `config_search.page_size` | `12` | Resultados por página |
| `config_search.min_chars` | `2` | Caracteres necesarios para buscar |
| `config_search.recent_size` | `6` | Ajustes cambiados que se recuerdan por admin hasta el reinicio; 0 lo desactiva |

### Valores seguros por defecto

Las instalaciones nuevas traen `auth.min-password-length: 8`, `auth.premium.proxy-trust: false`,
`inventory.inspector.allow-modification: false`, URL de ban vacías y `language: en`. Nexus
nunca cambia tus valores. Si uno de ellos está más débil, la consola lo dice una vez al
arrancar, por ejemplo: `Siguen en uso ajustes poco seguros (no se ha cambiado nada): auth.min-password-length=4.`
Cámbialo en `/zn config`.

### Interruptores de módulos

| Clave | Instalación nueva | Tras `/zn recommended modules` |
|---|---|---|
| `enabled` en `modules/accounts/auth/config.yml` | `false` | `true` |
| `enabled` en `modules/accounts/antibot/config.yml` | `false` | `true` |
| `enabled` en `modules/travel/toolkit/config.yml` | `false` | `true` |
| `enabled` en `modules/accounts/ban/config.yml` | `true` | `true` |
| `enabled` en `modules/community/join/config.yml` | `false` | `false` |
| `enabled` en `modules/community/chat/config.yml` | `false` | `false` |
| `enabled` en `modules/admin/inventory/config.yml` | `true` | `true` |
| `enabled` en `modules/community/clans/config.yml` | `false` | `true` |
| `enabled` en `modules/items/itemedit/config.yml` | `true` | `true` |
| `enabled` en `modules/items/kits/config.yml` | `true` | `true` |
| `enabled` en `modules/community/tab/config.yml` | `false` | `false` |
| `enabled` en `modules/admin/integrations/config.yml` | `false` | `true` |
| `enabled` en `modules/admin/updater/config.yml` | `false` | `false` |
| `enabled` en `modules/admin/debug/config.yml` | `false` | `false` |
| `enabled` en `modules/admin/servercontrol/config.yml` | `false` | `false` |
| `enabled` en `modules/community/motd/config.yml` | `false` | `false` |
| `enabled` en `modules/accounts/jail/config.yml` | `false` | `false` |
| `enabled` en `modules/travel/homes/config.yml` | `false` | `true` |
| `enabled` en `modules/travel/warps/config.yml` | `false` | `true` |
| `enabled` en `modules/travel/economy/config.yml` | `false` | `false` |

Un interruptor se aplica al momento. Un módulo desactivado
sigue registrando sus comandos; al usarlos, el plugin explica que está desactivado y
muestra las dos salidas (editar su carpeta o activarlo en `/zn config`).

### Más claves de config.yml

| Clave | Por defecto | Descripción |
|---|---|---|
| `guide.book.cooldown_seconds` | `300` | Espera entre libros |
| `guide.book.lock` | `true` | Libro de guía bloqueado |
| `guide.book.max_requests` | `3` | Peticiones del libro |
| `guide.book.remove_when_finished` | `true` | Retirar el libro al terminar |
| `guide.enabled` | `true` | Guía inicial |
| `guide.mode` | `dialog` | Formato de la guía |
| `guide.wiki_buttons` | `true` | Botones de wiki en la guía |
| `links.wiki-base` | `https://zaynr-ecosystem.github.io/` | Dirección de la wiki para la guía |
| `guide.offer_delay_ticks` | `100` | Espera antes de ofrecerla |
| `guide.offer_on_first_join` | `true` | Ofrecerla al entrar la primera vez |
| `links.wiki-admins` | `https://zaynr-ecosystem.github.io/nexus/admins/` | Wiki para administradores |
| `links.wiki-players` | `https://zaynr-ecosystem.github.io/nexus/players/` | Wiki para jugadores |
| `messages.delivery.kinds.cooldown` | `actionbar` | Dónde salen las esperas |
| `messages.delivery.kinds.denied` | `actionbar` | Dónde salen los rechazos |
| `messages.delivery.kinds.error` | `chat` | Dónde salen los errores |
| `messages.delivery.kinds.info` | `chat` | Dónde sale la información |
| `messages.delivery.kinds.notice` | `actionbar` | Dónde salen los avisos |
| `messages.delivery.kinds.result` | `chat` | Dónde salen los resultados |
| `messages.delivery.overrides` | `{}` | Canal por mensaje: `<clave.del.mensaje>: chat`, `actionbar`, `title` o `none` |
| `messages.delivery.throttle_ms` | `1500` | Pausa entre avisos iguales |
| `messages.delivery.title_times.fade_in` | `5` | Aparición del título |
| `messages.delivery.title_times.fade_out` | `10` | Desaparición del título |
| `messages.delivery.title_times.stay` | `40` | Duración del título |
| `screens.templates.ban` | texto de varias líneas | Pantalla de baneo |
| `screens.templates.full` | texto de varias líneas | Pantalla de servidor lleno |
| `screens.templates.kick` | texto de varias líneas | Pantalla de expulsión |
| `screens.templates.maintenance` | texto de varias líneas | Pantalla de mantenimiento |
| `screens.templates.restart` | texto de varias líneas | Pantalla de reinicio |
| `screens.templates.stop` | texto de varias líneas | Pantalla de apagado |
| `screens.templates.suspend` | texto de varias líneas | Pantalla de suspensión |
| `screens.templates.tempban` | texto de varias líneas | Pantalla de baneo temporal |
| `screens.templates.whitelist` | texto de varias líneas | Pantalla de lista blanca |
| `theme.colors.accent` | `#C3A6FF` | Color principal |
| `theme.colors.accent2` | `#FF9ECF` | Segundo color de acento |
| `theme.colors.colorblind_off` | `#E69F00` | Daltonismo: apagado |
| `theme.colors.colorblind_on` | `#56B4E9` | Daltonismo: activado |
| `theme.colors.dim` | `#777780` | Color: texto tenue |
| `theme.colors.error` | `#FF8A8A` | Color: error |
| `theme.colors.highlight` | `#FFB38A` | Color: destacado |
| `theme.colors.info` | `#8FD3FF` | Color: información |
| `theme.colors.muted` | `#B0B0B8` | Color: texto secundario |
| `theme.colors.shadow` | `#4F7FC4` | Color: sombra |
| `theme.colors.success` | `#8FEDB7` | Color: éxito |
| `theme.colors.text` | `#F2F2F2` | Color: texto normal |
| `theme.colors.warning` | `#FFE08A` | Color: aviso |
| `theme.symbols.colorblind_off` | `◇` | Símbolo daltónico: apagado |
| `theme.symbols.colorblind_on` | `◆` | Símbolo daltónico: activado |
| `theme.symbols.off` | `✖` | Símbolo de apagado |
| `theme.symbols.on` | `✔` | Símbolo de activado |
| `theme.tones.entry` | `muted` | Tono de las entradas |
| `theme.tones.error` | `error` | Tono de los errores |
| `theme.tones.hint` | `muted` | Tono de las pistas |
| `theme.tones.info` | `info` | Tono de la información |
| `theme.tones.title` | `accent` | Tono de los títulos |
| `theme.values.color` | `highlight` | Color de los valores |
| `theme.values.error_color` | `highlight` | Color de valores en errores |

## Control desde la consola

Léelo antes de necesitarlo: si un ajuste impide que entre nadie, la consola puede arreglarlo sin menús y sin jugadores conectados.

| Comando | Qué hace |
|---|---|
| `/zn config modules` | Lista los módulos y si están activados |
| `/zn config disable <módulo>` | Desactiva un módulo al momento |
| `/zn config enable <módulo>` | Activa un módulo al momento |
| `/zn config get <módulo> [ajuste]` | Muestra un ajuste, o todos |
| `/zn config set <módulo> <ajuste> <valor>` | Cambia un ajuste y lo aplica |

Usa `core` como módulo para los ajustes de `config.yml`. Ejemplo, cuando nadie puede iniciar sesión: `zn config disable auth`.

Los jugadores con permiso de administración pueden usar los mismos comandos. `console_control` limita solo la consola. Verás una línea en el chat o la consola por cada cambio, y el valor nuevo en el archivo del módulo.

Cada menú de módulo tiene además **¿Qué es esto?**, que explica el módulo, su comando y un ejemplo.

## modules/accounts/auth/config.yml

| Clave | Por defecto | Notas |
|---|---|---|
| `enabled` | `false` | Interruptor del módulo; se aplica al momento |
| `session-hours` | `12` | Duración de la sesión recordada |
| `max-accounts-per-ip` | `3` | Cuentas permitidas por dirección; solo cuentan las cuentas cuya IP sigue guardada (`privacy.ip-retention-days`) |
| `min-password-length` | `8` | Longitud mínima de contraseña; se recomiendan 8 o más |
| `max-password-length` | `64` | Longitud máxima de contraseña |
| `max-failed-attempts` | `5` | Intentos fallidos antes del bloqueo |
| `lockout-seconds` | `60` | Duración del bloqueo |
| `form-delay-ticks` | `20` | Retardo antes de abrir el formulario de acceso |
| `auto-login-bedrock` | `true` | Inicio automático para cuentas Bedrock verificadas con Floodgate (requiere Geyser `auth-type: floodgate`, misma `key.pem` y `send-floodgate-data: true` en proxies); clientes offline o sin verificar siguen requiriendo contraseña de Nexus |
| `auto-register-bedrock` | `true` | Crea automáticamente cuenta Nexus en el primer ingreso para sesiones Floodgate Bedrock verificadas si `auto-login-bedrock` está activo |
| `auto-login-premium` | `true` | Inicio automático para cuentas premium verificadas con Mojang |
| `auto-register-premium` | `true` | Crea automáticamente cuenta Nexus en el primer ingreso para jugadores Mojang premium verificados si `auto-login-premium` está activo |
| `require-password-for-staff` | `true` | Exige contraseña manual a operadores (`op`) y staff (`zn.admin`, `zn.auth.admin`) incluso cuando el inicio automático Bedrock o Premium está activo |
| `mojang.negative-cache-seconds` | `60` | Tiempo de caché negativo para consultas a Mojang (segundos) |
| `premium.proxy-trust` | `true` | Confía en la verificación de UUID reenviada por Velocity/BungeeCord cuando procede |
| `premium.direct-verification` | `true` | Verifica cuentas premium directamente contra sesiones de Mojang (se mantiene `true` por defecto a la espera del paso 7 del playtest en vivo; se aplica al momento) |
| `premium.name-protection` | `kick` | Comportamiento ante conexiones sin verificar que usan un nombre premium (`kick` o `password`) |
| `premium.fail-closed` | `true` | Deniega el inicio automático si no puede completarse la verificación premium |
| `bedrock.linked-accounts` | `true` | Permite el inicio automático en cuentas vinculadas mediante Floodgate |
| `isolated-world.enabled` | `true` | Mantiene a los jugadores sin autenticar en un mundo vacío aislado |
| `isolated-world.name` | `"nexus_auth"` | Nombre del mundo aislado (creado al arrancar; sin recarga dinámica bajo Folia) |
| `login-timeout-seconds` | `60` | Segundos antes de expulsar al jugador sin autenticar |
| `security-effects.blindness` | `true` | Aplica ceguera antes de iniciar sesión |
| `security-effects.slowness` | `true` | Aplica lentitud antes de iniciar sesión |
| `security-effects.invulnerability` | `true` | Protege de daño antes de iniciar sesión |
| `security-effects.mute-chat` | `true` | Bloquea los mensajes de chat de jugadores sin autenticar antes de iniciar sesión |
| `allowed-commands` | `[/zn auth, /zn help]` | Prefijos de comando permitidos antes de iniciar sesión (admite comandos de varias palabras junto con `/zn auth` y `/zn help`) |
| `mojang.timeout-seconds` | `4` | Tiempo máximo de verificación premium |
| `mojang.cache-seconds` | `3600` | Caché de verificación premium |

## modules/accounts/antibot/config.yml

| Clave | Por defecto | Notas |
|---|---|---|
| `enabled` | `false` | Interruptor del módulo; se aplica al momento |
| `window-seconds` | `10` | Ventana del límite por dirección |
| `max-joins-per-window` | `4` | Conexiones permitidas por ventana |
| `attack-mode.auto-enable` | `true` | Activa automáticamente el modo ataque ante picos globales de conexiones |
| `attack-mode.threshold` | `8` | Umbral de ingresos en la ventana que dispara automáticamente el modo ataque |
| `attack-mode.duration-seconds` | `60` | Segundos que permanece activo el modo ataque automático al dispararse |
| `checks.require-ping` | `false` | Exige un ping previo reciente desde la IP antes de aceptar el ingreso |
| `checks.alert-staff` | `true` | Avisa al personal conectado (`zn.antibot.admin`) cuando se activa el modo ataque |

## modules/travel/toolkit/config.yml

| Clave | Por defecto | Notas |
|---|---|---|
| `enabled` | `false` | Interruptor del módulo; se aplica al momento |
| `back.open-to-all` | `true` | `true`: todos los jugadores pueden usar `/zn back`; `false`: solo operadores (permiso `zn.teleport.back`). El cambio se aplica al recargar |
| `near-radius` | `100` | Radio de la lista de jugadores cercanos |
| `burn-ticks` | `100` | Duración del efecto de quemadura |
| `tpa-timeout-seconds` | `120` | Tiempo máximo de una solicitud de teletransporte |
| `teleport.warmup-seconds` | `3` | Segundos de espera antes de teletransportes a spawn, `/zn back` y `/zn rtp` (`zn.toolkit.bypass.warmup` lo omite) |
| `teleport.cancel-on-move` | `true` | Cancela la espera de teletransporte del toolkit si el jugador se mueve de bloque |
| `teleport.cancel-on-damage` | `true` | Cancela la espera de teletransporte del toolkit si el jugador recibe daño |
| `spawn.on-first-join` | `true` | Teletransporta al jugador al spawn guardado en su primer ingreso |
| `spawn.on-death` | `false` | Establece el punto de reaparición en el spawn guardado al morir |
| `back.save-on-death` | `true` | Guarda la ubicación de muerte como destino para `/zn back` |
| `back.cooldown-seconds` | `10` | Enfriamiento en segundos entre usos de `/zn back` (`zn.toolkit.bypass.cooldown` lo omite) |
| `rtp.rtp-min` | `-1000` | Coordenada mínima en bloques para `/zn rtp`; se actualiza y guarda con `/zn settpr` |
| `rtp.rtp-max` | `1000` | Coordenada máxima en bloques para `/zn rtp`; se actualiza y guarda con `/zn settpr` |
| `rtp.cooldown-seconds` | `60` | Enfriamiento en segundos entre usos de `/zn rtp` (`zn.toolkit.bypass.cooldown` lo omite) |

## Entrega de mensajes

Cada mensaje de chat de Nexus puede mostrarse en el chat, en la barra de acción, como título, u ocultarse.
Se cambia en Administración > Entrega de mensajes, con `/zn messages delivery` (permiso
`zn.messages.admin`) o en `config.yml`, sección `messages.delivery`.

| Tipo | Ejemplos | Canal recomendado |
| --- | --- | --- |
| `denied` | sin permiso, chat o comandos bloqueados en la cárcel | barra de acción |
| `notice` | pasar a AFK, recordatorio de silencio | barra de acción |
| `cooldown` | espera de teletransporte, teletransporte cancelado, enfriamientos | barra de acción |
| `result` | hogar guardado, pago enviado | chat |
| `error` | jugador no encontrado, valor no válido | chat |
| `info` | ayuda, líneas de uso, listas, estados | chat |

- Un mensaje de más de una línea siempre queda en el chat, salvo que esté oculto. Los mensajes con clic quedan en el chat.
- La consola siempre lo lee como chat.
- `throttle_ms` (por defecto `1500`): el mismo mensaje en barra de acción o título se muestra a un jugador como máximo una vez en ese tiempo. `0` quita el límite.
- `title_times`: `fade_in`, `stay` y `fade_out` en ticks (20 ticks son 1 segundo). El mensaje va como subtítulo.
- La cuenta atrás de reinicio y apagado conserva sus propios interruptores de chat, título y barra de acción en el módulo ServerControl.

Un mensaje puede ser distinto de su tipo. Usa su clave de idioma, por ejemplo para ver el enfriamiento de hogares en el chat:

```yaml
messages:
  delivery:
    overrides:
      homes:
        cooldown: "chat"
```

En el menú (Entrega de mensajes > Por mensaje) cada botón muestra el comienzo del mensaje y su canal; la ayuda emergente tiene el texto completo e indica si el canal viene del tipo o de una elección tuya.

Con comando: `/zn messages delivery homes.cooldown chat`, y `/zn messages delivery homes.cooldown default` para volver a seguir el tipo.

## Ajustes de riesgo

Pueden debilitar la seguridad o afectar lo que es de los jugadores. Todos son configurables y vienen con el valor seguro.
Recomendado (`/zn recommended` del módulo) vuelve a escribir el valor seguro cuando el tuyo es más débil, y `/zn recommended undo` lo restaura.

| Ajuste | Valor seguro | Riesgo al cambiarlo | Recomendado |
| --- | --- | --- | --- |
| `auth.min-password-length` | `8` | las contraseñas cortas se adivinan con facilidad | lo sube a 8 si es menor |
| `auth.premium.proxy-trust` | `false` | un proxy mal configurado permite suplantar una cuenta | pone `false` |
| `inventory.inspector.allow-modification` | `false` | el staff puede cambiar inventarios al inspeccionarlos | pone `false` |
| Módulos en instalación nueva | todos los módulos activos | un módulo cambia lo que ven los jugadores | activa los módulos recomendados |
| Módulo `trades` | activado | los jugadores se pasan objetos y dinero | no lo activa |

## modules/travel/homes/config.yml

| Clave | Valor por defecto | Notas |
|---|---|---|
| `default-max-homes` | `3` | Homes que un jugador puede crear sin permisos adicionales |
| `warmup-seconds` | `3` | Segundos de espera con partículas antes del teletransporte |
| `cooldown-seconds` | `5` | Segundos entre teletransportes a homes; `zn.homes.bypass.cooldown` lo omite |
| `cancel-on-move` | `true` | Moverse en horizontal durante la espera la cancela; girar la cabeza no |
| `cancel-on-damage` | `true` | Recibir daño durante la espera la cancela |

## modules/accounts/ban/config.yml

| Clave | Por defecto | Notas |
|---|---|---|
| `enabled` | `true` | Interruptor del módulo; se aplica al momento |
| `server-name` | `"the server"` | Nombre del servidor que se muestra como `<server>` en todas las pantallas de desconexión |
| `default-suspend-duration` | `"7d"` | Duración de `/zn suspend` cuando no se indica (`s`, `m`, `h`, `d`, `w` o `perm`) |

## modules/community/join/config.yml

| Clave | Por defecto | Notas |
|---|---|---|
| `enabled` | `false` | Interruptor del módulo; se aplica al momento |
| `title-fade.fade-in` | `10` | Entrada del título, en ticks |
| `title-fade.stay` | `80` | Permanencia del título, en ticks |
| `title-fade.fade-out` | `10` | Salida del título, en ticks |
| `chat.enabled` | `true` | Mensajes de primera entrada, entrada y salida |
| `chat.use-lang-format` | `true` | Usa las líneas pulidas de los archivos de idioma (`join.format.*`, EN/ES); un grupo público las reemplaza |
| `chat.vanilla-passthrough` | `false` | Mantiene la línea vanilla de entrada/salida y no envía línea de Nexus |
| `chat.events.first-join / join / quit` | `true` | Interruptor por evento; `false` oculta la línea de Nexus y la vanilla |
| `chat.colors.symbol-first-join / symbol-join / symbol-quit` | `#FFD166` / `#7FD18B` / `#E57373` | Color de la parte `<symbol>` (hex o nombre) |
| `chat.colors.name / verb / extra` | `#FFFFFF` / `#B8B8C8` / `#6E6E7E` | Colores de `<name>`, `<verb>` y `<extra>` |
| `chat.public.first-join` | `[]` | Lista pública para `first-join` |
| `chat.public.join` | `[]` | Lista pública para `join` |
| `chat.public.quit` | `[]` | Lista pública para `quit` |
| `chat.private.first-join` | `[]` | Lista privada para `first-join` |
| `chat.private.join` | `[]` | Lista privada para `join` |
| `chat.private.quit` | `[]` | Lista privada para `quit` |
| `title.enabled` | `false` | Títulos en pantalla |
| `title.public.first-join` | `[]` | Título público para `first-join` |
| `title.public.join` | `[]` | Título público para `join` |
| `title.public.quit` | `[]` | Título público para `quit` |
| `title.private.first-join` | `[]` | Título privado para `first-join` |
| `title.private.join` | `[]` | Título privado para `join` |
| `title.private.quit` | `[]` | Título privado para `quit` |
| `actionbar.enabled` | `false` | Líneas de action bar |
| `actionbar.public.first-join` | `[]` | Action bar pública para `first-join` |
| `actionbar.public.join` | `[]` | Action bar pública para `join` |
| `actionbar.public.quit` | `[]` | Action bar pública para `quit` |
| `actionbar.private.first-join` | `[]` | Action bar privada para `first-join` |
| `actionbar.private.join` | `[]` | Action bar privada para `join` |
| `actionbar.private.quit` | `[]` | Action bar privada para `quit` |
| `sound.enabled` | `false` | Sonidos de entrada y salida |
| `sound.public.first-join` | `[]` | Sonido público para `first-join` |
| `sound.public.join` | `[]` | Sonido público para `join` |
| `sound.public.quit` | `[]` | Sonido público para `quit` |
| `sound.private.first-join` | `[]` | Sonido privado para `first-join` |
| `sound.private.join` | `[]` | Sonido privado para `join` |
| `sound.private.quit` | `[]` | Sonido privado para `quit` |

`<event>` es `first-join`, `join` o `quit`. Cada entrada define `priority` y puede
definir `permission`; los mensajes usan `messages` (lista), los títulos usan `title` y
`subtitle`, y los sonidos usan `sound`, `volume` y `pitch`. Marcadores: `<player>`,
`<displayname>`, `<world>`, `<online>` y `<uniquejoins>` (el contador de
`join-stats.yml`).

## modules/community/chat/config.yml

### Canales

| Clave | Por defecto | Notas |
|---|---|---|
| `enabled` | `false` | Interruptor del módulo; se aplica al momento |
| `channels.default-channel` | `local` | Canal por defecto |
| `channels.local-radius` | `100` | Radio del chat local |
| `channels.shout-prefix` | `!` | Prefijo que envía al servidor entero |
| `channels.shout-permission` | `zn.chat.shout` | Nodo de permiso exigido para el prefijo `!` y `/zn chat shout` (respaldo `zn.chat.shout`) |

### Formato

| Clave | Por defecto | Notas |
|---|---|---|
| `formatting.local-format` | gris `[L]` prefijo/nombre/sufijo: mensaje | Formato MiniMessage local |
| `formatting.global-format` | dorado `[G]` prefijo/nombre/sufijo: mensaje | Formato MiniMessage global |
| `formatting.player-hover` | 6 líneas | Información al pasar el ratón |
| `formatting.player-click.action` | `SUGGEST_COMMAND` | Acción al hacer clic |
| `formatting.player-click.value` | `/msg <player>` | Valor de la acción |
| `formatting.groups.admin.priority` | `100` | Prioridad del grupo |
| `formatting.groups.admin.permission` | `zn.chat.group.admin` | Permiso del grupo |
| `formatting.groups.admin.local-format` | formato local de admin | Formato local |
| `formatting.groups.admin.global-format` | formato global de admin | Formato global |
| `formatting.groups.admin.player-hover` | 6 líneas | Información del grupo |
| `formatting.groups.admin.player-click.action` | `SUGGEST_COMMAND` | Acción del grupo |
| `formatting.groups.admin.player-click.value` | `/msg <player> ` | Valor de la acción |
| `formatting.groups.mod.priority` | `80` | Prioridad del grupo |
| `formatting.groups.mod.permission` | `zn.chat.group.mod` | Permiso del grupo |
| `formatting.groups.mod.local-format` | formato local de mod | Formato local |
| `formatting.groups.mod.global-format` | formato global de mod | Formato global |
| `formatting.groups.vip.priority` | `50` | Prioridad del grupo |
| `formatting.groups.vip.permission` | `zn.chat.group.vip` | Permiso del grupo |
| `formatting.groups.vip.local-format` | formato local de vip | Formato local |
| `formatting.groups.vip.global-format` | formato global de vip | Formato global |

### Marcadores

| Clave | Por defecto | Notas |
|---|---|---|
| `placeholders.item.enabled` | `true` | `[item]` y `[i]` |
| `placeholders.inventory.enabled` | `true` | `[inv]` |
| `placeholders.inventory.format` | dorado `[Inventory]` | Formato del marcador |
| `placeholders.inventory.hover` | Texto al pasar el ratón | Texto de ayuda |
| `placeholders.inventory.command` | `/zn inventory see <player>` | Comando al hacer clic |
| `placeholders.enderchest.enabled` | `true` | `[ender]` |
| `placeholders.enderchest.format` | lila `[EnderChest]` | Formato del marcador |
| `placeholders.enderchest.hover` | Texto al pasar el ratón | Texto de ayuda |
| `placeholders.enderchest.command` | `/zn inventory endersee <player>` | Comando al hacer clic |

### Menciones

| Clave | Por defecto | Notas |
|---|---|---|
| `mentions.enabled` | `true` | Menciones de jugadores |
| `mentions.format` | amarillo negrita `@target` | Formato de mención |
| `mentions.sound.enabled` | `true` | Sonido al mencionar |
| `mentions.sound.type` | `block.note_block.bell` | Sonido |
| `mentions.sound.volume` | `1.0` | Volumen |
| `mentions.sound.pitch` | `1.5` | Tono |
| `mentions.actionbar.enabled` | `true` | Aviso en action bar |
| `mentions.actionbar.message` | mensaje de mención | Texto del aviso |

### Moderación

| Clave | Por defecto | Notas |
|---|---|---|
| `moderation.cooldown-seconds` | `1.5` | Enfriamiento del chat |
| `moderation.cooldown-bypass-permission` | `zn.chat.bypass.cooldown` | Permiso para saltarlo |
| `moderation.anti-duplicate.enabled` | `true` | Bloquea mensajes repetidos |
| `moderation.anti-caps.enabled` | `true` | Bloquea mayúsculas excesivas |
| `moderation.anti-caps.min-message-length` | `6` | Longitud mínima para revisar mayúsculas |
| `moderation.anti-caps.max-caps-percent` | `60` | Porcentaje máximo de mayúsculas |
| `moderation.swear-filter.enabled` | `false` | Filtro de palabras |
| `moderation.swear-filter.block-message` | `false` | Bloquear en lugar de censurar |
| `moderation.swear-filter.censor-replacement` | `****` | Texto de censura |
| `moderation.swear-filter.blocked-words` | `[]` | Lista de palabras bloqueadas |

### Anuncios

| Clave | Por defecto | Notas |
|---|---|---|
| `announcements.enabled` | `false` | Anuncios programados |
| `announcements.interval-seconds` | `180` | Intervalo entre anuncios |
| `announcements.prefix` | prefijo Nexus | Prefijo del anuncio |
| `announcements.messages` | 3 líneas | Mensajes rotativos |

### Muerte

| Clave | Por defecto | Notas |
|---|---|---|
| `death.show-coordinates` | `false` | Incluye coordenadas de muerte en los anuncios de fallecimiento |

## modules/community/clans/config.yml

| Clave | Por defecto | Notas |
|---|---|---|
| `enabled` | `false` | Interruptor del módulo; se aplica al momento |
| `invite-seconds` | `120` | Validez de la invitación |
| `naming.min-name-length` | `3` | Longitud mínima del nombre de clan aplicada al crear y renombrar |
| `naming.max-name-length` | `32` | Longitud máxima del nombre |
| `naming.max-tag-length` | `0` | Letras del nombre del clan que muestra la lista TAB; `0` lo muestra entero |
| `naming.default-color` | `gold` | Color de la etiqueta de los clanes sin color propio: nombre de color o `#RRGGBB` |
| `membership.max-members` | `10` | Máximo de miembros por clan aplicado al invitar y aceptar |
| `membership.creation-cost` | `0` | Dinero cobrado al crear un clan, pagado con la economía de Nexus; `0` = gratis. No se cobra con el módulo de economía apagado |
| `gameplay.friendly-fire-default` | `false` | Fuego amigo por defecto |
| `gameplay.home-warmup-seconds` | `3` | Segundos de espera antes de teletransportar a `/zn clans home` (`zn.toolkit.bypass.warmup` lo omite) |
| `gameplay.max-allies` | `3` | Máximo de clanes aliados permitido al añadir aliados |
| `gameplay.max-rivals` | `5` | Máximo de clanes rivales permitido al añadir rivales |

## modules/admin/inventory/config.yml

| Clave | Por defecto | Notas |
|---|---|---|
| `enabled` | `true` | Interruptor del módulo; se aplica al momento |
| `rollback.save-on-death` | `true` | Guarda una copia automática del inventario en memoria al morir |
| `rollback.save-on-disconnect` | `true` | Guarda una copia automática del inventario en memoria al desconectarse |
| `rollback.max-snapshots-per-player` | `20` | Máximo de copias en memoria retenidas por jugador |
| `rollback.retention-days` | `7` | Días máximos de retención antes de purgar copias en memoria |
| `inspector.allow-modification` | `true` | Permite mover o modificar ítems dentro de `/zn inventory see` y `/zn inventory endersee` |

## modules/items/kits/config.yml

| Clave | Por defecto | Notas |
|---|---|---|
| `enabled` | `true` | Interruptor del módulo; se aplica al momento |
| `enchantments.allow-over-max-level` | `false` | `true` deja que un encantamiento de kit pase el nivel máximo de vanilla (hasta 255); `false` mantiene el máximo de vanilla |
| `enchantments.allow-any-item` | `false` | `true` deja poner un encantamiento en cualquier objeto (por ejemplo Filo en un pico); `false` solo en los objetos donde es válido |
| `first-join-give` | `true` | `true` entrega los kits marcados como "primera entrada" a un jugador la primera vez que entra; `false` hace que esos kits solo se reclamen a mano |

Las dos opciones de encantamientos y `first-join-give` también están en el editor de configuración (Panel de administración > Editor de configuración > Kits).

## modules/items/itemedit/config.yml

| Clave | Por defecto | Notas |
|---|---|---|
| `enabled` | `true` | Interruptor del módulo; se aplica al momento |
| `lore-lines` | `8` | Líneas máximas de lore |
| `limits.max-name-length` | `64` | Longitud máxima de caracteres aplicada a nombres personalizados de ítems |
| `limits.max-lore-line-length` | `128` | Longitud máxima de caracteres aplicada por línea de lore |
| `formatting.allow-color-codes` | `true` | Permite códigos de color clásicos (`&` y sección) en nombres y lore |
| `formatting.allow-minimessage` | `true` | Permite etiquetas MiniMessage en nombres y lore |
| `economy.repair-cost` | `0` | Niveles de XP cobrados por `/zn repair` sin `zn.admin` (`0` para gratis) |

## modules/community/tab/config.yml

| Clave | Por defecto | Notas |
|---|---|---|
| `enabled` | `false` | Interruptor del módulo; se aplica al momento |
| `tablist.enabled` | `true` | Activa o desactiva el renderizado de encabezado y pie en el tabulador |
| `tablist.update-interval-ticks` | `20` | Intervalo de actualización en ticks del servidor para el tabulador |
| `tablist.colorize-ping` | `true` | Colorea el marcador `<ping>` según la latencia del jugador |
| `tablist.nametag-color-admin` | `""` | Color del nombre de los administradores sobre la cabeza y en el chat (un nombre de color de Minecraft como `red` o `gold`); vacío = sin color |
| `tablist.nametag-color-default` | `""` | Color del nombre de los demás jugadores (un nombre de color de Minecraft como `gray`); vacío = sin color |
| `tablist.header` | 2 líneas | Líneas MiniMessage configuradas para el encabezado del tabulador |
| `tablist.footer` | 2 líneas | Líneas MiniMessage configuradas para el pie del tabulador |
| `bossbar.duration-ticks` | `200` | Duración en ticks de los anuncios con `/zn tab bossbar <texto>` |
| `bossbar.color` | `BLUE` | Color de barra de jefe usado por `/zn tab bossbar <texto>` |
| `bossbar.overlay` | `PROGRESS` | Estilo de división usado por `/zn tab bossbar <texto>` |

## modules/admin/debug/config.yml

| Clave | Por defecto | Notas |
|---|---|---|
| `enabled` | `false` | Interruptor del módulo; se aplica al momento |

## modules/admin/integrations/config.yml

| Clave | Por defecto | Notas |
|---|---|---|
| `enabled` | `false` | Interruptor del módulo; se aplica al momento |

## modules/admin/updater/config.yml

| Clave | Por defecto | Notas |
|---|---|---|
| `enabled` | `false` | Interruptor del módulo; se aplica al momento; la comprobación la controla `check-on-boot` |
| `check-on-boot` | `true` | Comprueba etiquetas nuevas en GitHub al arrancar cuando el módulo está activado |

## modules/admin/servercontrol/config.yml

| Clave | Por defecto | Notas |
|---|---|---|
| `enabled` | `false` | Interruptor del módulo; se aplica al momento |
| `default-delay-seconds` | `30` | Tiempo de cuenta regresiva por defecto antes de detener o reiniciar |
| `broadcast.chat` | `true` | Transmite los avisos de cuenta regresiva al chat público |
| `broadcast.title` | `true` | Muestra alertas de título y subtítulo en pantalla |
| `broadcast.actionbar` | `true` | Envía alertas en la barra de acción |
| `broadcast.bossbar` | `true` | Renderiza el progreso de cuenta regresiva en una barra de jefe |
| `broadcast.bossbar-color` | `red` | Color de la barra de jefe: pink, blue, red, green, yellow, purple o white |
| `restart_eta_seconds` | `60` | Segundos que se muestran como `<eta>` en la pantalla de reinicio |
| `restart-script` | `start.sh` | Script que se lanza cuando el servidor se apaga con `/zn servercontrol restart` (vacío = `start.bat` en Windows, `start.sh` en el resto; si falta, el script de `spigot.yml`; si no hay ninguno, el servidor solo se detiene) |

## modules/community/motd/config.yml

| Clave | Por defecto | Notas |
|---|---|---|
| `enabled` | `false` | Interruptor del módulo; se aplica al momento |
| `line-1` | `<gold><bold>Zelly's Nexus</bold></gold> <dark_gray>\| <yellow>Survival Server</yellow>` | Línea superior del MOTD en la lista multijugador |
| `line-2` | `<gray>Welcome to our server!</gray>` | Línea inferior del MOTD en la lista multijugador |
| `icon-file` | `server-icon.png` | Icono PNG de 64x64 ubicado en `modules/community/motd/icons/` |
| `presets.maintenance.line-1` | `<red><bold>Server Maintenance</bold></red>` | Línea 1 del perfil `maintenance` (`presets.maintenance`) |
| `presets.maintenance.line-2` | `<gray>We are currently updating. Back soon!</gray>` | Línea 2 del perfil `maintenance` |
| `presets.event.line-1` | `<gold><bold>Special Weekend Event!</bold></gold>` | Línea 1 del perfil `event` (`presets.event`) |
| `presets.event.line-2` | `<yellow>Double XP active right now! Join in!</yellow>` | Línea 2 del perfil `event` |

## modules/accounts/jail/config.yml

| Clave | Por defecto | Notas |
|---|---|---|
| `enabled` | `false` | Interruptor del módulo; se aplica al momento |
| `default-duration` | `15m` | Duración de condena por defecto si no se especifica |
| `blocked-commands` | `[/spawn, /home, /homes, /warp, /warps, /tp, /tpa, /tpaccept, /pay, /msg, /tell, /r]` | Comandos bloqueados durante el encarcelamiento |
| `block-chat` | `true` | Impide hablar y enviar mensajes mientras se esté encarcelado |
| `release-to-previous-location` | `true` | Devuelve a la ubicación previa al encarcelamiento al ser liberado |

## modules/travel/homes/config.yml

| Clave | Por defecto | Notas |
|---|---|---|
| `enabled` | `false` | Interruptor del módulo; se aplica al momento |
| `default-max-homes` | `3` | Límite base de hogares personales sin permisos extra |
| `warmup-seconds` | `3` | Tiempo de espera previo al teletransporte |
| `cooldown-seconds` | `5` | Tiempo de recarga entre teletransportes a hogares |
| `cancel-on-move` | `true` | Cancela el teletransporte si el jugador se mueve |
| `cancel-on-damage` | `true` | Cancela el teletransporte si el jugador recibe daño |

## modules/travel/warps/config.yml

| Clave | Por defecto | Notas |
|---|---|---|
| `enabled` | `false` | Interruptor del módulo; se aplica al momento |
| `warmup-seconds` | `3` | Tiempo de espera previo al teletransporte |
| `cancel-on-move` | `true` | Cancela el teletransporte si el jugador se mueve |
| `cancel-on-damage` | `true` | Cancela el teletransporte si el jugador recibe daño |
| `per-warp-permission` | `false` | Exige `zn.warps.<warp>` en lugar de `zn.warps.use` global |

## Archivos de idioma

Las traducciones viajan dentro del jar; no son archivos de la carpeta de datos.
`language` elige `en` o `es`; una clave ausente cae a inglés y un idioma que no carga
cae a inglés por completo. `/zn reload` aplica el idioma de inmediato.

## Carpeta de datos

```
plugins/ZellysNexus/
  config.yml                ajustes globales, copiado del jar en el primer arranque
  modules/<grupo>/<módulo>/ un config.yml por módulo, copiado en el primer arranque si falta
  lang/                     translations_en.yml, translations_es.yml (edita una línea para sobrescribirla; borra el archivo para regenerarlo)
  data/<grupo>/<módulo>/    datos de jugadores y del servidor de ese módulo
  logs/                     nexus-<fecha>.log, debug/ (informes de diagnóstico), audit/ (auditoría de acceso a datos de acceso)
  backups/                  copias con fecha hechas antes de cada migración
```

`<grupo>` es la carpeta del grupo de módulos (consulta [Módulos por grupo](modules.md#modulos-por-grupo)): `accounts`, `community`, `travel`, `items` o `admin`. Ejemplos: `modules/accounts/auth/config.yml`, `data/accounts/auth/auth.yml`, `data/community/clans/clans.yml`, `data/travel/homes/homes.yml`, `data/travel/economy/balances.yml`, `data/items/itemedit/items.yml`.
No se usa base de datos: cada almacén es un archivo YAML UTF-8.

## Datos sensibles de auth

Contraseñas, PIN, códigos de recuperación y códigos de restablecimiento de admin se guardan como hashes bcrypt; ningún código se escribe en un registro. El secreto TOTP
se cifran (AES-256-GCM) con una clave en `data/accounts/auth/secret.key`. El archivo se crea legible solo por su dueño y nunca se copia a las copias de `backups/` ni se exporta; por eso restaurar una copia necesita la propia `secret.key` del servidor.
Para leerlos un administrador necesita el código de acceso:

| Comando | Qué hace | Ejemplo |
|---|---|---|
| `/zn authdata setcode <código>` | Crea el código de acceso (una vez) | `/zn authdata setcode 482913` |
| `/zn authdata changecode <actual> <nuevo>` | Lo cambia | `/zn authdata changecode 482913 771204` |
| `/zn authdata view <jugador> <código>` | Muestra el estado de 2FA, PIN y código de recuperación (nunca un código) | `/zn authdata view Steve 482913` |

La misma consulta está en `/zn auth` como botón **Datos sensibles** (permiso `zn.auth.admin`). Cada intento queda en
`logs/audit/auth-access-<fecha>.log`; los códigos y secretos nunca llegan a ningún log. Opciones en `modules/accounts/auth/config.yml`:
`admin-access.min-code-length` (6), `admin-access.max-attempts` (3), `admin-access.lockout-seconds` (300).
