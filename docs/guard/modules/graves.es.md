---
title: Graves (Tumbas)
zp_module: graves
zp_plugin: guard
zp_group: "Terreno y protección"
zp_enabled: "true"
zp_file: modules/land/graves/config.yml
zp_where: "/zg config graves"
---

# Graves (Tumbas)

## Qué hace

<div class="zp-quick" markdown="1">

Guarda los objetos de un jugador muerto en una tumba que puede recuperar, con una brújula opcional que la señala.

Crea tumbas al morir conservando inventario y registro en `guard.db`, con entrega opcional de brújula de rastreo (`give_compass`).

</div>

## Permisos

`zguard.user` (everyone)

## Comandos

`/zg graves [list|locate|info|menu]`

## Menús y diálogos

Diálogo Paper de tumbas (`/zg graves`), formulario Floodgate y pestaña Protección del mod de cliente.

<figure class="zp-shot" markdown="1">

![Diálogo de tumbas](../../assets/images/shots/es/g-graves.png)

<figcaption>Diálogo de tumbas</figcaption>

</figure>

## Opciones

Todas las opciones se cambian en el juego con `/zg config graves` (diálogo de configuración del módulo) o editando `modules/land/graves/config.yml` y ejecutando `/zg reload`. `/zg config search <texto>` encuentra una opción por nombre.

| Clave | Tipo | Por defecto | Descripción |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del módulo; requiere reinicio |
| `expiration_minutes` | `integer` | `60` | Minutos antes de que una tumba sin abrir se rompa y suelte objetos y experiencia en el suelo; `0` nunca |
| `retain_xp_percent` | `integer` | `80` | Porcentaje de experiencia conservada |
| `give_compass` | `boolean` | `true` | Entrega brújula que apunta a la tumba |
| `hologram` | `boolean` | `true` | Texto flotante sobre la tumba con el nombre del dueño |
| `block.enabled` | `boolean` | `true` | Pone un bloque de tumba real donde murió el jugador. |
| `block.material` | `string` | `PLAYER_HEAD` | Bloque superior de la tumba. Por defecto, una cabeza de jugador. |
| `block.base` | `string` | `MOSSY_COBBLESTONE` | Bloque bajo la tumba. Déjalo vacío para no poner base. |
| `compass_menu.enabled` | `boolean` | `true` | Agáchate y haz clic derecho con la brújula de tumba para abrir el menú de la tumba. |
| `path.enabled` | `boolean` | `true` | Ofrece un rastro de partículas hasta la tumba en su menú. |
| `path.duration_seconds` | `integer` | `10` | Cuánto tiempo se ve el rastro. Unidad: segundos. |
| `path.particle` | `string` | `END_ROD` | Partícula con la que se dibuja el rastro. |
| `path.length_blocks` | `integer` | `48` | Tramo máximo de rastro dibujado delante del jugador. Unidad: bloques. |
| `teleport.enabled` | `boolean` | `false` | Ofrece teletransportarse a la tumba. Requiere zguard.graves.teleport. |
| `teleport.cost_levels` | `integer` | `0` | Niveles de experiencia que cuesta un teletransporte. |
| `teleport.cooldown_seconds` | `integer` | `300` | Tiempo antes de que el mismo jugador pueda volver a teletransportarse a una tumba. Unidad: segundos. |

## Dónde se guardan los datos

`modules/land/graves/config.yml`, persisted in `guard.db`

## Límites y verificación

El comando `/zg graves` es solo para jugadores; `give_compass` y la regla `keep-inventory` por mundo sí se aplican. `expiration_minutes` hace que una tumba suelte sus objetos y su experiencia al suelo pasado ese tiempo (0 lo desactiva), `retain_xp_percent` fija cuánta experiencia se conserva al morir y `hologram` añade un rótulo flotante con el nombre sobre cada tumba.

## Ver también

- Grupo: **Terreno y protección** ([regions](regions.md), [claims](claims.md), [stones](stones.md))
- [Referencia de configuración](../../reference/guard.md)
