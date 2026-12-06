---
title: Toolkit
zp_module: toolkit
zp_plugin: nexus
zp_group: "Travel & Economy"
zp_enabled: "true"
zp_file: modules/travel/toolkit/config.yml
zp_where: "/zn config toolkit"
---

# Toolkit

## What it does

<div class="zp-quick" markdown="1">

Use everyday server commands for teleporting, healing, flying, time, weather, kits and moderation.

Core survival and moderation command suite covering 6 domains under `/zn`: teleportation (`spawn`, `tpa`, `rtp`, `back`), player (`heal`, `fly`, `speed`, `prank`, `mail`, `nick`), server (`time`, `weather`, `broadcast`), moderation (`kick`, `mute`, `vanish`, `sudo`, `whois`), kits (`kit`, `createkit`), and items.

</div>

## Permissions

`zn.<domain>.<action>` (`teleport`, `player`, `server`, `moderation`, `kit`, `items`), `zn.toolkit.<action>`, `zn.toolkit.mod`, `zn.toolkit.admin`, `zn.admin`

## Commands

`/zn toolkit <action>` and direct `/zn <action>` shortcuts for registered convenience actions (e.g. `/zn spawn`, `/zn prank`). Full list in [Commands](../commands.md).

## Menus and dialogs

Paper Dialog toolkit browser (`/zn toolkit`), interactive Prank level dialog (`/zn prank`), and Floodgate forms.

## Options

Every option is changed in game with `/zn config toolkit` (the module's configuration dialog) or by editing `modules/travel/toolkit/config.yml` and running `/zn reload`. `/zn config search <text>` finds an option by name.

| Key | Type | Default | Description |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch; applies at once |
| `near-radius` | `integer` | `100` | Radius of the "near" player list |
| `burn-ticks` | `integer` | `100` | Burn duration applied by the burn action |
| `tpa-timeout-seconds` | `integer` | `120` | Teleport request timeout |
| `teleport.warmup-seconds` | `integer` | `3` | Warmup delay in seconds before spawn, back, and random teleports (`zn.toolkit.bypass.warmup` skips it) |
| `teleport.cancel-on-move` | `boolean` | `true` | Cancel pending toolkit teleport warmup when the player moves blocks |
| `teleport.cancel-on-damage` | `boolean` | `true` | Cancel pending toolkit teleport warmup when the player takes damage |
| `teleport.safe-landing` | `boolean` | `true` | On: before a home, warp, /back or spawn teleport the place is checked and moved to the closest safe spot, or the teleport is refused. Off: players land exactly where it was saved |
| `teleport.safe-landing-radius` | `integer` | `3` | How far around the saved place a safe spot is searched, in blocks. 0 checks only the exact place; the maximum is 8 |
| `spawn.on-first-join` | `boolean` | `false` | Teleport players to the saved spawn on their first join |
| `spawn.on-death` | `boolean` | `false` | Set player respawn location to the saved spawn on death |
| `back.save-on-death` | `boolean` | `true` | Save the death location for `/zn back` |
| `back.cooldown-seconds` | `integer` | `10` | Cooldown in seconds between `/zn back` uses (`zn.toolkit.bypass.cooldown` skips it) |
| `back.open-to-all` | `boolean` | `true` | `true`: every player can use `/zn back`; `false`: only operators (permission `zn.teleport.back`). A change applies on reload |
| `rtp.rtp-min` | `integer` | `-1000` | Minimum coordinate in blocks for `/zn rtp`; updated and persisted with `/zn settpr` |
| `rtp.rtp-max` | `integer` | `1000` | Maximum coordinate in blocks for `/zn rtp`; updated and persisted with `/zn settpr` |
| `rtp.cooldown-seconds` | `integer` | `60` | Cooldown in seconds between `/zn rtp` uses (`zn.toolkit.bypass.cooldown` skips it) |
| `afk.auto-minutes` | `integer` | `5` | Idle minutes before a player is marked AFK; 0 turns it off |
| `afk.broadcast` | `boolean` | `false` | Tells everyone when a player goes AFK or returns |
| `nick.max-length` | `integer` | `16` | Maximum characters of a nickname |
| `mail.notify-on-join` | `boolean` | `true` | Notifies on join about unread mail |

## Where data is kept

`modules/travel/toolkit/config.yml`, `data/travel/toolkit/{spawn,mail,lastseen,nicknames}.yml` (plus shared YAML helpers)

## Limits and verification

All actions run via `/zn toolkit <action>` (and supported direct `/zn <action>` routes). Ban/suspend actions inside toolkit require the `ban` module to be enabled; retired names such as `/zn toolkit tpoffline` answer with a notice that names the command that replaces them (`/zn toolkit tp`), while `/zn toolkit rtoggle` locks `/zn toolkit reply` targets.

## See also

- Group: **Travel & Economy** ([homes](homes.md), [warps](warps.md), [economy](economy.md), [trades](trades.md))
- [Config reference](../../reference/nexus.md)
