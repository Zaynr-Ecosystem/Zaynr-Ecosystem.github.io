# Datos de jugadores y privacidad

Qué guarda BlockProt Reloaded de un jugador, cuánto tiempo lo guarda, qué conexiones salen del servidor y cómo ver, exportar o borrar tus propios datos.
BlockProt Reloaded funciona en un servidor que puede administrar otra persona. El **operador del servidor** decide qué se recoge y durante cuánto tiempo, y es la persona a quien dirigirte por tus datos. El autor de BlockProt Reloaded no recibe datos de jugadores de tu servidor.

## Qué se guarda

| Dato | Dónde |
|---|---|
| UUID de dueños y amigos de bloques y entidades protegidos | datos de bloque y de entidad (NBT) en el mundo; un índice MySQL opcional |
| Caché de UUID y nombre de jugador | `plugins/BlockProtReloaded/data/usercache.sqlite` |
| Auditoría de accesos: UUID y nombre del jugador, mundo, posición, acción, hora | `plugins/BlockProtReloaded/data/audit.sqlite` |
| Registros de sesión y copias de seguridad | `logs/` y `backups/` en la carpeta del plugin |

BlockProt Reloaded no tiene ningún campo para direcciones IP, correos ni contraseñas en estos almacenes.

## Servicios externos

`/bp network` lista cada conexión de abajo con su estado actual, y la misma lista se imprime en la consola en cada arranque. Cada conexión tiene su propio interruptor en `config.yml` y en `/bp admin` > Config > Notificaciones.

| Conexión | Servidor | Qué recibe | Interruptor |
|---|---|---|---|
| Comprobación de versión | `api.github.com` | la versión del plugin; ningún dato de jugadores | `check_for_updates` |
| Estadísticas de uso (bStats, plugin `31548`) | `bstats.org` | software y versión del servidor, Java, sistema operativo, número de jugadores y estos gráficos del plugin: idioma, modo de interfaz, integraciones, uso de funciones, perfil de bloques bloqueables, almacenamiento, escala de protección (un rango como 51-250 bloques protegidos, nunca una cantidad ni una ubicación), si se aplicó la configuración recomendada, soporte Bedrock, soporte de diálogos, canal de la compilación | `metrics_enabled` (requiere reinicio) |
| Cabezas de jugador | `playerdb.co`, `sessionserver.mojang.com`, `api.geysermc.org` | un nombre de jugador, UUID o XUID de Bedrock | `skin_lookups` |
| Índice MySQL (opcional) | `mysql.host` | filas del índice de protecciones, solo hacia la base de datos que configures | `mysql.enabled` |

El archivo compartido de bStats `plugins/bStats/config.yml` (`enabled: false`) también apaga bStats para todos los plugins del servidor.

## Retención y borrado

| Dato | Cuánto tiempo | Ajuste |
|---|---|---|
| Líneas de auditoría de accesos (`data/audit.sqlite`) | 365 días, se revisa al arrancar y cada día; las filas más antiguas también salen al llegar a 50 000 filas | `audit_retention_days` (`0` conserva todas) |
| Archivos de registro de sesión (`logs/`) | 30 días, se revisa al arrancar y cada día | `log_retention_days` (`0` conserva todos) |
| Bloques protegidos y amigos | hasta que el dueño los desbloquea, o `inactivity_cleanup_days` quita las protecciones de jugadores inactivos (desactivado por defecto) | `inactivity_cleanup_days` |
| Caché de nombres (`data/usercache.sqlite`) | no tiene fecha, así que no caduca; un administrador puede borrar la entrada de un jugador | `/bp mydata delete <jugador> confirm` |

Todos los ajustes de retención están en `/bp admin` > Config > Mantenimiento, en diálogos y formularios Bedrock.

## Mis datos

Cada comando tiene entrada de menú (botón **Mis datos** en el menú de usuario, diálogos y formularios Bedrock).

| Comando | Qué hace |
|---|---|
| `/bp mydata` | Muestra lo que se guarda de ti: bloques protegidos, líneas del registro de accesos y ajustes guardados |
| `/bp mydata export` | Escribe una copia en `plugins/BlockProtReloaded/data/exports/<uuid>-<hora>.yml`. El archivo solo contiene tus propios datos y nunca una contraseña ni una dirección, porque BlockProt Reloaded no guarda ninguna. Interruptor `mydata_export_enabled`; espera entre exportaciones `mydata_export_cooldown_seconds` (`60`) |
| `/bp mydata delete confirm` | Borra tus líneas del registro de accesos y tus búsquedas guardadas. Los bloques protegidos y los amigos se quedan: son la propia protección. Desbloquéalos o cédelos con `/bp transferall` |

Los administradores con el permiso de configuración usan `/bp mydata view <jugador>` y `/bp mydata delete <jugador> confirm`; el segundo también quita el nombre en caché. Las búsquedas guardadas de un jugador desconectado solo se alcanzan mientras ese jugador está conectado.

## Preguntas

Escribe al editor, Zar, a vgomez89@outlook.com, sin datos personales en el mensaje. Nunca publiques datos personales en un issue público.
