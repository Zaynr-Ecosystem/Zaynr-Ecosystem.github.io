# Para administradores

Todo lo necesario para configurar y mantener BlockProt Reloaded.

- [Configuración](configuration.md): cada clave con su valor por defecto, editable en el juego desde el menú de admin.
- [Comandos de admin, permisos y niveles de staff](commands.md).
- [Almacenamiento e integraciones](index.md), incluida la pila con Zelly's Nexus y Zelly's Guard.

Ejemplo: `/bp admin` abre el menú de admin con ajustes, estadísticas y herramientas.

Jugadores: mirad la [sección de jugadores](players.md).

## Servicios externos

Tres interruptores controlan lo que BlockProt Reloaded envía a internet. Están en `/bp admin` > Configuración >
Notificaciones y en `config.yml`. `/bp network` lista cada conexión saliente con su estado, y la consola imprime la misma lista en cada arranque.

| Interruptor | Contacta | Apagado |
|---|---|---|
| `check_for_updates` | `api.github.com` | Sin búsqueda ni avisos de actualización; `/bp update` indica que está desactivada |
| `metrics_enabled` | `bstats.org` (software del servidor, Java, número de jugadores, gráficos del plugin) | No se envía nada a bStats; se aplica tras reiniciar |
| `skin_lookups` | Mojang, `playerdb.co`, `api.geysermc.org` (nombre, UUID o XUID de Bedrock) | Las cabezas muestran la skin solo si el servidor ya la tiene (jugadores conectados, SkinsRestorer) |

Ejemplo: ejecuta `/bp network skins off`, o pon `skin_lookups: false` en `config.yml` y usa `/bp reload`. El índice MySQL opcional solo habla con la base de datos que configures. La lista completa está en el [archivo de privacidad](https://github.com/VictorGugug/BlockProt-Reloaded/blob/main/legal/PRIVACY.md).

## Distribución de los menús

Las pantallas de lista del menú de admin (bloqueables, auto-drop, ajustes por mundo, niveles de staff,
caducidad por mundo, desbloqueo y borrado de protecciones) ponen primero las acciones masivas y
terminan con la fila `Anterior | Inicio | Siguiente`; `Inicio` vuelve al menú de admin. Las acciones
que borran protecciones son rojas, van al final del menú de admin y piden confirmación: quitar un
bloqueo desde la lista de desbloqueo, borrar las protecciones de un mundo y quitar un rol de staff.

## Menú de admin en Bedrock

El formulario de Bedrock sigue el orden del diálogo de Java y comprueba los mismos permisos: bloqueables,
configuración, niveles de staff, caducidad por mundo, integraciones, estadísticas, información de jugadores,
recarga, actualización, diagnósticos, acerca de, desbloqueo y borrado de protecciones. Los niveles de staff y
la caducidad por mundo solo salen si están activados. Las pantallas que actúan sobre un jugador piden el nombre.

## Servidores sin la API de diálogos

Los menús necesitan Paper 1.21.7 o superior. En un servidor sin la API de diálogos, un comando de menú responde
al jugador en el chat qué hacer: actualizar el servidor, o poner `use_menus: false` y usar `/bp help`. La consola
avisa una vez; el resumen de arranque y `/bp about` muestran `API de diálogos: No disponible`.
