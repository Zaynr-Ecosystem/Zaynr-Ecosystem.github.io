---
title: Updater
zp_module: updater
zp_plugin: nexus
zp_group: "Admin & Tools"
zp_enabled: "true"
zp_file: modules/admin/updater/config.yml
zp_where: "/zn config updater"
---

# Updater

## What it does

<div class="zp-quick" markdown="1">

Find out whether a newer version of the plugin exists, at startup or whenever you ask.

Asynchronously checks the GitHub repository tags on boot (`check-on-boot`) or on demand for newer plugin tags.

</div>

## Permissions

`zn.admin` (operators)

## Commands

`/zn updater [check|menu]`

## Menus and dialogs

Status output in console/chat and Admin hub configuration toggle.

<figure class="zp-shot" markdown="1">

![Updater dialog with the update check](../../assets/images/shots/en/updater.png)

<figcaption>Updater dialog with the update check</figcaption>

</figure>

## Options

Every option is changed in game with `/zn config updater` (the module's configuration dialog) or by editing `modules/admin/updater/config.yml` and running `/zn reload`. `/zn config search <text>` finds an option by name.

| Key | Type | Default | Description |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch; applies at once. The update check is controlled by `check-on-boot` |
| `check-on-boot` | `boolean` | `true` | Run the GitHub tag check asynchronously at boot when the module is enabled |
| `repository` | `string` | `Zaynr-Ecosystem/Zelly-s-Nexus` | GitHub repository searched for published releases |

## Where data is kept

`modules/admin/updater/config.yml`

## Limits and verification

Starts disabled (`enabled: false`). Because Zelly's Nexus repository is private during active development, remote GitHub checks depend on repository visibility and network access.

## See also

- Group: **Admin & Tools** ([inventory](inventory.md), [servercontrol](servercontrol.md), [integrations](integrations.md), [debug](debug.md))
- [Config reference](../../reference/nexus.md)
