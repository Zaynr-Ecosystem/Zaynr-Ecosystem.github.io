---
title: Tab
zp_module: tab
zp_plugin: nexus
zp_group: "Community & Chat"
zp_enabled: "true"
zp_file: modules/community/tab/config.yml
zp_where: "/zn config tab"
---

# Tab

## What it does

<div class="zp-quick" markdown="1">

Design the player list: header, footer, name formats by group, ping, TPS and player counts.

Renders the player list header/footer and custom nameplate/tab formats with group priorities, ping, TPS/player counts, world aliases, and optional clan tags.

</div>

## Permissions

none (everyone) for `menu`, `info`, `toggle`; `zn.admin.reload` (operators) for `reload`

## Commands

`/zn tab [menu|info|placeholders|toggle|reload]`

## Menus and dialogs

Paper Dialog Tab panel (`/zn tab` or `/zn tab menu`).

<figure class="zp-shot" markdown="1">

![Tab list colour settings](../../assets/images/shots/en/tab-colors.png)

<figcaption>Tab list colour settings</figcaption>

</figure>

## Options

Every option is changed in game with `/zn config tab` (the module's configuration dialog) or by editing `modules/community/tab/config.yml` and running `/zn reload`. `/zn config search <text>` finds an option by name.

| Key | Type | Default | Description |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch; applies at once |
| `tablist.clan-tag-format` | `string` | `<clan_color>[<clan>] </clan_color>` | Clan tag in the player list (<clan>) |
| `tablist.ping-format` | `string` | ` (<ping>ms)` | Ping text after the name (<ping>) |
| `tablist.ping.good-below` | `integer` | `60` | A ping below this value (ms) counts as good |
| `tablist.ping.ok-below` | `integer` | `140` | A ping below this value (ms) counts as fair |
| `tablist.ping.colors.good` | `string` | `green` | Colour of a good ping (name or #RRGGBB) |
| `tablist.ping.colors.ok` | `string` | `yellow` | Colour of a fair ping |
| `tablist.ping.colors.bad` | `string` | `red` | Colour of a bad ping |
| `tablist.enabled` | `boolean` | `true` | Enable or disable the tablist header and footer renderer |
| `tablist.update-interval-ticks` | `integer` | `20` | Refresh interval in server ticks for the tablist and header/footer |
| `tablist.colorize-ping` | `boolean` | `true` | Colorize the `<ping>` placeholder based on player latency |
| `tablist.sort-by-group-weight` | `boolean` | `true` | Orders the list by LuckPerms primary group weight, then by name |
| `tablist.afk-tag` | `string` | `<gray>[AFK]</gray>` | Tag after the name of AFK players; empty to hide it |
| `tablist.show-suffix` | `boolean` | `true` | Appends the LuckPerms suffix after the name |
| `tablist.nametag-color-admin` | `string` | `""` | Name tag colour of admins above the head and in chat (a Minecraft colour name such as `red` or `gold`); empty = no colour |
| `tablist.nametag-color-default` | `string` | `""` | Name tag colour of everyone else (a Minecraft colour name such as `gray`); empty = no colour |
| `tablist.header` | `list` | `[<gold><bold>Zelly's Nexus</bold></gold>, <gray><players_label> <green><online></green>/<white><max></white></gray>]` | Configured MiniMessage header lines rendered above the player list |
| `tablist.footer` | `list` | `[<gray>Ping: <green><ping>ms</green> <dark_gray>| <gray>TPS: <green><tps></green></gray>]` | Configured MiniMessage footer lines rendered below the player list |
| `bossbar.duration-ticks` | `integer` | `200` | Display duration in ticks for `/zn tab bossbar <text>` announcements |
| `bossbar.color` | `string` | `BLUE` | Boss bar color used by `/zn tab bossbar <text>` |
| `bossbar.overlay` | `string` | `PROGRESS` | Boss bar overlay style used by `/zn tab bossbar <text>` |
| `bossbar.persistent.enabled` | `boolean` | `false` | Shows an always visible boss bar |
| `bossbar.persistent.text` | `string` | `<aqua>Welcome, <player></aqua> <gray>\| <white><world></white></gray>` | Text of the permanent bar (accepts <player>, <online>, <ping> and more) |
| `bossbar.persistent.color` | `string` | `BLUE` | Colour of the permanent bar |
| `bossbar.persistent.overlay` | `string` | `PROGRESS` | Segments of the permanent bar (PROGRESS, NOTCHED_6, 10, 12 or 20) |
| `bossbar.persistent.progress` | `number` | `1.0` | Fill of the permanent bar, from 0.0 to 1.0 |
| `bossbar.persistent.worlds` | `object` | `{}` | Per world overrides of the permanent bar |
| `scoreboard.enabled` | `boolean` | `false` | Shows the sidebar scoreboard (not available on Folia) |
| `scoreboard.update-interval-ticks` | `integer` | `20` | Ticks between sidebar and permanent bar refreshes (minimum 10) |
| `scoreboard.title` | `string` | `<gold><bold>Zelly's Nexus</bold></gold>` | Title of the sidebar |
| `scoreboard.lines` | `list` | `[<gray>Player: <white><player></white></gray>, <gray>World: <white><world></white></gray>, <gray>Online: <green><online></green>/<white><max></white></gray>, <gray>Ping: <green><ping>ms</green></gray>]` | Lines of the sidebar |
| `scoreboard.worlds` | `object` | `{}` | Per world overrides of the sidebar |

## Where data is kept

`modules/community/tab/config.yml`

## Limits and verification

Multiverse world alias fallback inside tab world formatting compiles with reflection and mock tests (`WorldProfileServiceTest`), not verified against a real Multiverse-Core jar.

## See also

- Group: **Community & Chat** ([chat](chat.md), [join](join.md), [clans](clans.md), [motd](motd.md))
- [Config reference](../../reference/nexus.md)
