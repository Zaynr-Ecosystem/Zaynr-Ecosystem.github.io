---
title: Blacklist
zp_module: blacklist
zp_plugin: guard
zp_group: "World & Safety"
zp_enabled: "true"
zp_file: modules/world/blacklist/config.yml
zp_where: "/zg config blacklist"
---

# Blacklist

## What it does

<div class="zp-quick" markdown="1">

Forbid specific blocks and items so that players without the bypass permission cannot place or use them.

Restricted blocks and items (`enabled: false` by default). Players without the bypass permission cannot place a block, or right-click with an item, whose material is in `denied_blocks`; staff can be notified.

</div>

## Permissions

`zguard.admin.t1` (or `zguard.admin` when `admin_tiers.enabled: false`)

## Commands

`/zg blacklist [list|add <material>|remove <material>|menu]`

## Menus and dialogs

Blacklist configuration Paper Dialog (`/zg blacklist`).

## Options

Every option is changed in game with `/zg config blacklist` (the module's configuration dialog) or by editing `modules/world/blacklist/config.yml` and running `/zg reload`. `/zg config search <text>` finds an option by name.

| Key | Type | Default | Description |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch; requires a restart |
| `notify_admins` | `boolean` | `true` | Notify admins on blocked item/block actions |
| `denied_blocks` | `list` | `[]` | List of restricted material names |

## Where data is kept

`modules/world/blacklist/config.yml`

## Limits and verification

Starts disabled (`enabled: false`) with an empty `denied_blocks: []` list; while it is off the command and the dialog say the module is unavailable. A denied placement or use is cancelled and the player is told which material is blocked; `notify_admins` also alerts online staff with the player, material and location.

## See also

- Group: **World & Safety** ([worlds](worlds.md), [antixray](antixray.md))
- [Config reference](../../reference/guard.md)
