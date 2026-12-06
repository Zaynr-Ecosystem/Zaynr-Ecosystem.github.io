---
title: ItemEdit (Editor de Ítems)
zp_module: itemedit
zp_plugin: nexus
zp_group: "Objetos y kits"
zp_enabled: "true"
zp_file: modules/items/itemedit/config.yml
zp_where: "/zn config itemedit"
---

# ItemEdit (Editor de Ítems)

## Qué hace

<div class="zp-quick" markdown="1">

Edita el objeto de tu mano: nombre, descripción, encantamientos, atributos y banderas, y guarda objetos para después.

Edita el ítem en mano (nombre, lore, encantamientos, irrompible, atributos, CustomModelData, flags), inspecciona metadatos, importa ítems en Base64 y gestiona ítems guardados y de servidor.

</div>

## Permisos

`zn.itemedit.admin` (operators; legacy `zellysnexus.itemedit` grants it)

## Comandos

`/zn itemedit [menu|rename <name>|lore <add|set|clear>|enchant <ench> <lvl>|unbreakable [bool]|attribute ...|custommodeldata <num>|flags ...|info|import <b64>|storage ...|serveritem ...]`

## Menús y diálogos

Editor interactivo de ítems en Paper Dialog (`/zn itemedit`) y formularios Floodgate.

## Opciones

Todas las opciones se cambian en el juego con `/zn config itemedit` (diálogo de configuración del módulo) o editando `modules/items/itemedit/config.yml` y ejecutando `/zn reload`. `/zn config search <texto>` encuentra una opción por nombre.

| Clave | Tipo | Por defecto | Descripción |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del módulo; se aplica al momento |
| `lore-lines` | `integer` | `8` | Líneas máximas de lore |
| `limits.max-name-length` | `integer` | `64` | Longitud máxima de caracteres aplicada a nombres personalizados de ítems |
| `limits.max-lore-line-length` | `integer` | `128` | Longitud máxima de caracteres aplicada por línea de lore |
| `formatting.allow-color-codes` | `boolean` | `true` | Permite códigos de color clásicos (`&` y sección) en nombres y lore |
| `formatting.allow-minimessage` | `boolean` | `false` | Permite etiquetas MiniMessage en nombres y lore |
| `economy.repair-cost` | `integer` | `0` | Niveles de XP cobrados por `/zn repair` sin `zn.admin` (`0` para gratis) |

## Dónde se guardan los datos

`modules/items/itemedit/config.yml`, `data/items/itemedit/items.yml`

## Límites y verificación

Todos los comandos de ItemEdit son exclusivos de jugadores.

## Ver también

- Grupo: **Objetos y kits** ([kits](kits.md))
- [Referencia de configuración](../../reference/nexus.md)
