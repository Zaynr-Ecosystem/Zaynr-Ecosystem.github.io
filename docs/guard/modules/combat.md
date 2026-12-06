---
title: Combat
zp_module: combat
zp_plugin: guard
zp_group: "Combat & PvP"
zp_enabled: "true"
zp_file: modules/combat-pvp/combat/config.yml
zp_where: "/zg config combat"
---

# Combat

## What it does

<div class="zp-quick" markdown="1">

Stop players from escaping a fight: tag them in PvP, show a timer and punish logging out in combat.

Tags players on PvP damage (`tag_duration_seconds: 15`), displays an action-bar timer, blocks elytra flight in combat, and punishes combat disconnects (`KILL` or `NONE`).

</div>

## Permissions

`zguard.user` (everyone)

## Commands

Exposed alongside personal PvP toggles in `/zg pvp` and `/zg config`.

## Menus and dialogs

Combat Paper Dialog (`/zg pvp`) and Floodgate forms.

<figure class="zp-shot" markdown="1">

![Combat and PvP dialog](../../assets/images/shots/en/g-combat.png)

<figcaption>Combat and PvP dialog</figcaption>

</figure>

## Options

Every option is changed in game with `/zg config combat` (the module's configuration dialog) or by editing `modules/combat-pvp/combat/config.yml` and running `/zg reload`. `/zg config search <text>` finds an option by name.

| Key | Type | Default | Description |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch; requires a restart |
| `tag_duration_seconds` | `integer` | `15` | Combat tag duration after dealing or receiving damage |
| `disable_elytra` | `boolean` | `true` | Prevent elytra flight while tagged |
| `punish_disconnect` | `boolean` | `true` | Punish combat disconnects |
| `punish_action` | `string` | `WARN` | Action on combat disconnect: `WARN`, `KILL`, `DROP_INVENTORY`, `DROP_ALL`, `COMMANDS` or `NONE` ([details](combat.md)) |
| `punish_commands` | `list` | `[]` | Console commands for `COMMANDS`; `<player>` is replaced with the player name |
| `actionbar_timer` | `boolean` | `true` | Display combat timer in action bar |
| `blocked_commands` | `list` | `[spawn, home, homes, warp, tpa, tpaccept, tpahere, tp, back, rtp, wild, ec, enderchest]` | Commands that cannot be used during combat |

## Where data is kept

`modules/combat-pvp/combat/config.yml` (active combat tags are held in memory)

## Limits and verification

Combat tags clear on restart or expiration.

## See also

- Group: **Combat & PvP** ([pvp](pvp.md))
- [Config reference](../../reference/guard.md)
