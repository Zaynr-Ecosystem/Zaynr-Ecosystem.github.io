---
title: Jail
zp_module: jail
zp_plugin: nexus
zp_group: "Accounts & Safety"
zp_enabled: "true"
zp_file: modules/accounts/jail/config.yml
zp_where: "/zn config jail"
---

# Jail

## What it does

<div class="zp-quick" markdown="1">

Send players to a named jail cell for a set time and release them back where they were.

Named prison cells, timed sentences (`15m`, `1h`, `1d`), command restrictions and optional chat silencing while jailed, and release back to previous location.

</div>

## Permissions

`zn.admin.t1` / `zn.jail.admin` (operators)

## Commands

`/zn jail [menu|list|set <name>|del <name>|player <player> <jail> [duration] [reason]|unjail <player>|jailed]`

## Menus and dialogs

Paper Dialog jail manager (`/zn jail`) and Floodgate forms.

<figure class="zp-shot" markdown="1">

![Jail menu with the list of jails](../../assets/images/shots/en/jail-menu.png)

<figcaption>Jail menu with the list of jails</figcaption>

</figure>

## Options

Every option is changed in game with `/zn config jail` (the module's configuration dialog) or by editing `modules/accounts/jail/config.yml` and running `/zn reload`. `/zn config search <text>` finds an option by name.

| Key | Type | Default | Description |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch; applies at once |
| `default-duration` | `string` | `15m` | Default sentence duration if unspecified |
| `blocked-commands` | `list` | `[/spawn, /home, /homes, /warp, /warps, /tp, /tpa, /tpaccept, /pay, /msg, /tell, /r]` | Commands restricted while jailed |
| `block-chat` | `boolean` | `true` | Disallow chat and messages while jailed |
| `release-to-previous-location` | `boolean` | `true` | Teleport back to pre-imprisonment location when released |

## Where data is kept

`modules/accounts/jail/config.yml`, `data/accounts/jail/jails.yml`, `data/accounts/jail/jailed-players.yml`

## Limits and verification

Starts disabled (`enabled: false`). Enable in `modules/accounts/jail/config.yml` and restart to activate.

## See also

- Group: **Accounts & Safety** ([auth](auth.md), [antibot](antibot.md), [ban](ban.md))
- [Config reference](../../reference/nexus.md)
