---
title: Claims (Parcelas)
zp_module: claims
zp_plugin: guard
zp_group: "Terreno y protección"
zp_enabled: "true"
zp_file: modules/land/claims/config.yml
zp_where: "/zg config claims"
---

# Claims (Parcelas)

## Qué hace

<div class="zp-quick" markdown="1">

Permite que los jugadores reclamen y protejan terreno con una pala dorada o comandos, y lo compartan con jugadores de confianza.

Reclamo de terrenos con pala dorada o comandos, límites de tamaño mínimo/máximo, expansión vertical completa, resaltado temporal en oro, lista de confianza y flags por parcela.

</div>

## Permisos

`zguard.user` (everyone), `zguard.bypass` (operators)

## Comandos

`/zg claim <wand|create [radius]|abandon|trust <player>|untrust <player>|flag ...|list>`

## Menús y diálogos

Gestionado desde el Centro de Usuario (`/zg user`), pantallas de parcela, formularios Floodgate y pestaña Protección del mod de cliente.

<figure class="zp-shot" markdown="1">

![Selector de parcela cuando el jugador tiene varias](../../assets/images/shots/es/g-claim-selector.png)

<figcaption>Selector de parcela cuando el jugador tiene varias</figcaption>

</figure>

<figure class="zp-shot" markdown="1">

![Diálogo de ajustes de parcela en dos columnas](../../assets/images/shots/es/g-claim-settings.png)

<figcaption>Diálogo de ajustes de parcela en dos columnas</figcaption>

</figure>

<figure class="zp-shot" markdown="1">

![Miembros y acceso de la parcela](../../assets/images/shots/es/g-members.png)

<figcaption>Miembros y acceso de la parcela</figcaption>

</figure>

<figure class="zp-shot" markdown="1">

![Permisos de la parcela agrupados en construcción, daño y visitantes](../../assets/images/shots/es/g-permissions.png)

<figcaption>Permisos de la parcela agrupados en construcción, daño y visitantes</figcaption>

</figure>

## Pantallas de reclamo

- `/zg claim menu` y cada comando de reclamo sin nombre (`members`, `flags`, `locks`, `borders`, `locate`, `rename`, `transfer`, `abandon`) usan el reclamo en el que estás, o el que elegiste con `/zg claim select`. Solo si no hay ninguno de los dos se abre un selector: lista cada reclamo con su nombre, dimensión, coordenadas de la esquina y tamaño, diez por página por defecto (`dialog.page_size`), y marca en el que estás. Indica un nombre o número de reclamo para saltarlo.
- Los ajustes del reclamo se agrupan en dos columnas bajo cabeceras: Resumen (bordes, localizar, cambiar de reclamo), Personas y acceso (miembros, añadir miembro, permisos, cerraduras), Editar y herramientas, luego las opciones de administración, y una Zona de peligro con Abandonar al final, en rojo y con confirmación.
- Los permisos se agrupan en Construir y usar, Daño y combate, y Visitantes y objetos.
- El último botón de cada pantalla es **Volver** cuando se abrió desde otra pantalla (regresa a ella, conservando la página) y **Cerrar** en una pantalla de nivel superior. No hay botón Inicio.
- Los nombres, saludos y despedidas se revisan en busca de correos y teléfonos antes de guardarse (`privacy.pii.mode`: `block`, `mask` u `off`), también si se escriben como comando.

## Opciones

Todas las opciones se cambian en el juego con `/zg config claims` (diálogo de configuración del módulo) o editando `modules/land/claims/config.yml` y ejecutando `/zg reload`. `/zg config search <texto>` encuentra una opción por nombre.

