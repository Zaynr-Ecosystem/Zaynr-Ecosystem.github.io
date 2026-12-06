---
title: Warps
zp_module: warps
zp_plugin: nexus
zp_group: "Travel & Economy"
zp_enabled: "true"
zp_file: modules/travel/warps/config.yml
zp_where: "/zn config warps"
---

# Warps

## What it does

<div class="zp-quick" markdown="1">

Create server-wide destinations players can teleport to, optionally behind a permission.

Server-wide warp destinations with warmup delay (cancel on move/damage), warp info/rename, and optional per-warp permission gating.

</div>

## Permissions

`zn.warps.use` (everyone, or `zn.warps.<warp>` when `per-warp-permission: true`), `zn.warps.admin` (operators)

## Commands

`/zn warps [menu|list|set <name>|del <name>|tp <name>|info <name>|rename <old> <new>]`

## Menus and dialogs

Warps navigator Paper Dialog (`/zn warps`), Floodgate form, and the client mod `K` -> Travel tab.

<figure class="zp-shot" markdown="1">

![List of server warps](../../assets/images/shots/en/warps-list.png)

<figcaption>List of server warps</figcaption>

</figure>

## Options

Every option is changed in game with `/zn config warps` (the module's configuration dialog) or by editing `modules/travel/warps/config.yml` and running `/zn reload`. `/zn config search <text>` finds an option by name.

| Key | Type | Default | Description |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch; applies at once |
| `warmup-seconds` | `integer` | `3` | Teleportation warmup delay |
| `cancel-on-move` | `boolean` | `true` | Cancel teleportation if player moves |
| `cancel-on-damage` | `boolean` | `true` | Cancel teleportation if player takes damage |
| `per-warp-permission` | `boolean` | `false` | Require `zn.warps.<warp>` rather than global `zn.warps.use` |
| `holograms.enabled` | `boolean` | `false` | Shows holograms at warps and spawns |
| `holograms.warps` | `boolean` | `true` | Hologram above each warp |
| `holograms.spawn` | `boolean` | `true` | Hologram above each world spawn |
| `holograms.height` | `number` | `2.2` | Hologram height in blocks above the point |

## Where data is kept

`modules/travel/warps/config.yml`, `data/travel/warps/warps.yml`

## Limits and verification

Warp creation (`set`) requires a player sender with coordinates.

## See also

- Group: **Travel & Economy** ([homes](homes.md), [toolkit](toolkit.md), [economy](economy.md), [trades](trades.md))
- [Config reference](../../reference/nexus.md)
