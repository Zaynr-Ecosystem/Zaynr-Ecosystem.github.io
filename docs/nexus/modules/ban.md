---
title: Ban
zp_module: ban
zp_plugin: nexus
zp_group: "Accounts & Safety"
zp_enabled: "true"
zp_file: modules/accounts/ban/config.yml
zp_where: "/zn config ban"
---

# Ban

## What it does

<div class="zp-quick" markdown="1">

Ban, temp-ban, suspend or kick players and IPs, with a clear screen for the sanctioned player and an audit log.

Handles permanent/temporary player bans, IP bans, timed suspensions, kick disconnect screens, and persistent audit logging executed via `/zn ban` or toolkit moderation commands.

</div>

## Permissions

`zn.moderation.<action>` (`ban`, `tempban`, `unban`, `banip`, `tempbanip`, `unbanip`, `suspend`, `unsuspend`, `kick`, `kickall`), `zn.toolkit.admin`, `zn.admin` (operators)

## Commands

`/zn ban` (routes to `/zn toolkit`: `ban`, `tempban`, `unban`, `banip`, `tempbanip`, `unbanip`, `suspend`, `unsuspend`, `kick`, `kickall`)

## Menus and dialogs

Paper Dialog suspend flow (`/zn suspend <player>` without reason) and formatted MiniMessage kick/login-refusal screens.

<figure class="zp-shot" markdown="1">

![Ban menu to ban a player with a reason and duration](../../assets/images/shots/en/ban-screen.png)

<figcaption>Ban menu to ban a player with a reason and duration</figcaption>

</figure>

## Options

Every option is changed in game with `/zn config ban` (the module's configuration dialog) or by editing `modules/accounts/ban/config.yml` and running `/zn reload`. `/zn config search <text>` finds an option by name.

| Key | Type | Default | Description |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch; applies at once |
| `server-name` | `string` | `the server` | Server name shown as `<server>` on every disconnect screen |
| `default-suspend-duration` | `string` | `7d` | Duration applied by `/zn suspend` when none is given (`s`, `m`, `h`, `d`, `w` or `perm`) |

## Where data is kept

`modules/accounts/ban/config.yml`, `data/accounts/ban/ban-audit.yml`

## Limits and verification

When `enabled: false`, ban/kick/suspend toolkit actions report that the Ban module is disabled.

## See also

- Group: **Accounts & Safety** ([auth](auth.md), [antibot](antibot.md), [jail](jail.md))
- [Config reference](../../reference/nexus.md)
