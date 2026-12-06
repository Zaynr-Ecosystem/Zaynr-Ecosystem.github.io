---
title: MOTD
zp_module: motd
zp_plugin: nexus
zp_group: "Comunidad y chat"
zp_enabled: "true"
zp_file: modules/community/motd/config.yml
zp_where: "/zn config motd"
---

# MOTD

## Qué hace

<div class="zp-quick" markdown="1">

Define el mensaje de dos líneas y el icono de la lista de servidores, y cambia entre ajustes guardados.

Gestor del mensaje del día (MOTD) de dos líneas con soporte MiniMessage, perfiles predefinidos (`maintenance`, `event`) e icono PNG de 64x64.

</div>

## Permisos

`zn.admin.t3` / `zn.motd.admin` (operators)

## Comandos

`/zn motd [preview|edit|menu|setline <1|2> <text>|preset <name>|icon <filename>|reload]`

## Menús y diálogos

Editor de MOTD en Paper Dialog (`/zn motd edit` / `/zn motd menu`).

<figure class="zp-shot" markdown="1">

![Diálogo para editar el mensaje del día del servidor](../../assets/images/shots/es/motd-edit.png)

<figcaption>Diálogo para editar el mensaje del día del servidor</figcaption>

</figure>

## Opciones

Todas las opciones se cambian en el juego con `/zn config motd` (diálogo de configuración del módulo) o editando `modules/community/motd/config.yml` y ejecutando `/zn reload`. `/zn config search <texto>` encuentra una opción por nombre.

| Clave | Tipo | Por defecto | Descripción |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del módulo; se aplica al momento |
| `line-1` | `string` | `<gold><bold>Zelly's Nexus</bold></gold> <dark_gray>\| <yellow>Survival Server</yellow>` | <yellow>Survival Server</yellow>` |
| `line-2` | `string` | `<gray>Welcome to our server!</gray>` | Línea inferior del MOTD en la lista multijugador |
| `icon-file` | `string` | `server-icon.png` | Icono PNG de 64x64 ubicado en `modules/community/motd/icons/` |
| `presets.maintenance.line-1` | `string` | `<red><bold>Server Maintenance</bold></red>` | Línea 1 del perfil `maintenance` (`presets.maintenance`) |
| `presets.maintenance.line-2` | `string` | `<gray>We are currently updating. Back soon!</gray>` | Línea 2 del perfil `maintenance` |
| `presets.event.line-1` | `string` | `<gold><bold>Special Weekend Event!</bold></gold>` | Línea 1 del perfil `event` (`presets.event`) |
| `presets.event.line-2` | `string` | `<yellow>Double XP active right now! Join in!</yellow>` | Línea 2 del perfil `event` |

## Dónde se guardan los datos

`modules/community/motd/config.yml`, `modules/community/motd/icons/`

## Límites y verificación

Inicia desactivado (`enabled: false`). Los iconos deben ser PNG de 64x64 en `modules/community/motd/icons/`.

## Ver también

- Grupo: **Comunidad y chat** ([chat](chat.md), [join](join.md), [clans](clans.md), [tab](tab.md))
- [Referencia de configuración](../../reference/nexus.md)