| Clave | Tipo | Por defecto | Descripción |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del módulo; requiere reinicio |
| `tool_material` | `string` | `GOLDEN_SHOVEL` | Material de la pala de reclamo |
| `selection_corner_particle` | `string` | `HAPPY_VILLAGER` | Partícula de selección de esquinas |
| `expiration_days` | `integer` | `0` | Días sin conexión tras los que caduca un claim; 0 nunca |
| `blocks.enabled` | `boolean` | `true` | Limita el tamaño de los claims con bloques de claim |
| `blocks.starting` | `integer` | `150` | Bloques de claim con los que empieza un jugador |
| `blocks.per_hour` | `integer` | `100` | Bloques de claim ganados por hora de juego |
| `blocks.max_accrued` | `integer` | `20000` | Máximo de bloques de claim que se pueden ganar jugando |
| `trust.default_level` | `string` | `BUILD` | Nivel de confianza que se concede si no se indica otro |
| `map_markers.enabled` | `boolean` | `true` | Muestra los claims en los mapas web compatibles |
| `map_markers.label` | `string` | `Claims` | Nombre de la capa de claims en el mapa |
| `map_markers.color` | `string` | `#F2D16B` | Color de los claims en el mapa (#RRGGBB) |
| `wand.remove_after_use` | `boolean` | `true` | Retira la herramienta de claims al confirmar o cancelar la selección |
| `wand.selection_action_bar` | `boolean` | `true` | Muestra el tamaño de la selección sobre la barra de objetos |
| `names.max_length` | `integer` | `32` | Caracteres máximos del nombre de un claim |
| `borders.duration_seconds` | `integer` | `15` | Segundos que se ven los bordes de un claim |
| `borders.below` | `integer` | `5` | Bloques que baja el borde desde el jugador |
| `borders.above` | `integer` | `10` | Bloques que sube el borde desde el jugador |
| `borders.particle` | `string` | `END_ROD` | Partícula con la que se dibuja el borde |
| `borders.step` | `integer` | `2` | Separación en bloques entre partículas del borde |
| `borders.refresh_ticks` | `integer` | `10` | Ticks entre redibujados del borde (20 = 1 s) |
| `locate.duration_seconds` | `integer` | `20` | Segundos que dura la señal para localizar un claim |
| `locate.particle` | `string` | `END_ROD` | Partícula de la señal de localización |
| `locate.step` | `integer` | `2` | Separación en bloques entre partículas de la señal |
| `locate.refresh_ticks` | `integer` | `10` | Ticks entre redibujados de la señal (20 = 1 s) |
| `locate.corners` | `boolean` | `false` | Marca también las esquinas del claim al localizarlo |
| `greetings.enabled` | `boolean` | `true` | Permite mensajes de bienvenida y despedida en los claims |
| `greetings.max_length` | `integer` | `64` | Caracteres máximos de un saludo |
| `greetings.allow_colors` | `boolean` | `true` | Permite colores en los saludos |
| `greetings.cooldown_seconds` | `integer` | `3` | Segundos entre dos saludos al mismo jugador |
| `protected_blocks.use_blockprot_lockables` | `boolean` | `true` | Los visitantes no pueden colocar ni bloquear nada que BlockProt Reloaded pueda bloquear |
| `protected_blocks.use_blockprot_entities` | `boolean` | `true` | Los visitantes no pueden colocar soportes de armadura ni marcos que BlockProt Reloaded pueda proteger |
| `protected_blocks.materials` | `list` | `[SPAWNER, BEACON, CONDUIT, RESPAWN_ANCHOR, ENDER_CHEST]` | Materiales protegidos extra, de cualquier plugin |
| `protected_blocks.groups` | `list` | `[shulker_boxes, containers]` | Grupos de bloques; `containers` es todo bloque con inventario |
| `protected_blocks.plugin_hooks` | `boolean` | `true` | Permite que otros plugins nieguen el bloque de un visitante con `GuardProtectedBlockEvent` |
| `protected_blocks.notice_cooldown_seconds` | `integer` | `3` | Segundos entre dos avisos de denegación |
| `block_locks.enabled` | `boolean` | `true` | Los candados siguen la confianza de la parcela y su menú los lista |
| `block_locks.bind_member_locks` | `boolean` | `false` | Un candado de un miembro con `build` o más pertenece al dueño |
| `block_locks.on_abandon` | `string` | `keep` | `keep` conserva o `unlock` quita los candados del dueño al abandonar, caducar o borrar la parcela |
| `block_locks.count_cache_seconds` | `integer` | `30` | Segundos que se reutiliza el contador de candados |
| `block_locks.locks_per_page` | `integer` | `8` | Filas por página del menú de candados |
| `block_locks.queue_unloaded` | `boolean` | `true` | Los cambios en zonas sin cargar esperan y se aplican al cargar |
| `default_protection.build` | `boolean` | `true` | Impide a los visitantes poner y romper bloques en reclamos sin ajuste propio. Los miembros siguen su nivel de confianza. |
| `default_protection.protected_blocks` | `boolean` | `true` | Los visitantes no colocan ni bloquean bloques protegidos hasta que el dueño cambie el flag |
| `default_protection.interact` | `boolean` | `true` | Impide a los visitantes usar puertas, botones y palancas. |
| `default_protection.use` | `boolean` | `true` | Impide a los visitantes usar bloques que no son contenedores. |
| `default_protection.chest_access` | `boolean` | `true` | Impide a los visitantes abrir cofres, barriles y otros contenedores. |
| `default_protection.pvp` | `boolean` | `true` | Los jugadores no pueden herirse dentro de los reclamos. |
| `default_protection.explosions` | `boolean` | `true` | La TNT, los creepers y otras explosiones no rompen bloques ni hieren a nadie dentro de los reclamos. |
| `default_protection.fire` | `boolean` | `true` | El fuego no se propaga ni quema bloques dentro de los reclamos. Los miembros pueden encender fuego. |
| `default_protection.mob_griefing` | `boolean` | `true` | Endermen, devastadores, withers y otros mobs hostiles no pueden cambiar bloques dentro de los reclamos. |
| `default_protection.mob_spawning` | `boolean` | `false` | Los mobs hostiles no aparecen de forma natural dentro de los reclamos. |
| `default_protection.entry` | `boolean` | `false` | Los visitantes no pueden entrar en los reclamos. |
| `default_protection.item_drop` | `boolean` | `false` | Los visitantes no pueden soltar objetos dentro de los reclamos. |
| `default_protection.item_pickup` | `boolean` | `false` | Los visitantes no pueden recoger objetos dentro de los reclamos. |

## Dónde se guardan los datos

`modules/land/claims/config.yml`, regions stored in `guard.db`

## Límites y verificación

Comando solo para jugadores; las esquinas deben estar en el mismo mundo sin solaparse. También respeta los límites por mundo en `modules/world/worlds/config.yml`. Las esquinas se marcan con un bloque de oro temporal más una ráfaga de la partícula fijada en `selection_corner_particle`.

## Ver también

- Grupo: **Terreno y protección** ([regions](regions.md), [stones](stones.md), [graves](graves.md))
- [Referencia de configuración](../../reference/guard.md)
