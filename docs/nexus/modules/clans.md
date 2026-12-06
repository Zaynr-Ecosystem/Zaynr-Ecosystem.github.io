---
title: Clans
zp_module: clans
zp_plugin: nexus
zp_group: "Community & Chat"
zp_enabled: "true"
zp_file: modules/community/clans/config.yml
zp_where: "/zn config clans"
---

# Clans

## What it does

<div class="zp-quick" markdown="1">

Let players form clans with invites, ranks, homes, alliances, rivalries and wars.

Player clan creation, invites, roles/ranks, clan homes, alliances, rivalries, wars, friendly-fire controls, bulletin board, clan banner, stats/roster, and chat/tab tag formatting.

</div>

## Permissions

`zn.clans.player` (everyone), `zn.admin` (operators, required for `verify`, `ban`, `unban`, `globalff`)

## Commands

`/zn clans <action>` (`create`, `disband`, `invite`, `accept`, `kick`, `leave`, `ally`, `rival`, `war`, `rank`, `home`, `home-set`, `description`, `verify`, `ban`, `unban`, `ff`, `clanff`, `globalff`, `bb`, `stats`, `roster`, `list`, `lookup`, `regroup`, `trust`, `untrust`, `mute`, `setbanner`, `kills`, `mostkilled`, `coords`, `vitals`, `rivalries`, `profile`, `rename`, `locale`, `help`, `menu`)

## Menus and dialogs

Paper Dialog clan dashboard (`/zn clans` or `/zn clans menu`), Floodgate forms, and the client mod `K` -> Clans tab.

<figure class="zp-shot" markdown="1">

![Clans menu](../../assets/images/shots/en/clans-menu.png)

<figcaption>Clans menu</figcaption>

</figure>

<figure class="zp-shot" markdown="1">

![Dialog to edit the clan description](../../assets/images/shots/en/clans-description.png)

<figcaption>Dialog to edit the clan description</figcaption>

</figure>

<figure class="zp-shot" markdown="1">

![Clan member list with ranks](../../assets/images/shots/en/clans-members.png)

<figcaption>Clan member list with ranks</figcaption>

</figure>

## Options

Every option is changed in game with `/zn config clans` (the module's configuration dialog) or by editing `modules/community/clans/config.yml` and running `/zn reload`. `/zn config search <text>` finds an option by name.

| Key | Type | Default | Description |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch; applies at once |
| `invite-seconds` | `integer` | `120` | Invitation validity |
| `naming.min-name-length` | `integer` | `3` | Minimum clan name length enforced on create and rename |
| `naming.max-name-length` | `integer` | `32` | Maximum clan name length |
| `naming.max-tag-length` | `integer` | `0` | Letters of the clan name shown in the TAB list; `0` shows it whole |
| `naming.default-color` | `string` | `gold` | Tag colour of clans without their own colour: a colour name or `#RRGGBB` |
| `membership.max-members` | `integer` | `10` | Maximum members per clan enforced on invite and accept |
| `membership.creation-cost` | `integer` | `0` | Money charged to create a clan, paid from the Nexus economy; `0` = free. Not charged while the economy module is off |
| `gameplay.friendly-fire-default` | `boolean` | `false` | Default friendly fire state |
| `gameplay.home-warmup-seconds` | `integer` | `3` | Warmup delay in seconds before `/zn clans home` teleports (`zn.toolkit.bypass.warmup` skips it) |
| `gameplay.max-allies` | `integer` | `3` | Maximum allied clans allowed per clan on `ally add` |
| `gameplay.max-rivals` | `integer` | `5` | Maximum rival clans allowed per clan on `rival add` |
| `chat.format` | `string` | `<gold>[Clan] </gold><yellow><player>: </yellow><white><message>` | Format of clan chat messages |

## Where data is kept

`modules/community/clans/config.yml`, `data/community/clans/clans.yml`

## Limits and verification

All `/zn clans` actions are player-only. `naming.min-name-length`, `naming.max-tag-length`, `membership.max-members`, `gameplay.home-warmup-seconds`, `gameplay.max-allies`, and `gameplay.max-rivals` are enforced from `modules/community/clans/config.yml` with localized limit errors; `membership.creation-cost` is validated as non-negative and remains inert until economy integration is enabled.

## See also

- Group: **Community & Chat** ([chat](chat.md), [join](join.md), [tab](tab.md), [motd](motd.md))
- [Config reference](../../reference/nexus.md)
