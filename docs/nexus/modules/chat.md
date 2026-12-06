---
title: Chat
zp_module: chat
zp_plugin: nexus
zp_group: "Community & Chat"
zp_enabled: "true"
zp_file: modules/community/chat/config.yml
zp_where: "/zn config chat"
---

# Chat

## What it does

<div class="zp-quick" markdown="1">

Run the server chat: local and global channels, group formats, mentions, spam filters and scheduled announcements.

Local and global chat channels across worlds, MiniMessage group formatting (admin/mod/vip), interactive `[item]`/`[inv]`/`[ender]` placeholders, `@mention` alerts, anti-caps/anti-duplicate/cooldown/swear filters, scheduled announcements, and configurable death coordinates toggle (`death.show-coordinates: false`).

</div>

## Permissions

`zn.chat.toggle` (everyone), `zn.chat.shout`, `zn.chat.admin.clear`, `zn.chat.admin.mute`, `zn.chat.color`, `zn.chat.minimessage`, `zn.chat.bypass.cooldown`, `zn.chat.bypass.mute`, `zn.chat.bypass.clear` (operators)

## Commands

`/zn chat [menu|shout [on|off]|toggle]`

## Menus and dialogs

Chat menu rendered via Paper Dialog (`/zn chat`) or Floodgate Bedrock form.

<figure class="zp-shot" markdown="1">

![Chat settings dialog with the name colour and prefix](../../assets/images/shots/en/chat-format.png)

<figcaption>Chat settings dialog with the name colour and prefix</figcaption>

</figure>

<figure class="zp-shot" markdown="1">

![Preview of a chat line with clan tag and coloured name](../../assets/images/shots/en/chat-preview-line.png)

<figcaption>Preview of a chat line with clan tag and coloured name</figcaption>

</figure>

## Chat line and clan tag

- The default line is clean: `[Clan] Name: message` for a player in a clan and `Name: message` for everyone else. `<tag>` is the clan tag (coloured by `formatting.clan-tag-format`) and is empty without a clan. `<channel>` is the channel marker (`formatting.channel-marker.*`), empty for global chat by default. Rank groups keep only a colour around `<player>`.
- Servers updated from an older version have their shipped templates (`[G-Admin]`, `[L]`, `[G]` and the Mod and VIP ones) rewritten once, after a backup in `backups/`. A template you edited is never touched.
- **Change the red admin name.** Open `/zn config chat` (Admin hub > Config editor > chat) and pick **Admin: global format**, or edit `modules/community/chat/config.yml`, key `formatting.groups.admin.global-format`. The default is `<channel><tag><prefix><red><player></red><suffix><gray>: <white><message>`: change `red` to another colour (`gold`, `#55FFFF`) or remove `<red>` and `</red>` for a plain name. Do the same for **Admin: local format**, then run `/zn reload` if you edited the file. Before: `[G-Admin] Steve » hi` in red. After: `[Clan] Steve: hi` with the name in your colour.

## Options

