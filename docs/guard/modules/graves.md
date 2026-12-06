---
title: Graves
zp_module: graves
zp_plugin: guard
zp_group: "Land & Protection"
zp_enabled: "true"
zp_file: modules/land/graves/config.yml
zp_where: "/zg config graves"
---

# Graves

## What it does

<div class="zp-quick" markdown="1">

Keep a dead player's items in a grave they can recover, with an optional compass that points to it.

Creates death graves preserving items and recovery tracking in `guard.db`, and optionally provides a grave recovery compass (`give_compass`).

</div>

## Permissions

`zguard.user` (everyone)

## Commands

`/zg graves [list|locate|info|menu]`

## Menus and dialogs

Graves Paper Dialog (`/zg graves`), Floodgate form, and the client mod `K` -> Protection tab.

<figure class="zp-shot" markdown="1">

![Graves dialog](../../assets/images/shots/en/g-graves.png)

<figcaption>Graves dialog</figcaption>

</figure>

## Options

Every option is changed in game with `/zg config graves` (the module's configuration dialog) or by editing `modules/land/graves/config.yml` and running `/zg reload`. `/zg config search <text>` finds an option by name.

| Key | Type | Default | Description |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch; requires a restart |
| `expiration_minutes` | `integer` | `60` | Minutes before an unopened grave breaks and drops its items and experience on the ground; `0` never |
| `retain_xp_percent` | `integer` | `80` | Percentage of experience preserved in the grave |
| `give_compass` | `boolean` | `true` | Give player a compass pointing to their grave |
| `hologram` | `boolean` | `true` | Floating text above the grave with the owner's name |
| `block.enabled` | `boolean` | `true` | Place a real grave block where the player died. |
| `block.material` | `string` | `PLAYER_HEAD` | Block on top of the grave. Default: a player head. |
| `block.base` | `string` | `MOSSY_COBBLESTONE` | Block under the grave block. Leave empty for no base. |
| `compass_menu.enabled` | `boolean` | `true` | Sneak and right-click with the grave compass to open the grave menu. |
| `path.enabled` | `boolean` | `true` | Offer a particle trail to the grave in the grave menu. |
| `path.duration_seconds` | `integer` | `10` | How long the trail stays visible. Unit is seconds. |
| `path.particle` | `string` | `END_ROD` | Particle used to draw the trail. |
| `path.length_blocks` | `integer` | `48` | Longest stretch of trail drawn in front of the player. Unit is blocks. |
| `teleport.enabled` | `boolean` | `false` | Offer teleporting to the grave. Players need zguard.graves.teleport. |
| `teleport.cost_levels` | `integer` | `0` | Experience levels a teleport costs. |
| `teleport.cooldown_seconds` | `integer` | `300` | Time before the same player can teleport to a grave again. Unit is seconds. |

## Where data is kept

`modules/land/graves/config.yml`, persisted in `guard.db`

## Limits and verification

Graves command is player-only; `give_compass` and world `keep-inventory` rules apply at runtime. `expiration_minutes` makes a grave drop its items and experience on the ground after that time (0 disables it), `retain_xp_percent` sets how much experience is kept on death, and `hologram` adds a floating name label above each grave.

## See also

- Group: **Land & Protection** ([regions](regions.md), [claims](claims.md), [stones](stones.md))
- [Config reference](../../reference/guard.md)
