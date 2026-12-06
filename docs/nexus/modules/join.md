---
title: Join
zp_module: join
zp_plugin: nexus
zp_group: "Community & Chat"
zp_enabled: "true"
zp_file: modules/community/join/config.yml
zp_where: "/zn config join"
---

# Join

## What it does

<div class="zp-quick" markdown="1">

Choose what players see and hear when someone joins, quits or arrives for the first time.

Configurable multi-channel first-join, join, and quit messages (chat, screen titles, action bar, sounds) with priority/permission rules and persistent unique-join counters.

</div>

## Permissions

`zn.admin` (operators) for `/zn join` management; optional `permission` keys inside configured join/quit entries

## Commands

`/zn join <menu|stats|test>`

## Menus and dialogs

Join configuration preview and management Paper Dialog (`/zn join menu`).

## Options

Every option is changed in game with `/zn config join` (the module's configuration dialog) or by editing `modules/community/join/config.yml` and running `/zn reload`. `/zn config search <text>` finds an option by name.

| Key | Type | Default | Description |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch; applies at once |
| `title-fade.fade-in` | `integer` | `10` | Title fade-in in ticks |
| `title-fade.stay` | `integer` | `80` | Title stay in ticks |
| `title-fade.fade-out` | `integer` | `10` | Title fade-out in ticks |
| `chat.enabled` | `boolean` | `true` | First-join, join and quit chat messages |
| `chat.use-lang-format` | `boolean` | `true` | Use the polished lines from the language files (`join.format.*`, EN/ES); a public group overrides them |
| `chat.vanilla-passthrough` | `boolean` | `false` | Keep the vanilla join/quit line and send no Nexus line |
| `chat.events.first-join` | `boolean` | `true` | Announces a player's first join in chat |
| `chat.events.join` | `boolean` | `true` | Announces every join in chat |
| `chat.events.quit` | `boolean` | `true` | Announces every quit in chat |
| `chat.colors.symbol-first-join` | `string` | `#FFD166` | Hex colour of the first join symbol |
| `chat.colors.symbol-join` | `string` | `#7FD18B` | Hex colour of the join symbol |
| `chat.colors.symbol-quit` | `string` | `#E57373` | Hex colour of the quit symbol |
| `chat.colors.name` | `string` | `#FFFFFF` | Hex colour of the player name |
| `chat.colors.verb` | `string` | `#B8B8C8` | Hex colour of the message sentence |
| `chat.colors.extra` | `string` | `#6E6E7E` | Hex colour of the extra details |
| `chat.public.first-join` | `list` | `[]` | Public chat message list for `first-join` |
| `chat.public.join` | `list` | `[]` | Public chat message list for `join` |
| `chat.public.quit` | `list` | `[]` | Public chat message list for `quit` |
| `chat.private.first-join` | `list` | `[]` | Private chat message list for `first-join` |
| `chat.private.join` | `list` | `[]` | Private chat message list for `join` |
| `chat.private.quit` | `list` | `[]` | Private chat message list for `quit` |
| `title.enabled` | `boolean` | `false` | Screen titles |
| `title.public.first-join` | `list` | `[{'priority': 0, 'title': '&6Welcome to the server!', 'subtitle': '&f<player>&7, have fun'}]` | Public title list for `first-join` |
| `title.public.join` | `list` | `[]` | Public title list for `join` |
| `title.public.quit` | `list` | `[]` | Public title list for `quit` |
| `title.private.first-join` | `list` | `[]` | Private title list for `first-join` |
| `title.private.join` | `list` | `[]` | Private title list for `join` |
| `title.private.quit` | `list` | `[]` | Private title list for `quit` |
| `actionbar.enabled` | `boolean` | `false` | Action-bar lines |
| `actionbar.public.first-join` | `list` | `[{'priority': 0, 'message': '&6Welcome, &f<player>&6!'}]` | Public action-bar list for `first-join` |
| `actionbar.public.join` | `list` | `[]` | Public action-bar list for `join` |
| `actionbar.public.quit` | `list` | `[]` | Public action-bar list for `quit` |
| `actionbar.private.first-join` | `list` | `[]` | Private action-bar list for `first-join` |
| `actionbar.private.join` | `list` | `[]` | Private action-bar list for `join` |
| `actionbar.private.quit` | `list` | `[]` | Private action-bar list for `quit` |
| `sound.enabled` | `boolean` | `false` | Join and quit sounds |
| `sound.public.first-join` | `list` | `[{'priority': 0, 'sound': 'entity.player.levelup', 'volume': 1.0, 'pitch': 1.0}]` | Public sound list for `first-join` |
| `sound.public.join` | `list` | `[{'priority': 0, 'sound': 'entity.experience_orb.pickup', 'volume': 1.0, 'pitch': 1.0}]` | Public sound list for `join` |
| `sound.public.quit` | `list` | `[{'priority': 0, 'sound': 'entity.item.pickup', 'volume': 1.0, 'pitch': 0.8}]` | Public sound list for `quit` |
| `sound.private.first-join` | `list` | `[]` | Private sound list for `first-join` |
| `sound.private.join` | `list` | `[]` | Private sound list for `join` |
| `sound.private.quit` | `list` | `[]` | Private sound list for `quit` |

## Where data is kept

`modules/community/join/config.yml`, `data/community/join/join-stats.yml`

## Limits and verification

Supports placeholders `<player>`, `<displayname>`, `<world>`, `<online>`, and `<uniquejoins>`.

## See also

- Group: **Community & Chat** ([chat](chat.md), [clans](clans.md), [tab](tab.md), [motd](motd.md))
- [Config reference](../../reference/nexus.md)