Every option is changed in game with `/zn config chat` (the module's configuration dialog) or by editing `modules/community/chat/config.yml` and running `/zn reload`. `/zn config search <text>` finds an option by name.

| Key | Type | Default | Description |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch; applies at once |
| `channels.default-channel` | `string` | `global` | Default channel for players |
| `channels.local-radius` | `integer` | `100` | Radius of local chat |
| `channels.shout-prefix` | `string` | `!` | Prefix that sends a message to the whole server |
| `channels.shout-permission` | `string` | `zn.chat.shout` | Permission node enforced for the `!` shout prefix and `/zn chat shout` (falls back to `zn.chat.shout`) |
| `formatting.clan-tag-format` | `string` | `<clan_color>[<clan>] </clan_color>` | Clan tag in chat (MiniMessage; <clan> is the clan name) |
| `formatting.item-display-format` | `string` | `<aqua>[<item> x<amount>]</aqua>` | How [item] shows in chat (<item> and <amount>) |
| `formatting.channel-marker.global` | `string` | `""` | Text shown for <channel> in global chat. Empty by default (clean line); use <gold>[G] </gold> to bring back a [G] marker |
| `formatting.channel-marker.local` | `string` | `<dark_gray>[L] </dark_gray>` | Text shown for <channel> in local chat (MiniMessage, may be empty) |
| `formatting.local-format` | `string` | `<channel><tag><prefix><player><suffix><gray>: <white><message>` | MiniMessage format for local chat |
| `formatting.global-format` | `string` | `<channel><tag><prefix><player><suffix><gray>: <white><message>` | MiniMessage format for global chat |
| `formatting.player-hover` | `list` | `[<gold><bold><player></bold></gold>, <gray>Rank: <yellow><group></yellow>, <gray>Ping: <green><ping>ms</green>, <gray>World: <aqua><world></aqua>, , <yellow>Click to send a private message.]` | Tooltip on player names |
| `formatting.player-click.action` | `string` | `SUGGEST_COMMAND` | Click action on player names |
| `formatting.player-click.value` | `string` | `/msg <player> ` | Click action value |
| `formatting.groups.admin.priority` | `integer` | `100` | Group priority |
| `formatting.groups.admin.permission` | `string` | `zn.chat.group.admin` | Group permission |
| `formatting.groups.admin.local-format` | `string` | `<channel><tag><prefix><red><player></red><suffix><gray>: <white><message>` | MiniMessage local chat template for the admin group |
| `formatting.groups.admin.global-format` | `string` | `<channel><tag><prefix><red><player></red><suffix><gray>: <white><message>` | Admin global chat format |
| `formatting.groups.admin.player-hover` | `list` | `[<dark_red><bold>ADMINISTRATOR</bold></dark_red>, <gray>Player: <white><player></white>, <gray>Rank: <red><group></red>, <gray>Ping: <green><ping>ms</green>, , <yellow>Click to suggest /msg]` | Group tooltip |
| `formatting.groups.admin.player-click.action` | `string` | `SUGGEST_COMMAND` | Click action on admin player names (e.g. SUGGEST_COMMAND) |
| `formatting.groups.admin.player-click.value` | `string` | `/msg <player> ` | Admin click action value |
| `formatting.groups.mod.priority` | `integer` | `80` | Match priority for moderator group chat formatting |
| `formatting.groups.mod.permission` | `string` | `zn.chat.group.mod` | Mod group permission |
| `formatting.groups.mod.local-format` | `string` | `<channel><tag><prefix><light_purple><player></light_purple><suffix><gray>: <white><message>` | MiniMessage local chat template for the mod group |
| `formatting.groups.mod.global-format` | `string` | `<channel><tag><prefix><light_purple><player></light_purple><suffix><gray>: <white><message>` | Mod global chat format |
| `formatting.groups.vip.priority` | `integer` | `50` | Match priority for VIP group chat formatting |
| `formatting.groups.vip.permission` | `string` | `zn.chat.group.vip` | VIP group permission |
| `formatting.groups.vip.local-format` | `string` | `<channel><tag><prefix><gold><player></gold><suffix><gray>: <white><message>` | MiniMessage local chat template for the VIP group |
| `formatting.groups.vip.global-format` | `string` | `<channel><tag><prefix><gold><player></gold><suffix><gray>: <white><message>` | VIP global chat format |
| `placeholders.item.enabled` | `boolean` | `true` | `[item]` and `[i]` |
| `placeholders.inventory.enabled` | `boolean` | `true` | `[inv]` |
| `placeholders.inventory.format` | `string` | `<gold>[Inventory]</gold>` | Inventory placeholder format |
| `placeholders.inventory.hover` | `string` | `<yellow>Click to inspect inventory</yellow>` | Hover text |
| `placeholders.inventory.command` | `string` | `/zn inventory see <player>` | Click command |
| `placeholders.enderchest.enabled` | `boolean` | `true` | `[ender]` |
| `placeholders.enderchest.format` | `string` | `<light_purple>[EnderChest]</light_purple>` | Ender chest placeholder format |
| `placeholders.enderchest.hover` | `string` | `<yellow>Click to inspect ender chest</yellow>` | Hover text |
| `placeholders.enderchest.command` | `string` | `/zn inventory endersee <player>` | Click command |
| `mentions.enabled` | `boolean` | `true` | Player mentions |
| `mentions.format` | `string` | `<yellow><bold>@<target></bold></yellow>` | Mention format |
| `mentions.sound.enabled` | `boolean` | `true` | Sound on mention |
| `mentions.sound.type` | `string` | `block.note_block.bell` | Sound type |
| `mentions.sound.volume` | `number` | `1.0` | Sound volume |
| `mentions.sound.pitch` | `number` | `1.5` | Sound pitch |
| `mentions.actionbar.enabled` | `boolean` | `true` | Action bar notification |
| `mentions.actionbar.message` | `string` | `<yellow><bold><player></bold> mentioned you in chat!</yellow>` | Notification text |
| `moderation.cooldown-seconds` | `number` | `1.5` | Chat cooldown |
| `moderation.cooldown-bypass-permission` | `string` | `zn.chat.bypass.cooldown` | Bypass permission |
| `moderation.anti-duplicate.enabled` | `boolean` | `true` | Block repeated messages |
| `moderation.anti-caps.enabled` | `boolean` | `true` | Block excessive caps |
| `moderation.anti-caps.min-message-length` | `integer` | `6` | Minimum length for the caps check |
| `moderation.anti-caps.max-caps-percent` | `integer` | `60` | Maximum share of capital letters |
| `moderation.swear-filter.enabled` | `boolean` | `false` | Swear filter |
| `moderation.swear-filter.block-message` | `boolean` | `false` | Block instead of censoring |
| `moderation.swear-filter.censor-replacement` | `string` | `****` | Censoring replacement |
| `moderation.swear-filter.blocked-words` | `list` | `[]` | Blocked word list |
| `announcements.enabled` | `boolean` | `false` | Scheduled announcements |
| `announcements.interval-seconds` | `integer` | `180` | Interval between announcements |
| `announcements.prefix` | `string` | `<gold><bold>Nexus</bold></gold> <dark_gray>»</dark_gray> ` | Announcement prefix |
| `announcements.messages` | `list` | `[<gray>Remember to protect your land with <yellow>/zg</yellow>!</gray>, <gray>Need help? Check out <green>/help</green> or contact staff.</gray>]` | Rotating messages |
| `death.prefix` | `string` | `<red>☠ </red>` | Text before every death message |
| `death.message-color` | `string` | `gray` | Colour of the death message (name or #RRGGBB) |
| `death.coords-format` | `string` | `<dark_gray> (<x>, <y>, <z>)</dark_gray>` | Death coordinates text (<x>, <y>, <z>) |
| `death.show-coordinates` | `boolean` | `false` | Include death coordinates in player death announcements |
| `advancement.format` | `string` | `<yellow><player></yellow><white> <action> [</white><title><white>]</white>` | Advancement message (<player>, <action>, <title>) |
| `advancement.title-color` | `string` | `green` | Colour of the advancement name |
| `advancement.challenge-color` | `string` | `dark_purple` | Colour of the challenge name |

## Where data is kept

`modules/community/chat/config.yml` (channel toggle and mute state live in memory)

## Limits and verification

`channels.shout-permission` is enforced for the `!` shout prefix and `/zn chat shout` (falls back to `zn.chat.shout`). Dynamic placeholders (player names, clan names and tags, groups, worlds, world aliases, mentions, and join/ban/whitelist variables) are substituted as unparsed literal text so embedded MiniMessage tags are never evaluated.

## See also

- Group: **Community & Chat** ([join](join.md), [clans](clans.md), [tab](tab.md), [motd](motd.md))
- [Config reference](../../reference/nexus.md)
