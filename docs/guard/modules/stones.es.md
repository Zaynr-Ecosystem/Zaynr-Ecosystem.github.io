---
title: Stones (Piedras de Protección)
zp_module: stones
zp_plugin: guard
zp_group: "Terreno y protección"
zp_enabled: "true"
zp_file: modules/land/stones/config.yml
zp_where: "/zg config stones"
---

# Stones (Piedras de Protección)

## Qué hace

<div class="zp-quick" markdown="1">

Permite que los jugadores protejan un área con solo colocar una piedra especial, con un límite por jugador.

Crea automáticamente una región de prioridad 10 (`radius_x/y/z: 10`) al colocar el bloque configurado (`COAL_ORE`), respetando el máximo por jugador (`max_per_player: 5`).

</div>

## Permisos

`zguard.user` (everyone), `zguard.bypass` (can break/override other players' stones)

## Comandos

`/zg stone [info|list|menu]`

## Menús y diálogos

Diálogo Paper de piedras de protección (`/zg stone menu`), formulario Floodgate y pestaña Protección del mod de cliente.

<figure class="zp-shot" markdown="1">

![Diálogo de piedras de protección](../../assets/images/shots/es/g-stones.png)

<figcaption>Diálogo de piedras de protección</figcaption>

</figure>

## Opciones

Todas las opciones se cambian en el juego con `/zg config stones` (diálogo de configuración del módulo) o editando `modules/land/stones/config.yml` y ejecutando `/zg reload`. `/zg config search <texto>` encuentra una opción por nombre.

| Clave | Tipo | Por defecto | Descripción |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del módulo; requiere reinicio |
| `config_version` | `integer` | `2` | Versión interna del archivo; no se debe cambiar |
| `require_tag` | `boolean` | `true` | Solo los objetos de piedra etiquetados crean una zona |
| `drop_on_break` | `boolean` | `true` | Romper una piedra devuelve su objeto |
| `max_per_player` | `integer` | `5` | Piedras por jugador |
| `tiers.small.material` | `string` | `COAL_ORE` | Bloque que se coloca como piedra de este tipo |
| `tiers.small.radius` | `list` | `[10, 10, 10]` | Radio de la zona protegida en bloques (X, Y, Z) |
| `tiers.small.name` | `string` | `""` | Nombre del objeto piedra; vacío usa el nombre del idioma |
| `tiers.small.lore` | `list` | `[]` | Descripción del objeto piedra |
| `tiers.small.glow` | `boolean` | `true` | Hace brillar el objeto piedra |
| `tiers.small.price` | `integer` | `0` | Precio de la piedra en la economía del servidor; 0 gratis |
| `tiers.medium.material` | `string` | `IRON_ORE` | Bloque que se coloca como piedra de este tipo |
| `tiers.medium.radius` | `list` | `[20, 20, 20]` | Radio de la zona protegida en bloques (X, Y, Z) |
| `tiers.medium.name` | `string` | `""` | Nombre del objeto piedra; vacío usa el nombre del idioma |
| `tiers.medium.lore` | `list` | `[]` | Descripción del objeto piedra |
| `tiers.medium.glow` | `boolean` | `true` | Hace brillar el objeto piedra |
| `tiers.medium.price` | `integer` | `0` | Precio de la piedra en la economía del servidor; 0 gratis |
| `tiers.large.material` | `string` | `DIAMOND_ORE` | Bloque que se coloca como piedra de este tipo |
| `tiers.large.radius` | `list` | `[40, 40, 40]` | Radio de la zona protegida en bloques (X, Y, Z) |
| `tiers.large.name` | `string` | `""` | Nombre del objeto piedra; vacío usa el nombre del idioma |
| `tiers.large.lore` | `list` | `[]` | Descripción del objeto piedra |
| `tiers.large.glow` | `boolean` | `true` | Hace brillar el objeto piedra |
| `tiers.large.price` | `integer` | `0` | Precio de la piedra en la economía del servidor; 0 gratis |

## Dónde se guardan los datos

`modules/land/stones/config.yml`, stored in `guard.db`

## Límites y verificación

No puede superponerse a otra región protegida existente.

## Ver también

- Grupo: **Terreno y protección** ([regions](regions.md), [claims](claims.md), [graves](graves.md))
- [Referencia de configuración](../../reference/guard.md)
