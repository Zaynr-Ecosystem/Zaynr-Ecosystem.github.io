---
title: Regions
zp_module: regions
zp_plugin: guard
zp_group: "Land & Protection"
zp_enabled: "true"
zp_file: modules/land/regions/config.yml
zp_where: "/zg config regions"
---

# Regions

## What it does

<div class="zp-quick" markdown="1">

Define areas with their own rules (build, interact, PvP, lock) and priorities between overlapping areas.

Core region engine managing cuboids, priorities, and flags (`build`, `interact`, `pvp`, `lock`).

</div>

## Permissions

`zguard.user` (everyone for `here`, `info`, `list`), `zguard.admin.t2` (for `create`, `delete`, `flag`), `zguard.bypass`

## Commands

`/zg region <here|info [region]|list|create <name> <radius>|delete <name>|flag ...>`

## Menus and dialogs

Region inspector Paper Dialog, settings screen (`/zg settings`), and Floodgate forms.

## Options

Every option is changed in game with `/zg config regions` (the module's configuration dialog) or by editing `modules/land/regions/config.yml` and running `/zg reload`. `/zg config search <text>` finds an option by name.

| Key | Type | Default | Description |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch; requires a restart |
| `max_per_player` | `integer` | `3` | Maximum regions or claims per player |
| `min_size` | `integer` | `4` | Minimum claim size in X and Z |
| `max_size` | `integer` | `500` | Maximum claim size in X and Z |
| `default_auto_expand_vertical` | `boolean` | `true` | Expand claims from bedrock to sky |
| `entry_titles` | `boolean` | `false` | Titles on region enter and leave |
| `visualizer_duration_seconds` | `integer` | `15` | Boundary particle duration |
| `visualizer_particle` | `string` | `FLAME` | Boundary particle type |

## Where data is kept

`modules/land/regions/config.yml`, persisted in `guard.db`

## Limits and verification

Creating regions requires a player location; console can inspect with `info`/`list` and `delete` regions. `default_auto_expand_vertical` makes new regions span the full world height, `entry_titles` shows a title when a player enters one, and `visualizer_duration_seconds` and `visualizer_particle` set how long and with which particle `/zg region show` draws its borders.

## See also

- Group: **Land & Protection** ([claims](claims.md), [stones](stones.md), [graves](graves.md))
- [Config reference](../../reference/guard.md)
