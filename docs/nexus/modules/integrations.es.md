---
title: Integrations (Integraciones)
zp_module: integrations
zp_plugin: nexus
zp_group: "Administración y herramientas"
zp_enabled: "true"
zp_file: modules/admin/integrations/config.yml
zp_where: "/zn config integrations"
---

# Integrations (Integraciones)

## Qué hace

<div class="zp-quick" markdown="1">

Mira qué plugins compañeros encontró Nexus en el servidor y consulta sus datos de un jugador.

Detección al arranque y herramientas de consulta para LuckPerms, PlaceholderAPI, Geyser-Spigot, Floodgate, BlockProt Reloaded, Zelly's Guard y Multiverse-Core.

</div>

## Permisos

`zn.admin.integrations` (operators)

## Comandos

`/zn integrations [menu|perms <player>|bedrock <player>]`

## Menús y diálogos

Diálogo Paper de estado de integraciones (`/zn integrations`).

<figure class="zp-shot" markdown="1">

![Diálogo de integraciones con los plugins detectados](../../assets/images/shots/es/integrations.png)

<figcaption>Diálogo de integraciones con los plugins detectados</figcaption>

</figure>

## Opciones

Todas las opciones se cambian en el juego con `/zn config integrations` (diálogo de configuración del módulo) o editando `modules/admin/integrations/config.yml` y ejecutando `/zn reload`. `/zn config search <texto>` encuentra una opción por nombre.

| Clave | Tipo | Por defecto | Descripción |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del módulo; se aplica al momento |
| `discordsrv.enabled` | `boolean` | `false` | Envía avisos del servidor a Discord a través de DiscordSRV |
| `discordsrv.channel` | `string` | `global` | Canal de juego de DiscordSRV cuyo canal de Discord recibe los avisos |
| `discordsrv.events.bans` | `boolean` | `true` | Envía los baneos a Discord |
| `discordsrv.events.kicks` | `boolean` | `true` | Envía las expulsiones a Discord |
| `discordsrv.events.joins` | `boolean` | `true` | Envía las entradas de jugadores a Discord |
| `discordsrv.events.quits` | `boolean` | `false` | Envía las salidas de jugadores a Discord |
| `discordsrv.events.clans` | `boolean` | `true` | Envía los cambios de clanes a Discord |

## Dónde se guardan los datos

`modules/admin/integrations/config.yml`

## Límites y verificación

Inicia desactivado (`enabled: false`). Los subcomandos de `/zn integrations` son solo para jugadores. Nota: la consulta de alias de `Multiverse-Core` está implementada por reflexión y probada con simulaciones, sin verificar frente a un jar real de Multiverse-Core.

## Ver también

- Grupo: **Administración y herramientas** ([inventory](inventory.md), [servercontrol](servercontrol.md), [updater](updater.md), [debug](debug.md))
- [Referencia de configuración](../../reference/nexus.md)
