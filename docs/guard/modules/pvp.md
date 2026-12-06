---
title: PvP
zp_module: pvp
zp_plugin: guard
zp_group: "Combat & PvP"
zp_enabled: "true"
zp_file: modules/combat-pvp/pvp/config.yml
zp_where: "/zg config pvp"
---

# PvP

## What it does

<div class="zp-quick" markdown="1">

Let each player switch their own PvP protection on or off, with a cooldown between changes.

Per-player PvP protection toggle (`default_enabled`, `toggle_cooldown_seconds: 30`) interacting with world PvP profiles and region `pvp` flags.

</div>

## Permissions

`zguard.user` (everyone)

## Commands

`/zg pvp [toggle|on|off|status|menu]`

## Menus and dialogs

Combat/PvP Paper Dialog (`/zg pvp`), Floodgate form, and the client mod `K` -> Protection tab.

<figure class="zp-shot" markdown="1">

![Combat and PvP dialog](../../assets/images/shots/en/g-combat.png)

<figcaption>Combat and PvP dialog</figcaption>

</figure>

## Options

Every option is changed in game with `/zg config pvp` (the module's configuration dialog) or by editing `modules/combat-pvp/pvp/config.yml` and running `/zg reload`. `/zg config search <text>` finds an option by name.

| Key | Type | Default | Description |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch; requires a restart |
| `default_enabled` | `boolean` | `true` | Default PvP state for new players |
| `toggle_cooldown_seconds` | `integer` | `30` | Cooldown period between `/zg pvp` toggles |
| `newbie_protection_minutes` | `integer` | `0` | Minutes after first join with no PvP either way; 0 turns it off |

## Where data is kept

`modules/combat-pvp/pvp/config.yml`, `guard.db`

## Limits and verification

Player-only command; world profile `pvp: false` (e.g. `world_peaceful`) blocks PvP even if personal PvP is enabled.

## See also

- Group: **Combat & PvP** ([combat](combat.md))
- [Config reference](../../reference/guard.md)
