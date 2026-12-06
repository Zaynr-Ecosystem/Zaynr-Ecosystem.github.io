---
title: MOTD
zp_module: motd
zp_plugin: nexus
zp_group: "Community & Chat"
zp_enabled: "true"
zp_file: modules/community/motd/config.yml
zp_where: "/zn config motd"
---

# MOTD

## What it does

<div class="zp-quick" markdown="1">

Set the two-line message and the icon shown in the server list, and switch between saved presets.

Two-line MiniMessage/legacy server list MOTD manager with named presets (`maintenance`, `event`) and 64x64 PNG server icon selection.

</div>

## Permissions

`zn.admin.t3` / `zn.motd.admin` (operators)

## Commands

`/zn motd [preview|edit|menu|setline <1|2> <text>|preset <name>|icon <filename>|reload]`

## Menus and dialogs

Paper Dialog MOTD editor (`/zn motd edit` / `/zn motd menu`).

<figure class="zp-shot" markdown="1">

![Dialog to edit the server message of the day](../../assets/images/shots/en/motd-edit.png)

<figcaption>Dialog to edit the server message of the day</figcaption>

</figure>

## Options

Every option is changed in game with `/zn config motd` (the module's configuration dialog) or by editing `modules/community/motd/config.yml` and running `/zn reload`. `/zn config search <text>` finds an option by name.

| Key | Type | Default | Description |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch; applies at once |
| `line-1` | `string` | `<gold><bold>Zelly's Nexus</bold></gold> <dark_gray>\| <yellow>Survival Server</yellow>` | <yellow>Survival Server</yellow>` |
| `line-2` | `string` | `<gray>Welcome to our server!</gray>` | Bottom line of the multiplayer server list MOTD |
| `icon-file` | `string` | `server-icon.png` | 64x64 PNG server icon located in `modules/community/motd/icons/` |
| `presets.maintenance.line-1` | `string` | `<red><bold>Server Maintenance</bold></red>` | Line 1 for the `maintenance` preset (`presets.maintenance`) |
| `presets.maintenance.line-2` | `string` | `<gray>We are currently updating. Back soon!</gray>` | Line 2 for the `maintenance` preset |
| `presets.event.line-1` | `string` | `<gold><bold>Special Weekend Event!</bold></gold>` | Line 1 for the `event` preset (`presets.event`) |
| `presets.event.line-2` | `string` | `<yellow>Double XP active right now! Join in!</yellow>` | Line 2 for the `event` preset |

## Where data is kept

`modules/community/motd/config.yml`, `modules/community/motd/icons/`

## Limits and verification

Starts disabled (`enabled: false`). Icons must be 64x64 PNG files placed in `modules/community/motd/icons/`.

## See also

- Group: **Community & Chat** ([chat](chat.md), [join](join.md), [clans](clans.md), [tab](tab.md))
- [Config reference](../../reference/nexus.md)
