---
title: AntiBot
zp_module: antibot
zp_plugin: nexus
zp_group: "Accounts & Safety"
zp_enabled: "true"
zp_file: modules/accounts/antibot/config.yml
zp_where: "/zn config antibot"
---

# AntiBot

## What it does

<div class="zp-quick" markdown="1">

Stop join floods: watch connections per IP, switch on panic mode and keep a list of blocked addresses.

Tracks join connection rate per IP window, enforces panic mode blocking new joins, and manages an IP block list.

</div>

## Permissions

`zn.antibot.admin` (operators; legacy `zn.antibot` also grants it)

## Commands

`/zn antibot [menu|status|panic <on|off>|list|add <ip>|block <ip>|remove <ip>|unblock <ip>]`

## Menus and dialogs

Paper Dialog interactive status/blocklist manager (`/zn antibot menu`) and Floodgate Bedrock form.

## Options

Every option is changed in game with `/zn config antibot` (the module's configuration dialog) or by editing `modules/accounts/antibot/config.yml` and running `/zn reload`. `/zn config search <text>` finds an option by name.

| Key | Type | Default | Description |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch; applies at once |
| `window-seconds` | `integer` | `10` | Rate-limit window per address |
| `max-joins-per-window` | `integer` | `8` | Connections allowed per window |
| `attack-mode.auto-enable` | `boolean` | `true` | Automatically enable attack mode when global join spikes hit the threshold |
| `attack-mode.threshold` | `integer` | `8` | Joins-per-window threshold that triggers automatic attack mode |
| `attack-mode.duration-seconds` | `integer` | `60` | Duration in seconds that automatic attack mode remains active |
| `checks.require-ping` | `boolean` | `false` | Require a recent server-list ping from the IP before accepting login |
| `checks.alert-staff` | `boolean` | `true` | Notify online staff (`zn.antibot.admin`) when attack mode triggers |

## Where data is kept

`modules/accounts/antibot/config.yml`, `data/accounts/antibot/antibot.yml`

## Limits and verification

Blocked before login (`LoginGate`). `attack-mode.auto-enable`, `attack-mode.threshold`, `attack-mode.duration-seconds`, `checks.require-ping`, and `checks.alert-staff` (`zn.antibot.admin`) are enforced at runtime; automated bot-flood mitigation relies on unit/module tests.

## See also

- Group: **Accounts & Safety** ([auth](auth.md), [ban](ban.md), [jail](jail.md))
- [Config reference](../../reference/nexus.md)
