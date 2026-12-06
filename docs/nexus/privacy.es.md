# Datos de jugadores y privacidad

Qué guarda Nexus de un jugador, cuánto tiempo se conservan las direcciones IP y cómo borrar los datos de una persona.
En el juego: `/zn admin` > **Datos de jugadores**, o `/zn data`. Permiso: `zn.data.admin` (operadores). Los jugadores tienen su propio comando, mira [Mis datos](#mis-datos-para-jugadores).

**Ajustes de privacidad**, en ese menú, abre un formulario solo con los ajustes `privacy.`.

## Borrar los datos de un jugador

1. Crea una vez el código de acceso: `/zn data setcode 482913` (es el mismo de `/zn authdata`).
2. Ejecuta `/zn data delete <jugador> <código>`, o usa **Borrar datos de un jugador** en el menú y confirma.

Funciona con jugadores conectados y desconectados; si está conectado, primero se le desconecta. Se puede usar el
UUID en lugar del nombre. Ejemplo: `/zn data delete Steve 482913`.

| Se borra | Se conserva |
|---|---|
| Cuenta, contraseña, secreto de doble factor e historial de acceso | Una línea en el registro de accesos con la fecha, quién lo hizo y el UUID, como prueba del borrado |
| Saldo, casas, correo del juego (también los mensajes que nombran al jugador), apodo, última conexión y esperas de kits | Warps, objetos y demás contenido del servidor que no trata de una persona |
| Pertenencia a clanes, estadísticas y mensajes del tablón que lo nombran; un clan propio pasa a otro miembro o se disuelve | El registro de un baneo en vigor (`privacy.keep-active-bans`) |
| Registro de cárcel, copias de inventario, estadísticas de entrada e historial de baneos | Los archivos del servidor (`usercache.json`, `playerdata/`, `whitelist.json`, `banned-players.json`, registros del servidor) y los datos de otros plugins |
| El nombre, UUID e IP del jugador en los registros de Nexus; en las copias de datos, los archivos y entradas guardados con su UUID | La lista de direcciones bloqueadas de AntiBot, y los registros de baneo, nombres e IP escritos en otros puntos de las copias de datos |

Los nombres se buscan como palabra completa: si un jugador se llama como una palabra corriente, esa palabra también
se oculta en los registros antiguos de Nexus. Revisa a mano los archivos del servidor y otros plugins cuando alguien pida el borrado.

## Cuánto tiempo se guardan los datos

Una limpieza se ejecuta un minuto después del arranque y luego cada 24 horas. Cada límite está en días y `0` guarda ese tipo de datos siempre. Cámbialos en **Ajustes de privacidad**.

| Qué | Clave en `config.yml` | Por defecto | Notas |
|---|---|---|---|
| Direcciones IP (cuentas, historial de acceso, historial de baneos por IP, registros de Nexus) | `privacy.ip-retention-days` | `90` | La dirección de un baneo por IP en vigor se mantiene hasta que termine |
| Líneas del historial de acceso de las cuentas de auth | `privacy.login-history-days` | `90` | Las sesiones abiertas solo viven en memoria; un acceso recordado dura lo que `session-hours` del módulo auth |
| Historial de baneos (expulsiones, levantamientos, baneos terminados) | `privacy.ban-history-days` | `0` (guardar) | Un baneo sin fin o en vigor nunca se borra |
| Registros de auditoría (`logs/audit`, `logs/pii-audit-*`) | `privacy.audit-days` | `365` | El registro de accesos es la prueba de cada borrado de admin: guárdalo el tiempo que necesites esa prueba |
| Archivos de registro de Nexus (`logs/nexus-*.log`) | `logs.retention-days` | `14` | |

Para ejecutar toda la limpieza ahora: `/zn data purge` o **Purgar datos antiguos ahora**; la respuesta indica cuántas entradas de cada tipo se borraron. La consola imprime la misma línea tras una ejecución diaria que haya borrado algo. Las copias de datos y los registros del servidor no se purgan. `/zn data purgeips` borra solo las direcciones IP.

## Llamadas de red salientes

Nexus hace exactamente tres llamadas de red salientes. Cada una tiene un interruptor, se imprime en la consola en cada arranque y se lista en el juego con `/zn data network` (menú: **Llamadas de red**, que también abre los interruptores). Una prueba hace fallar la compilación si el código abre cualquier otra conexión. Ninguna de estas llamadas lleva datos de jugadores salvo el nombre en la consulta de Mojang.

| Llamada | Servidor | Qué se envía | Cuándo | Interruptor (por defecto) |
|---|---|---|---|---|
| Búsqueda de actualizaciones | `api.github.com` | Una petición anónima de la lista pública de versiones del repositorio del plugin | Al arrancar (`updater.check-on-boot`) y con `/zn updater check` | `network.update-checks` (activa) |
| Consulta de nombre premium | `api.mojang.com` | El nombre de un jugador que entra, para la protección de nombres de auth. Apagada: no se envía ningún nombre y la protección no distingue nombres premium | Cuando entra un jugador, si el módulo auth está activo | `network.mojang-lookup` (activa) |
| Estadísticas de uso (bStats) | `bstats.org` | Estadísticas anónimas del servidor y estos gráficos: idioma, modo de interfaz, soporte Bedrock, canal de la versión, economía, módulos activos, plugins detectados | Cada 30 minutos tras el arranque | `network.metrics-enabled` (activa; se aplica al reiniciar). El archivo global `plugins/bStats/config.yml` también puede apagarla |

El relé de Discord (`integrations.discordsrv.enabled`) entrega el texto al plugin DiscordSRV, que es aparte, y no abre ninguna conexión propia. La lista completa está también en `legal/PRIVACY.md`.

<figure class="zp-shot" markdown>
![Diálogo de red con cada llamada saliente y su interruptor (Vanilla)](../assets/images/shots/es/data-network.png)
<figcaption>Ajustes de red · Vanilla</figcaption>
</figure>

<figure class="zp-shot" markdown>
![Diálogo de red con cada llamada saliente y su interruptor (Mod)](../assets/images/shots/es/data-network.mod.png)
<figcaption>Ajustes de red · Mod</figcaption>
</figure>

## Mis datos (para jugadores)

Cada jugador puede ver, exportar y borrar sus propios datos: `/zn mydata`, o **Mis datos** en el menú principal. No hace falta permiso (`zn.mydata`, activo para todos). Solo actúa sobre el jugador que lo escribe.

| Comando | Qué hace |
|---|---|
| `/zn mydata` | Abre el menú (o el resumen en el chat) |
| `/zn mydata view` | Muestra el nombre, si hay cuenta, la última dirección (acortada a `192.168.x.x`), las líneas del historial de acceso y cada archivo que guarda registros del jugador |
| `/zn mydata export` | Escribe `data/exports/<uuid>-<fecha>.yml` con los registros del propio jugador. Nunca incluye contraseñas, códigos, PIN ni claves. Se apaga con `mydata.export-enabled`; la espera entre exportaciones es `mydata.export-cooldown-seconds` (60) |
| `/zn mydata delete [contraseña]` | Borra todo lo guardado sobre el jugador y lo desconecta. Con cuenta se escribe la contraseña; sin cuenta, `/zn mydata delete confirm` |

El borrado usa el mismo código que el borrado de admin de arriba: se conserva el registro de un baneo en vigor y se escribe una línea de auditoría con el UUID. Borrar solo la cuenta de acceso es `/zn auth unregister <contraseña>` o **Borrar mi cuenta** en el menú de auth.

<figure class="zp-shot" markdown>
![Diálogo Mis datos con ver, exportar y borrar (Vanilla)](../assets/images/shots/es/mydata.png)
<figcaption>Mis datos · Vanilla</figcaption>
</figure>

<figure class="zp-shot" markdown>
![Diálogo Mis datos con ver, exportar y borrar (Mod)](../assets/images/shots/es/mydata.mod.png)
<figcaption>Mis datos · Mod</figcaption>
</figure>

## Filtro de datos personales

A veces los jugadores escriben un teléfono, un correo o una dirección en la descripción de un clan, el nombre de una casa o el chat. El filtro busca cuatro tipos de datos personales en el texto que escriben los jugadores y actúa. Reduce accidentes; no garantiza la privacidad, y no puede leer lo escrito en imágenes ni en un idioma que no conoce.

| Tipo | Detecta | No detecta |
|---|---|---|
| Correo | `bob@sitio.com`, `bob (at) sitio (dot) com`, `bob at sitio dot com`, caracteres de ancho completo y parecidos | Frases como "look at the dot com bubble" |
| Teléfono | De 7 a 15 dígitos con espacios, guiones, puntos o paréntesis, también con dígitos parecidos | Coordenadas (`120 64 -300`, `120 64 300`), fechas, versiones, cantidades de objetos |
| Tarjeta | De 13 a 19 dígitos que pasan la comprobación de tarjeta | Números largos que no la pasan |
| Dirección | `12 Main Street`, `221b Baker Street`, `calle Mayor 12`, `Avenida de la Paz nº 5` | Un número junto a una palabra que no es de calle |

Actúa en todas las cajas de texto de Nexus en los diálogos de vanilla, los formularios de Bedrock y el mod cliente, en el chat público (también cuando el número va partido en dos mensajes enviados en 30 segundos) y en los comandos que guardan texto (`/zn clans create`, `rename`, `description`, `/zn homes set`). No se filtran las contraseñas, códigos, PIN, nombres de jugador, cuadros de búsqueda ni los textos que pone el staff en los menús de administración. El staff con `zn.privacy.bypass` (operadores por defecto) se salta el filtro.

Modos (`privacy.pii.text-mode` para diálogos, formularios y comandos; `privacy.pii.chat-mode` para el chat):

- `warn`: el texto se conserva y se avisa al jugador.
- `mask`: el dato personal pasa a `***` y se avisa al jugador (por defecto en diálogos y comandos).
- `block`: el texto no se guarda ni se envía y se dice qué hacer (el diálogo se abre de nuevo vacío).

Por defecto el chat usa `warn`, así que una conversación normal nunca se corta. En los campos de texto se muestra una línea **No escribas aquí tu nombre real…** (`privacy.pii.warn`).

Qué se registra: una línea por detección en `logs/pii-audit-<fecha>.log` con el jugador, dónde (`text` o `chat`), los tipos y cuántos. El texto detectado no se escribe nunca en ningún archivo ni registro.

| Clave | Por defecto | Dónde cambiarla |
|---|---|---|
| `privacy.pii.enabled` | `true` | Hub de admin > Datos de jugadores > Ajustes de privacidad |
| `privacy.pii.warn` | `true` | igual |
| `privacy.pii.text-mode` | `mask` | igual |
| `privacy.pii.chat-mode` | `warn` | igual |
| `privacy.pii.screen-commands` | `true` | igual |
| `privacy.pii.detect-email`, `detect-phone`, `detect-card`, `detect-address` | `true` | igual |
| `privacy.pii.min-phone-digits` | `7` | igual (6 a 12) |

<figure class="zp-shot" markdown>
![Diálogo de descripción del clan con el aviso de datos personales (Vanilla)](../assets/images/shots/es/pii-warning.png)
<figcaption>Aviso de datos personales · Vanilla</figcaption>
</figure>

<figure class="zp-shot" markdown>
![Diálogo de descripción del clan con el aviso de datos personales (Mod)](../assets/images/shots/es/pii-warning.mod.png)
<figcaption>Aviso de datos personales · Mod</figcaption>
</figure>

## Correo y edad

Nexus no pide ni guarda correos ni teléfonos.
La edad mínima es de 13 años (o la superior que fije tu país, hasta 16): no recojas correos de jugadores más jóvenes.
