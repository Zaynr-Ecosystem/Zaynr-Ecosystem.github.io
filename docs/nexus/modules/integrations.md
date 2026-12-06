---
title: Integrations
zp_module: integrations
zp_plugin: nexus
zp_group: "Admin & Tools"
zp_enabled: "true"
zp_file: modules/admin/integrations/config.yml
zp_where: "/zn config integrations"
---

# Integrations

## What it does

<div class="zp-quick" markdown="1">

See which companion plugins Nexus found on the server and look up their data for a player.

Optional boot inspection and lookup tools for LuckPerms, PlaceholderAPI, Geyser-Spigot, Floodgate, BlockProt Reloaded, Zelly's Guard, and Multiverse-Core.

</div>

## Permissions

`zn.admin.integrations` (operators)

## Commands

`/zn integrations [menu|perms <player>|bedrock <player>]`

## Menus and dialogs

Integrations status Paper Dialog (`/zn integrations`) with live status checks.

<figure class="zp-shot" markdown="1">

![Integrations dialog listing detected plugins](../../assets/images/shots/en/integrations.png)

<figcaption>Integrations dialog listing detected plugins</figcaption>

</figure>

## Options

Every option is changed in game with `/zn config integrations` (the module's configuration dialog) or by editing `modules/admin/integrations/config.yml` and running `/zn reload`. `/zn config search <text>` finds an option by name.

| Key | Type | Default | Description |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch; applies at once |
| `discordsrv.enabled` | `boolean` | `false` | Relays server notices to Discord through DiscordSRV |
| `discordsrv.channel` | `string` | `global` | DiscordSRV game channel whose Discord channel receives the notices |
| `discordsrv.events.bans` | `boolean` | `true` | Sends bans to Discord |
| `discordsrv.events.kicks` | `boolean` | `true` | Sends kicks to Discord |
| `discordsrv.events.joins` | `boolean` | `true` | Sends player joins to Discord |
| `discordsrv.events.quits` | `boolean` | `false` | Sends player quits to Discord |
| `discordsrv.events.clans` | `boolean` | `true` | Sends clan events to Discord |

## Where data is kept

`modules/admin/integrations/config.yml`

## Limits and verification

Starts disabled (`enabled: false`). All `/zn integrations` subcommands are player-only. Note: `Multiverse-Core` detection and world-alias lookup are implemented with reflection and tested with mocks, not verified against a real Multiverse-Core jar.

## See also

- Group: **Admin & Tools** ([inventory](inventory.md), [servercontrol](servercontrol.md), [updater](updater.md), [debug](debug.md))
- [Config reference](../../reference/nexus.md)
