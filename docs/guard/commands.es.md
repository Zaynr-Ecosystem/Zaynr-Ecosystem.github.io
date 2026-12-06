# Comandos

Todas las operaciones de Zelly's Guard se ejecutan estrictamente bajo un único comando:

- `/zg`

Sin argumentos, un jugador abre el centro de protección de usuario; la consola recibe una
línea de uso. Los subcomandos desconocidos devuelven un error traducido, los subcomandos
exclusivos de jugadores se bloquean desde la consola y el autocompletado solo sugiere los
subcomandos que el emisor tiene permitido usar.

## Referencia de comandos

| Comando | Permiso | Solo jugadores | Descripción |
|---|---|---|---|
| `/zg` | `zguard.user` | sí | Abre el hub del jugador; la consola recibe la sintaxis de uso |
| `/zg` | `zguard.user` | sí | Abre el hub de usuario con `use-menus` en `true` (por defecto); si no, muestra la ayuda |
| `/zg menu` | `zguard.user` | sí | Abre el diálogo del hub de usuario |
| `/zg user` | `zguard.user` | sí | Abre el diálogo del hub de usuario |
| `/zg admin` | `zguard.admin` | sí | Abre el hub de administración con las secciones que permite el nivel |
| `/zg config` | `zguard.admin` | sí | Abre el editor interactivo de configuraciones globales y modulares. `/zg config <module>` rechaza un nombre de módulo desconocido. |
| `/zg config search <texto>` | `zguard.admin` | no | Busca opciones por nombre, clave o descripción y abre los resultados (la consola muestra `módulo.clave = valor`). Ejemplo: `/zg config search cooldown` |
| `/zg config modules`, `enable <módulo>`, `disable <módulo>`, `get <módulo> [ajuste]`, `set <módulo> <ajuste> <valor>` | `zguard.admin` | no | Control de módulos sin menús, también desde la consola. Lo limita `console_control`: ver [Control desde la consola](configuration.md#control-desde-la-consola). Ejemplo: `zg config disable blacklist` |
| `/zg recommended` | `zguard.admin` | no | `<all\|config\|modules\|<module>> [force]` aplica en cascada los valores recomendados (`undo <target>` los restaura); rechaza `exclude` (solo Nexus) |
| `/zg help` | `zguard.user` | no | Enumera todos los subcomandos que el emisor puede usar |
| `/zg help <módulo>` | `zguard.user` | no | Explica un módulo: qué hace, uso y ejemplo. El mismo texto que **¿Qué es esto?** en su menú. Ejemplo: `/zg help claims` |
| `/zg reload` | `zguard.admin.owner` | no | Recarga la configuración, perfiles de mundo y traducciones, informando del tiempo |
| `/zg about` | `zguard.user` | no | Diálogo de información para jugadores; en consola muestra versión, lema y plataforma. `/zg info` sigue funcionando como atajo |
| `/zg modules` | `zguard.modules` | no | Cada módulo por grupo (Terreno y protección, Combate y PvP, Mundo y seguridad, Administración y herramientas) con activo o no en palabras y su propósito en una línea. Los jugadores ven un diálogo; la consola recibe líneas de chat. También está en el menú principal (Resumen) y en el de administración (Configuración) |
| `/zg lang` | `zguard.admin` | no | `<en\|es\|menu>` cambia el idioma activo o abre el selector de idioma |
| `/zg claim` | `zguard.user` | sí | Parcelas: `menu [claim]`, `wand`, `confirm`, `cancel`, `select`, `list`, `rename`, `borders [claim]`, `locate [claim]`, `flags [claim]`, `flag <flag> <value>`, `members [claim]` (`trustlist`), `trust <player> [level]`, `untrust <player>`, `greeting`, `farewell`, `subdivide`, `blocks [player]`, `transfer <player>`, `abandon [claim]`; `blocks give|take` requiere `zguard.admin.t2` |
| `/zg region` | `zguard.user` | no | Gestión de regiones: `here`, `info [region]`, `list`, `show [region]`, `tp <region>`, `sethome <region>` (`create`, `delete`, `flag` requieren `zguard.admin.t2`) |
| `/zg stone` | `zguard.user` | sí | Piedras de protección: `info`, `menu`, `list`, `buy`, `give`, `tier` (sin argumentos abre el menú) |
| `/zg blockprot [admin]` | `zguard.user` | sí | Abre el menú de usuario o administración de BlockProt Reloaded directamente (requiere `use_menus: true` en BPR) |
| `/zg pvp` | `zguard.user` | sí | Control personal de PvP: `toggle`, `on`, `off`, `status`, `newbie [off]`, `menu` (sin args abre menú) |
| `/zg graves` | `zguard.user` | sí | Recuperación de tumbas: `info`, `list`, `locate`, `menu` (sin args abre menú) |
| `/zg blacklist` | `zguard.admin.t1` | no | Lista negra de bloques y objetos: `menu`, `list`, `add <material>`, `remove <material>` |
| `/zg integrations` | `zguard.admin.t1` | no | Abre el menú de integraciones; la consola recibe la lista de plugins vinculados |
| `/zg messages delivery` | `zguard.admin` | no | Dónde lee cada mensaje el jugador: chat, barra de acción, título u oculto; sin argumentos abre el menú |
| `/zg worlds` | `zguard.admin` | no | Perfiles de mundo: `list`, `enable`, `disable`, `reload`, `info`, `create`, `rename`, `delete`, `set`, `<mundo> profile`, `<mundo> flag`; sin argumentos abre el menú |
| `/zg data` | `zguard.admin.owner` | no | Abre el menú Privacidad y datos de jugadores |
| `/zg data delete <jugador\|uuid>` | `zguard.admin.owner` | no | Borra de forma permanente todo lo que Guard guardó sobre un jugador, conectado o no; requiere `-y` |
| `/zg data view <jugador\|uuid>` | `zguard.admin.owner` | no | Muestra lo que Guard guardó de un jugador, conectado o no |
| `/zg data export <jugador\|uuid>` | `zguard.admin.owner` | no | Escribe lo que Guard guardó de un jugador en `data/exports/` |
| `/zg data network` | `zguard.admin.owner` | no | Lista cada llamada de red saliente con su estado e interruptor |
| `/zg data purge` | `zguard.admin.owner` | no | Ejecuta la limpieza de retención ahora y muestra cuántos archivos de registro y líneas de auditoría borró |
| `/zg mydata [view\|export]` | `zguard.user` | sí | Un jugador ve o exporta lo que Guard guardó de él |
| `/zg log` | `zguard.admin.t1` | no | Registro de acciones: `menu`, `inspect`, `lookup`, `rollback`, `restore`, `apply`, `cancel`; `purge` requiere `zguard.admin.t3` |
| `/zg antixray` | `zguard.admin.t1` | no | Monitor anti-xray: `menu`, `reports`, `check <player>`, `reset <player>` |
| `/zg debug` | `zguard.admin.t3` | no | Ejecuta la suite de diagnósticos |
| `/zg import <griefprevention|worldguard>` | `zguard.admin` | no | Importa claims de jugadores de GriefPrevention o regiones de WorldGuard como parcelas y regiones de Guard; se omiten las que se solapan con una región existente |

## Niveles de administración

Con `admin_tiers.enabled: false` (por defecto) `zguard.admin` concede todas las
capacidades de administración. Con `true`, la cadena es `zguard.admin.t1` (moderación
diaria), `zguard.admin.t2` (acciones sobre otros jugadores y sus objetos),
`zguard.admin.t3` (ajustes del mundo y del servidor) y `zguard.admin.owner` (recarga y
controles de propietario). Cada nivel satisface a los inferiores; `zguard.admin.custom` está declarado con valor `false` por defecto como nodo reservado sin uso actual (ningún comando ni diálogo lo comprueba). Cada clic vuelve a comprobar su nodo en los diálogos de Paper y en los
formularios de Bedrock.

## Cómo leer las líneas de uso

`<valor>` es obligatorio, `[valor]` es opcional y `a|b` significa elegir uno. `/zg help` lista cada comando que puedes usar con sus argumentos; pasa el cursor sobre una línea para ver un ejemplo, o usa `/zg help <comando>` (por ejemplo `/zg help claim`, que también explica cómo reclamar terreno). Cada módulo responde además a `help` con su propia página: `/zg region help`, `/zg graves help`, `/zg log help`, etc. muestran qué hace el módulo, su uso y un ejemplo. `/zg claim help` lista cada subcomando de claim con un ejemplo, como `/zg claim trust Steve build`. El autocompletado ofrece los mismos comandos.

## Detalles de los comandos

### `/zg menu` y `/zg user`

El hub de jugador muestra solo los módulos activados (Regiones y claims, Piedras de protección, Tumbas, Combate y PvP) y el botón Administración, según permisos. Acerca de, Configuración, Idiomas, Integraciones, Registro, Anti-Rayos X, Bloques restringidos, Diagnóstico y Recarga están en el hub de administración (`/zg admin`). Si Zelly's Nexus abrió el menú desde la pantalla del mod de cliente, Atrás en la pantalla superior vuelve allí.

- `/zg menu` - abre el centro de protección de usuario.
- `/zg user` - abre el centro de protección del jugador.

### `/zg lang`

- `/zg lang [menu]` - abre el selector de idioma interactivo para jugadores (o muestra el idioma activo en consola).
- `/zg lang <en|es>` - cambia directamente el idioma activo.
- Con `nexus.follow_language` activado y Zelly's Nexus instalado, Guard usa el idioma de Nexus (se aplica al arrancar y con `/zg reload`). Elegir un idioma aquí desactiva ese ajuste, y Guard lo avisa.

### `/zg claim`

La gestión actúa sobre la parcela en la que está el jugador. Fuera de una parcela, los comandos con `[claim]` aceptan un número de la lista o el nombre de la parcela (el autocompletado muestra ambos); sin él, se abre un selector con el nombre, las coordenadas, la dimensión y el tamaño de cada parcela. Pueden gestionarla el dueño, los jugadores con confianza de gestión y quien tenga `zguard.bypass`. Las parcelas muestran un nombre legible, `Reclamo de <dueño> #n` por defecto.

- `menu [claim]` (o `settings`) - abre el diálogo de ajustes de la parcela.
- `wand` (o `create`) - entrega la varita; clic derecho en dos esquinas, revisa la vista previa y luego `confirm`. Con `wand.remove_after_use` la varita sale del inventario tras confirmar o cancelar; no se puede guardar en contenedores y al soltarla desaparece.
- `confirm` - crea la parcela de la vista previa.
- `cancel` - cancela la selección de la varita y borra la vista previa. Agacharse y hacer clic con la varita hace lo mismo.
- `rename <nombre|reset>` - pone nombre a la parcela; `reset` vuelve al nombre por defecto.
- `borders [claim]` - dibuja columnas de partículas en las esquinas y a lo largo de los bordes, desde `borders.below` bloques bajo ti hasta `borders.above` sobre ti, siguiéndote mientras se muestran.
- `locate [claim]` - muestra un haz en el centro de la parcela hasta el límite de altura e indica sus coordenadas, distancia y dimensión.
- `flags [claim]` - abre la página Permisos de la parcela.
- `locks [claim]` - lista los bloques con candado de la parcela y abre sus menús (necesita BlockProt Reloaded).
- `locks open <x> <y> <z> [claim]` - abre el menú de candado del bloque en esas coordenadas, igual que pulsar su fila.
- `locks strangers [claim]` - quita, tras confirmar, los candados de quienes no son miembros.
- `greeting <texto|on|off>` y `farewell <texto|on|off>` - mensaje al entrar o salir (colores con `&` si el servidor lo permite). Ejemplo: `/zg claim greeting &aBienvenido a mi granja`.
- `transfer <jugador>` - da la parcela a otro jugador, que debe tener bloques de parcela suficientes.
- `abandon [claim]` - abandona una parcela tuya, tras una confirmación.
- `trust <player> [access|container|build|manage]` - fija el nivel de confianza de un miembro; sin nivel usa `trust.default_level`. Solo el dueño puede dar o cambiar el nivel manage.
- `untrust <player>` - quita a un miembro.
- `members [claim]` o `trustlist` - lista los miembros y sus niveles.
- `subdivide` - pone la pala en modo subdivisión; las dos siguientes esquinas dentro de tu parcela crean una subdivisión. Repítelo para volver.
- Redimensionar: clic derecho con la pala en una esquina de tu parcela y luego en el nuevo sitio de la esquina.
- `flag <flag> <allow|deny|none>` - fija `pvp`, `mob-spawning`, `fire`, `explosions`, `entry`, `build`, `protected-blocks`, `interact`, `use`, `chest-access`, `item-drop`, `item-pickup` o, en una subdivisión, `inherit`.
- `flag <greeting|farewell> <texto|none>` - texto que se muestra al entrar o salir (códigos de color con `&`).
- `list` - lista tus parcelas.
- `blocks [player]` - muestra los bloques de parcela disponibles, usados y totales; ver el saldo de otro jugador requiere `zguard.admin.t1`.
- `blocks <give|take> <player> <amount>` - cambia los bloques extra de un jugador (`zguard.admin.t2`).

Los niveles se acumulan: access abre puertas, vallas, botones y palancas; container además abre cofres y otros contenedores; build además coloca y rompe bloques; manage además edita miembros y banderas.

### `/zg region`

- `here` - muestra la información de regiones en tu posición actual exacta.
- `info [region]` - inspecciona mundo y prioridad de una región específica (o la actual si se omite).
- `list` - enumera las regiones que posees; el staff con `zguard.admin.t1` ve todas las regiones.
- `create <name> [radius]` - con radio, un cuadrado a tu alrededor; sin radio, tu selección de WorldEdit (`zguard.admin.t2`).
- `tp <region>` - te teletransporta al punto de la región, o a lo alto de su centro; requiere confianza `access` en ella o `zguard.admin.t1`.
- `tp`, `show` y `sethome` aceptan también el nombre que muestran los menús y las listas (`/zg region tp Reclamo de Steve #1`). Un claim aparece por su nombre propio o por dueño y número, y una piedra de protección por su nombre o posición; los ids internos nunca se muestran.
- `show [region]` - dibuja los bordes de la región con partículas durante `visualizer_duration_seconds`.
- `sethome <region>` - fija el punto de teletransporte donde estás dentro de la región; requiere confianza `manage` o `zguard.admin.t2`.
- `flag <region|__global__[:mundo]> <flag> <valor>` - fija una bandera (`zguard.admin.t2`); `__global__` es todo el mundo en el que estás, `__global__:<mundo>` desde la consola.

### `/zg stone`

- `info` - muestra tu límite de piedras de protección.
- `menu` - abre el menú de gestión de piedras de protección.
- `list` - lista las piedras con su id, nombre, zona y precio.
- `buy <piedra>` - compra una piedra cuando tiene precio y hay una economía instalada.
- `give <jugador> <piedra|all> [cantidad]` - entrega de 1 a 640 objetos de piedra a un jugador conectado (`zguard.admin`; funciona desde la consola).
- `tier set <piedra> <campo> <valor>` - cambia una piedra: `material`, `radius_x`, `radius_y`, `radius_z`, `name`, `lore` (líneas separadas por `|`), `glow`, `price` o `item_model`; `-` borra un texto. Fijar `material` en un nombre nuevo crea la piedra (`zguard.admin`).
- `tier delete <piedra> confirm` - elimina un tipo de piedra (`zguard.admin`).

Ejemplo: `/zg stone tier set gold material GOLD_ORE` y después `/zg stone give Alex gold`.

### `/zg pvp`

- `/zg pvp` - abre el menú interactivo de combate y estado de PvP.
- `/zg pvp toggle` - conmuta tu disposición personal para combate PvP.
- `/zg pvp on` - activa tu modo PvP personal.
- `/zg pvp off` - desactiva tu modo PvP personal.
- `/zg pvp status` - muestra si tu PvP personal está activo.
- `/zg pvp newbie [off]` - muestra los minutos de protección de novato que quedan, o la termina con `off`.
- `/zg pvp menu` - abre el menú de combate.

### `/zg graves`

- `/zg graves` - abre el menú interactivo de tumbas.
- `/zg graves info` - muestra tus tumbas activas, la expiración en minutos, el porcentaje de XP conservado y si la brújula y el holograma están activos.
- `/zg graves list` - enumera las coordenadas de tus tumbas registradas.
- `/zg graves locate` - orienta tu brújula o te indica las coordenadas exactas de tu última muerte.
- `/zg graves menu` - abre el menú de tumbas.
- Con `teleport.enabled` activado, el menú de tumbas ofrece teletransportarte a tu tumba; requiere el permiso `zguard.graves.teleport`.

### `/zg blockprot`

Los bloqueos de contenedores los gestiona BlockProt Reloaded.

- `/zg blockprot` - abre el menú de usuario de BlockProt Reloaded. Con los menús de BlockProt desactivados, un jugador recibe los comandos que usar (`/bp help`) y un administrador cómo activarlos.
- `/zg blockprot admin` - abre el panel de administración de BlockProt Reloaded (`zguard.admin.t1`).

### `/zg blacklist`

- `menu` - abre el diálogo de la lista negra (lista, añadir el objeto en la mano, quitar entradas).
- `list` - muestra los materiales en la lista negra.
- `add <material>` y `remove <material>` - editan `denied_blocks` en `modules/world/blacklist/config.yml`.
- Con el módulo apagado el comando responde que la lista negra está desactivada.

### `/zg integrations`

- `/zg integrations` - abre el menú interactivo de integraciones para jugadores; imprime la lista de plugins vinculados en consola.

### `/zg messages`

- `/zg messages delivery` abre Panel de administración > Entrega de mensajes; la consola recibe el canal de cada tipo.
- `delivery <tipo|mensaje> [chat|actionbar|title|none|default]` muestra o cambia un canal. Tipos: `denied`, `notice`, `cooldown`, `result`, `error`, `info`. Ejemplo: `/zg messages delivery denied chat`.
- `delivery recommended`, `delivery all-chat -y` y `delivery reset -y` aplican las acciones en bloque; `reset` solo quita las elecciones de mensajes sueltos.
- `delivery throttle <ms>` y `delivery title <fade_in|stay|fade_out> <ticks>` ajustan el límite de repetición y los tiempos del título.

### `/zg worlds`

- `/zg worlds` abre Panel de administración > Mundos; la consola recibe el estado del módulo y la lista de perfiles.
- `enable`, `disable` y `reload` actúan sobre todo el módulo.
- `create <perfil> [mundo]`, `rename <perfil> <nuevo>`, `delete <perfil> -y` e `info <perfil|mundo>` gestionan los perfiles.
- `set <perfil> <clave> <valor>` cambia una regla; las claves están en la [página de Mundos](modules/worlds.md). Escribe `-` para vaciar un texto, un número o una opción.
- `<mundo> profile <perfil|none>` asigna un perfil; `<mundo> flag <clave> <valor>` cambia una regla del perfil de ese mundo. Ejemplo: `/zg worlds world_nether flag pvp false`.

### `/zg log`

- `/zg log` o `menu` abre el diálogo de registro para jugadores.
- `inspect [on|off]` - activa o desactiva el inspector; haz clic en un bloque para ver su historial (solo jugadores).
- `lookup <filtros>` - busca en el registro. Filtros: `u:<jugador>` o `u:#<origen>`, `t:<tiempo>` (`30s`, `10m`, `2h`, `3d`, `1w`), `r:<radio>` a tu alrededor, `a:<acción>`, `p:<página>`.
- `rollback <filtros>` - deshace los cambios de bloques y movimientos de contenedores que coinciden, del más reciente al más antiguo.
- `restore <filtros>` - vuelve a aplicar cambios deshechos.
- Añade `#preview` a `rollback` o `restore` para ver el resultado como bloques falsos que solo ves tú, y después usa `apply` o `cancel`.
- `purge t:<tiempo>` - borra las entradas más antiguas que ese tiempo (`zguard.admin.t3`).
- Acciones: `break`, `place`, `container-add`, `container-remove`, `chat`, `command`, `kill`, `sign`. Los comandos de `track.command_redact` se guardan como `<redacted>`.
- Con el módulo apagado cada subcomando responde que el registro está desactivado.

### `/zg antixray`

- `menu` - abre el diálogo anti-xray con el informe actual.
- `reports` - lista los jugadores con mayor proporción de vetas de mineral frente a piedra en la ventana actual.
- `check <player>` - muestra las vetas, la piedra minada y la puntuación de un jugador.
- `reset <player>` - borra las estadísticas de ese jugador.

### `/zg data`

- `/zg data delete <jugador|uuid>` explica qué se va a borrar; añade `-y` para hacerlo. Funciona también con jugadores desconectados. Menú: Panel de administración > Privacidad y datos de jugadores > Borrar datos de jugador (rojo, al final, con confirmación). `view`, `export`, `network` y `purge` se describen en [Datos de jugadores y privacidad](privacy.md).
- Se borra: las parcelas y piedras de protección cuyo único dueño es el jugador (con sus subparcelas), su propiedad y confianza en el resto de regiones, sus bloques y nombre de parcela, las acciones registradas (por UUID o nombre), sus tumbas con los objetos, sus estadísticas anti-xray, las transferencias de bloqueos en cola y sus interruptores PvP (los guardados, solo si está conectado).
- No se borra: los bloqueos de BlockProt Reloaded (usa BlockProt Reloaded), los archivos de jugador y registros del propio servidor, las carpetas `logs/` y `backups/` de Guard (caducan según `logs.keep_days`, `privacy.audit_days` y `backups.keep`) ni el nombre del jugador dentro del chat o los comandos registrados de otros.
- Cada borrado queda anotado en `logs/data-deletions.log` con la fecha, quién lo ejecutó y el UUID.
- Si el nombre no se conoce, usa el UUID.

### `/zg debug`

- `/zg debug` - ejecuta todos los grupos de diagnóstico.
- `/zg debug <group>` - ejecuta un solo grupo.
- `/zg debug run [group]` - ejecuta todos los grupos, o un solo grupo.

Las comprobaciones de menús usan un jugador simulado, así que el resultado es el mismo con o sin jugadores conectados.

La suite de diagnósticos cubre el núcleo, el entorno, la configuración, la localización, el
almacenamiento, la persistencia, los listeners, los comandos y permisos, la interfaz de
usuario, las utilidades, la simulación de jugadores y un grupo por cada subsistema de
funciones.

## Respuestas que puedes ver

Un comando que no puedes usar responde `[ZG] Sin permiso. Pide acceso a un admin o usa /zg help.` Las denegaciones y las esperas (como la del cambio de PvP) aparecen en la **barra de acción**, encima de la barra de objetos. Para pasarlas al chat: `/zg messages delivery denied chat` y `/zg messages delivery cooldown chat`.

## Permisos

| Nodo | Por defecto | Hereda |
|---|---|---|
| `zguard.user` | todos | - |
| `zguard.admin.t1` | operadores | `zguard.user` |
| `zguard.admin.t2` | operadores | `zguard.admin.t1` |
| `zguard.admin.t3` | operadores | `zguard.admin.t2` |
| `zguard.admin.owner` | operadores | `zguard.admin.t3` |
| `zguard.admin.custom` | nadie | `zguard.user` |
| `zguard.bypass` | operadores | `zguard.user` |

Los niveles de administración heredan hacia abajo: el nivel 2 incluye el nivel 1, el nivel 3
incluye el nivel 2 y el nivel de propietario incluye el nivel 3. `zguard.bypass` omite las
comprobaciones de protección de regiones, las comprobaciones de propiedad de las piedras de
protección y las comprobaciones de construcción/interacción expuestas a otros plugins.
