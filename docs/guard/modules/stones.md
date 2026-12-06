---
title: Protection Stones
zp_module: stones
zp_plugin: guard
zp_group: "Land & Protection"
zp_enabled: "true"
zp_file: modules/land/stones/config.yml
zp_where: "/zg config stones"
---

# Protection Stones

## What it does

<div class="zp-quick" markdown="1">

Let players protect an area just by placing a special stone, with a limit per player.

Automatically claims a priority-10 cuboid (`radius_x: 10`, `radius_y: 10`, `radius_z: 10`) when placing the configured stone block (`COAL_ORE`), enforcing per-player limits (`max_per_player: 5`).

</div>

## Permissions

`zguard.user` (everyone), `zguard.bypass` (can break/override other players' stones)

## Commands

`/zg stone [info|list|menu]`

## Menus and dialogs

Protection Stones Paper Dialog (`/zg stone menu`), Floodgate form, and the client mod `K` -> Protection tab.

<figure class="zp-shot" markdown="1">

![Protection stones dialog](../../assets/images/shots/en/g-stones.png)

<figcaption>Protection stones dialog</figcaption>

</figure>

## Options

Every option is changed in game with `/zg config stones` (the module's configuration dialog) or by editing `modules/land/stones/config.yml` and running `/zg reload`. `/zg config search <text>` finds an option by name.

| Key | Type | Default | Description |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch; requires a restart |
| `config_version` | `integer` | `2` | Internal file version; do not change it |
| `require_tag` | `boolean` | `true` | Only tagged stone items create an area |
| `drop_on_break` | `boolean` | `true` | Breaking a stone returns its item |
| `max_per_player` | `integer` | `5` | Stones per player |
| `tiers.small.material` | `string` | `COAL_ORE` | Block placed as this stone tier |
| `tiers.small.radius` | `list` | `[10, 10, 10]` | Protected area radius in blocks (X, Y, Z) |
| `tiers.small.name` | `string` | `""` | Name of the stone item; empty uses the language name |
| `tiers.small.lore` | `list` | `[]` | Lore of the stone item |
| `tiers.small.glow` | `boolean` | `true` | Makes the stone item glint |
| `tiers.small.price` | `integer` | `0` | Stone price in the server economy; 0 is free |
| `tiers.medium.material` | `string` | `IRON_ORE` | Block placed as this stone tier |
| `tiers.medium.radius` | `list` | `[20, 20, 20]` | Protected area radius in blocks (X, Y, Z) |
| `tiers.medium.name` | `string` | `""` | Name of the stone item; empty uses the language name |
| `tiers.medium.lore` | `list` | `[]` | Lore of the stone item |
| `tiers.medium.glow` | `boolean` | `true` | Makes the stone item glint |
| `tiers.medium.price` | `integer` | `0` | Stone price in the server economy; 0 is free |
| `tiers.large.material` | `string` | `DIAMOND_ORE` | Block placed as this stone tier |
| `tiers.large.radius` | `list` | `[40, 40, 40]` | Protected area radius in blocks (X, Y, Z) |
| `tiers.large.name` | `string` | `""` | Name of the stone item; empty uses the language name |
| `tiers.large.lore` | `list` | `[]` | Lore of the stone item |
| `tiers.large.glow` | `boolean` | `true` | Makes the stone item glint |
| `tiers.large.price` | `integer` | `0` | Stone price in the server economy; 0 is free |

## Where data is kept

`modules/land/stones/config.yml`, stored in `guard.db`

## Limits and verification

Cannot overlap an existing player's protected region.

## See also

- Group: **Land & Protection** ([regions](regions.md), [claims](claims.md), [graves](graves.md))
- [Config reference](../../reference/guard.md)
