---
title: Worlds
zp_module: worlds
zp_plugin: guard
zp_group: "World & Safety"
zp_enabled: "true"
zp_file: modules/world/worlds/config.yml
zp_where: "/zg config worlds"
---

# Worlds

## What it does

<div class="zp-quick" markdown="1">

Set the rules of each world: difficulty, PvP, keep-inventory, respawn, border and limits.

Manages per-world rules and profiles (`pvp` on `world_pvp` and `peaceful` on `world_peaceful` by default) including difficulty, PvP, pranks permission, keep-inventory, respawn target, world border, claim/lock limits, item transfer rules, and linked Nexus chat/tab/death profile IDs.

</div>

## Permissions

`zguard.admin` / `zguard.admin.owner`

## Commands

Edited in `modules/world/worlds/config.yml`, reloaded via `/zg reload`, and exposed inside `/zg config`.

## Menus and dialogs

Admin config viewer (`/zg config`) for world settings.

## Options

Every option is changed in game with `/zg config worlds` (the module's configuration dialog) or by editing `modules/world/worlds/config.yml` and running `/zg reload`. `/zg config search <text>` finds an option by name.

| Key | Type | Default | Description |
|---|---|---|---|
| `config-version` | `integer` | `2` | World profile schema version |
| `enabled` | `boolean` | `true` | Master toggle for world profile service |
| `worlds.pvp.enabled` | `boolean` | `true` | Whether the profile applies |
| `worlds.pvp.world` | `string` | `world_pvp` | World the profile applies to |
| `worlds.pvp.alias` | `string` | `PvP` | Display name, used by Zelly's Nexus |
| `worlds.pvp.pvp` | `boolean` | `true` | PvP between players (PvP module) |
| `worlds.pvp.claims.enabled` | `boolean` | `true` | Claims can be created |
| `worlds.pvp.claims.max-claims` | `integer` | `4` | Claims per player; `0` no limit |
| `worlds.pvp.claims.max-size` | `integer` | `64` | Largest claim side in blocks; `0` no limit |
| `worlds.pvp.keep-inventory` | `boolean` | `false` | Keep items and experience on death (Graves module) |
| `worlds.pvp.allow-pranks` | `boolean` | `true` | Pranks allowed (Guard and Zelly's Nexus) |
| `worlds.pvp.explosions` | `boolean` | `true` | `false`: explosions destroy no blocks, paintings or item frames |
| `worlds.pvp.mob-spawning` | `boolean` | `true` | `false`: no natural mob spawning |
| `worlds.pvp.difficulty` | `string` | `""` | `PEACEFUL`, `EASY`, `NORMAL`, `HARD`; empty leaves the world as it is |
| `worlds.pvp.game-mode` | `string` | `""` | Mode set on entering, except with `zguard.bypass`; empty changes nothing |
| `worlds.pvp.respawn-world` | `string` | `""` | World where players who die here respawn (bed and anchor win) |
| `worlds.pvp.spawn.x` | `string` | `""` | Respawn point X; needs X, Y and Z |
| `worlds.pvp.spawn.y` | `string` | `""` | Respawn point Y |
| `worlds.pvp.spawn.z` | `string` | `""` | Respawn point Z |
| `worlds.pvp.spawn.yaw` | `integer` | `0` | Direction faced, degrees |
| `worlds.pvp.spawn.pitch` | `integer` | `0` | Look angle, degrees |
| `worlds.pvp.border.size` | `string` | `""` | World border width in blocks; empty leaves the border |
| `worlds.pvp.border.center-x` | `integer` | `0` | Border centre X |
| `worlds.pvp.border.center-z` | `integer` | `0` | Border centre Z |
| `worlds.pvp.blockprot-reloaded.enabled` | `boolean` | `true` | Players may lock blocks (BlockProt Reloaded) |
| `worlds.pvp.blockprot-reloaded.max-locks` | `integer` | `0` | Block locks per player in this world; `0` no limit |
| `worlds.peaceful.enabled` | `boolean` | `true` | Whether the profile applies |
| `worlds.peaceful.world` | `string` | `world_peaceful` | World the profile applies to |
| `worlds.peaceful.alias` | `string` | `Peaceful` | Display name, used by Zelly's Nexus |
| `worlds.peaceful.pvp` | `boolean` | `false` | PvP between players (PvP module) |
| `worlds.peaceful.claims.enabled` | `boolean` | `true` | Claims can be created |
| `worlds.peaceful.claims.max-claims` | `integer` | `8` | Claims per player; `0` no limit |
| `worlds.peaceful.claims.max-size` | `integer` | `64` | Largest claim side in blocks; `0` no limit |
| `worlds.peaceful.keep-inventory` | `boolean` | `true` | Keep items and experience on death (Graves module) |
| `worlds.peaceful.allow-pranks` | `boolean` | `false` | Pranks allowed (Guard and Zelly's Nexus) |
| `worlds.peaceful.explosions` | `boolean` | `true` | `false`: explosions destroy no blocks, paintings or item frames |
| `worlds.peaceful.mob-spawning` | `boolean` | `true` | `false`: no natural mob spawning |
| `worlds.peaceful.difficulty` | `string` | `""` | `PEACEFUL`, `EASY`, `NORMAL`, `HARD`; empty leaves the world as it is |
| `worlds.peaceful.game-mode` | `string` | `""` | Mode set on entering, except with `zguard.bypass`; empty changes nothing |
| `worlds.peaceful.respawn-world` | `string` | `""` | World where players who die here respawn (bed and anchor win) |
| `worlds.peaceful.spawn.x` | `string` | `""` | Respawn point X; needs X, Y and Z |
| `worlds.peaceful.spawn.y` | `string` | `""` | Respawn point Y |
| `worlds.peaceful.spawn.z` | `string` | `""` | Respawn point Z |
| `worlds.peaceful.spawn.yaw` | `integer` | `0` | Direction faced, degrees |
| `worlds.peaceful.spawn.pitch` | `integer` | `0` | Look angle, degrees |
| `worlds.peaceful.border.size` | `string` | `""` | World border width in blocks; empty leaves the border |
| `worlds.peaceful.border.center-x` | `integer` | `0` | Border centre X |
| `worlds.peaceful.border.center-z` | `integer` | `0` | Border centre Z |
| `worlds.peaceful.blockprot-reloaded.enabled` | `boolean` | `true` | Players may lock blocks (BlockProt Reloaded) |
| `worlds.peaceful.blockprot-reloaded.max-locks` | `integer` | `0` | Block locks per player in this world; `0` no limit |

## Where data is kept

`modules/world/worlds/config.yml`

## Limits and verification

`WorldProfileService` exposes world rules and Nexus profile links; optional Multiverse-Core world alias lookup in Nexus uses reflection with mock unit tests and is **not verified against a real Multiverse-Core jar**.

## See also

- Group: **World & Safety** ([antixray](antixray.md), [blacklist](blacklist.md))
- [Config reference](../../reference/guard.md)
