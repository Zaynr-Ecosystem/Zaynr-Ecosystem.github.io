---
title: AntiXray
zp_module: antixray
zp_plugin: guard
zp_group: "World & Safety"
zp_enabled: "true"
zp_file: modules/world/antixray/config.yml
zp_where: "/zg config antixray"
---

# AntiXray

## What it does

<div class="zp-quick" markdown="1">

Catch players who mine ores suspiciously fast and alert your staff.

Mining monitor (`enabled: false` by default). Counts ore veins against stone broken by survival players inside a time window, keeps a suspicion score per player and alerts online staff and the console when it passes the threshold.

</div>

## Permissions

`zguard.admin.t1` (or `zguard.admin` when `admin_tiers.enabled: false`)

## Commands

`/zg antixray [reports|check <player>|reset <player>|menu]`

## Menus and dialogs

Anti-Xray report Paper Dialog and Floodgate form.

## Options

Every option is changed in game with `/zg config antixray` (the module's configuration dialog) or by editing `modules/world/antixray/config.yml` and running `/zg reload`. `/zg config search <text>` finds an option by name.

| Key | Type | Default | Description |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch; requires a restart |
| `alert_staff` | `boolean` | `true` | Alert staff upon suspicious mining patterns |
| `suspicion_threshold` | `integer` | `10` | Ore-mining rate threshold |
| `min_veins` | `integer` | `3` | Separate ore veins needed in the window before an alert |
| `window_minutes` | `integer` | `30` | Minutes of the window comparing ores with stone mined |
| `tracked_ores` | `list` | `[DIAMOND_ORE, DEEPSLATE_DIAMOND_ORE, EMERALD_ORE, DEEPSLATE_EMERALD_ORE, ANCIENT_DEBRIS]` | Ores watched by the anti X-ray |

## Where data is kept

`modules/world/antixray/config.yml`

## Limits and verification

Starts disabled (`enabled: false`); while it is off the command and the dialog say the module is unavailable. Players with the bypass permission and players outside survival mode are not counted. `alert_staff` turns the alerts on or off, `suspicion_threshold`, `min_veins` and `window_minutes` set when one is sent, and `tracked_ores` lists the ores that count as veins. It reports suspicion only; it never punishes or hides ores.

## See also

- Group: **World & Safety** ([worlds](worlds.md), [blacklist](blacklist.md))
- [Config reference](../../reference/guard.md)
