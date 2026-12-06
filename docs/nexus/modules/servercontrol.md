---
title: ServerControl
zp_module: servercontrol
zp_plugin: nexus
zp_group: "Admin & Tools"
zp_enabled: "true"
zp_file: modules/admin/servercontrol/config.yml
zp_where: "/zn config servercontrol"
---

# ServerControl

## What it does

<div class="zp-quick" markdown="1">

Shut down or restart the server with a countdown, announcements and a custom kick message.

Graceful server shutdown and restart with configurable countdown delays, multi-channel broadcasts (chat, title, action bar, boss bar), custom kick message, and restart script execution.

</div>

## Permissions

`zn.admin.owner` / `zn.servercontrol.admin` (operators)

## Commands

`/zn servercontrol [menu|stop [seconds] [reason]|restart [seconds] [reason]|cancel|status]`

## Menus and dialogs

Paper Dialog server control launcher (`/zn servercontrol`).

<figure class="zp-shot" markdown="1">

![Server control dialog](../../assets/images/shots/en/servercontrol.png)

<figcaption>Server control dialog</figcaption>

</figure>

## Options

Every option is changed in game with `/zn config servercontrol` (the module's configuration dialog) or by editing `modules/admin/servercontrol/config.yml` and running `/zn reload`. `/zn config search <text>` finds an option by name.

| Key | Type | Default | Description |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch; applies at once |
| `default-delay-seconds` | `integer` | `30` | Default countdown delay before stopping or restarting |
| `broadcast.chat` | `boolean` | `true` | Broadcast countdown notifications to public chat |
| `broadcast.title` | `boolean` | `true` | Display title and subtitle countdown alerts |
| `broadcast.actionbar` | `boolean` | `true` | Send action bar ticker alerts |
| `broadcast.bossbar` | `boolean` | `true` | Render countdown progress on a boss bar |
| `broadcast.bossbar-color` | `string` | `red` | Countdown boss bar colour: pink, blue, red, green, yellow, purple or white |
| `restart_eta_seconds` | `integer` | `60` | Seconds shown as `<eta>` on the restart disconnect screen |
| `restart-script` | `string` | `""` | Script started after the server shuts down on `/zn servercontrol restart` (empty = `start.bat` on Windows, `start.sh` elsewhere; if missing, the `spigot.yml` restart script; if none exists, the server just stops) |

## Where data is kept

`modules/admin/servercontrol/config.yml`

## Limits and verification

Starts disabled (`enabled: false`). If `restart-script` (`start.sh`) is missing, `/zn servercontrol restart` falls back to a clean server stop.

## See also

- Group: **Admin & Tools** ([inventory](inventory.md), [integrations](integrations.md), [updater](updater.md), [debug](debug.md))
- [Config reference](../../reference/nexus.md)
