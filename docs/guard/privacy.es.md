# Datos de jugadores y privacidad

Qué guarda Guard de un jugador, cuánto tiempo, qué conexiones salen del servidor y cómo ver, exportar o borrar los datos de una persona.
Ábrelo en el juego con `/zg admin` > **Privacidad y datos de jugadores**. Permiso: `zguard.admin.owner` (operadores). Los jugadores tienen su propio comando, mira [Mis datos](#mis-datos-para-jugadores).

## Qué se guarda

| Dato | Uso | Se conserva |
|---|---|---|
| UUID del jugador, nombres de parcela, listas de confianza, bloques de parcela, regiones y piedras de protección | parcelas, regiones y piedras de protección | hasta que se quite |
| UUID y nombre del jugador, bloque, acción, posición y hora (módulo de registro) | consulta y reversión | `retention_days` del módulo de registro (`30` por defecto) |
| Contenido y posición de las tumbas | módulo de tumbas | hasta recogerla o caducar |
| Archivos de `logs/` | recargas y migraciones | `logs.keep_days` (`14`) |
| Líneas de `logs/data-deletions.log` | prueba de cada borrado: fecha, quién lo ejecutó, UUID | `privacy.audit_days` (`365`, `0` las conserva) |

Guard no guarda direcciones IP, correos ni contraseñas. El módulo de registro guarda el chat y los comandos tal como se escriben (los comandos de `track.command_redact` se guardan como `<redacted>`): lo que un jugador escribe ahí se queda hasta que caduque.

## Ver, exportar y borrar

| Comando | Menú | Qué hace |
|---|---|---|
| `/zg data view <jugador\|uuid>` | Privacidad y datos de jugadores > **Ver datos de un jugador** | Muestra lo que Guard guardó del jugador |
| `/zg data export <jugador\|uuid>` | Privacidad y datos de jugadores > **Exportar datos de un jugador** | Lo escribe en `data/exports/<uuid>-<fecha>.yml` |
| `/zg data delete <jugador\|uuid> -y` | Privacidad y datos de jugadores > **Borrar datos de jugador** (rojo, al final, con confirmación) | Lo borra, mira los [comandos](commands.md#zg-data) |
| `/zg data purge` | Privacidad y datos de jugadores > **Depurar datos caducados ahora** | Ejecuta la limpieza de retención al instante y muestra cuántos archivos de registro y líneas de auditoría borró |

La limpieza también se ejecuta sola cada 24 horas. Desactiva la exportación con `privacy.export_enabled` (**Permitir exportar datos** en `/zg config`). Una exportación contiene el nombre de parcela, los bloques de parcela, las regiones de las que el jugador es dueño (por nombre) y el número de regiones donde solo tiene confianza, el número y las fechas de las acciones registradas y el número de tumbas. Nunca contiene una contraseña, una dirección ni datos de otro jugador.

## Mis datos (para jugadores)

Cualquier jugador puede ver y exportar sus propios datos: `/zg mydata` (menú: **Mis datos**). No hace falta permiso (`zguard.user`). `/zg mydata view` muestra el resumen en el chat y `/zg mydata export` escribe el archivo. Solo un administrador puede borrar los datos: pídeselo al operador del servidor.

## Llamadas de red salientes

Guard hace exactamente cuatro llamadas salientes. Cada una se imprime en la consola en cada inicio y se lista en el juego con `/zg data network` (menú: Privacidad y datos de jugadores > **Conexiones salientes**). Una prueba falla la compilación si el código abre cualquier otra conexión. Ninguna llamada lleva datos de jugadores.

| Llamada | Servidor | Qué se envía | Interruptor (por defecto) |
|---|---|---|---|
| Búsqueda de actualizaciones | `api.github.com` | Una petición de la lista pública de versiones | `network.update_checks` (activado); se aplica con `/zg reload`. También se puede desactivar el módulo `updater` |
| Estadísticas de bStats | `bstats.org` | Estadísticas anónimas del servidor y estos gráficos: idioma, modo de interfaz, soporte Bedrock, canal de compilación, almacenamiento, módulos activos, plugins detectados | `network.metrics_enabled` (activado); se aplica al reiniciar. `plugins/bStats/config.yml` también lo desactiva para todo el servidor |
| Base de datos remota | El servidor de `storage.mysql.host` | Todo lo que Guard guarda, al servidor MySQL o MariaDB que configures | `storage.type` (`sqlite`, que no hace ninguna llamada) |
| Descarga de bibliotecas | `repo.maven.apache.org` | Nada del servidor ni de los jugadores: Paper descarga los controladores de base de datos una vez y los conserva | Ninguno: el cargador de bibliotecas de Paper corre antes de iniciar Guard |

La lista completa también está en `legal/PRIVACY.md`.
