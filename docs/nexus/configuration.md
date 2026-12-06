# Configuration

Global settings live in `config.yml`. Every module owns one folder,
`modules/<group>/<module>/config.yml`, and starts with an `enabled` toggle (a fresh install turns every module on; `/zn recommended modules` turns on the recommended set below and a single module is switched in `/zn config`). `/zn reload` applies
language, renderer and module switches immediately.
The player hubs are `/zn user` and `/zn admin`; every screen in them supports
Paper dialogs on Java 26.x, Floodgate
forms on Bedrock.

## config.yml

| Key | Default | Notes |
|---|---|---|
| `config-version` | `3` | Config schema version; upgraded automatically |
| `language` | `en` | Active translation: `en` or `es` |
| `bedrock_forms` | `true` | Bedrock players see Floodgate forms when Floodgate is installed |
| `links.first-setup-guide` | FTC wiki URL | Opened by the admin hub button with an `open_url` click |
| `links.maintainer` | `Zar` | Name shown as "Maintainer & Creator" in About |
| `about.detected-integrations` | LuckPerms, Vault, PlaceholderAPI, floodgate, Geyser-Spigot, ProtocolLib | Plugins listed under Integrations in About when installed |
| `screens.enabled` | `true` | `false`: players only see the plain reason, or the vanilla whitelist and server-full messages |
| `screens.date-format` | `yyyy-MM-dd HH:mm` | Pattern of `<date>` and `<expires>` |
| `screens.links.help-url` | empty | `<help-url>`; a screen line using an empty link is hidden |
| `screens.links.appeal-url` | empty | `<appeal-url>` |
| `screens.links.store-url` | empty | `<store-url>` |
| `screens.links.discord-url` | empty | `<discord-url>` |
| `screens.templates.<screen>` | empty | Custom text of `ban`, `tempban`, `kick`, `suspend`, `stop`, `restart`, `whitelist`, `maintenance` or `full`; empty uses the language default |
| `screens.whitelist.maintenance_mode` | `false` | With the whitelist on, show the maintenance screen instead of the whitelist screen |
| `use-menus` | `true` | Bare `/zn` opens the user menu; `false` prints the coloured help instead. Every command works in both modes |
| `teleport-action-bar` | `true` | Countdown above the hotbar during any teleport warmup (home, warp, spawn, back, RTP, clan base), saying what cancels it and "Done" on arrival |
| `menus.origin-ttl-seconds` | `10` | How long a menu opened from the mod screen or from Guard remembers where it came from, so Back on its first screen returns there |
| `setup_notice` | `true` | Admins see the first-start notice until the recommended setup is applied or this key is false |
| `setup_reminder_days` | `7` | Days before an admin who has not finished the first-start setup is reminded again; `0` = never remind |
| `apply_recommended_on_start` | `false` | Apply `recommended all` on the next start, then reset to false |
| `admin_tiers.enabled` | `false` | Segment admin capabilities by tier. False means `zn.admin` grants every admin capability |
| `console_control` | `"full"` | What the server console may do with `/zn config`: `full`, `toggles` (list, enable, disable, read) or `off` |
| `colorblind_default` | `false` | Default colorblind palette preference before per-player overrides |
| `dialog_max_row_width` | `600` | Widest row of buttons in vanilla dialogs, in screen pixels. Buttons grow to fit their label up to this limit: 600 fits GUI Scale 3 on 1920x1080, use 460 if your players play at GUI Scale 4. A value that still does not fit shows `see tooltip` (or the number of entries) on the button and the whole value in the tooltip |
| `guide.*` | see [Player guide](guide.md) | In-game guide: `enabled`, `mode`, `offer_on_first_join`, `offer_delay_ticks`, `book.lock`, `book.remove_when_finished`, `book.max_requests`, `book.cooldown_seconds` |
| `updater.check-on-boot` | `true` | Run the update check on boot |
| `updater.repository` | `Zaynr-Ecosystem/Zelly-s-Nexus` | GitHub repository (`owner/name`) whose tags are checked |
| `privacy.pii.enabled` | `true` | Looks for e-mail, phone, card and address in text players type. See [privacy](privacy.md) |
| `privacy.pii.warn` | `true` | Shows a line on text inputs telling players not to type personal data |
| `privacy.pii.text-mode` | `mask` | Dialog, form and command text with personal data: `warn`, `mask` or `block` |
| `privacy.pii.chat-mode` | `warn` | Public chat with personal data: `warn`, `mask` or `block` |
| `privacy.pii.screen-commands` | `true` | Also screen the commands that store text |
| `privacy.pii.detect-email` | `true` | Detect e-mail addresses, also written as name (at) site dot com |
| `privacy.pii.detect-phone` | `true` | Detect phone numbers; coordinates, dates and item counts are not |
| `privacy.pii.detect-card` | `true` | Detect card numbers (13 to 19 digits that pass the card check) |
| `privacy.pii.detect-address` | `true` | Detect street addresses |
| `privacy.pii.min-phone-digits` | `7` | A number with fewer digits is never a phone number (6 to 12) |
| `privacy.ip-retention-days` | `90` | Stored IP addresses are removed after this many days; `0` keeps them forever. See [privacy](privacy.md) |
| `privacy.login-history-days` | `90` | Login-history lines of auth accounts older than this are removed; `0` keeps them |
| `privacy.ban-history-days` | `0` | Kicks, lifts and ended bans older than this are removed from the ban history; `0` keeps them |
| `privacy.audit-days` | `365` | Admin access logs and personal-data filter logs older than this are deleted; `0` keeps them |
| `mydata.export-enabled` | `true` | Players can write a copy of their own data with `/zn mydata export` |
| `mydata.export-cooldown-seconds` | `60` | Seconds a player waits between two exports |
| `network.update-checks` | `true` | Allow every check for a newer release. See [privacy](privacy.md#outgoing-network-calls) |
| `network.mojang-lookup` | `true` | Allow asking `api.mojang.com` whether a joining name is a premium account |
| `network.metrics-enabled` | `true` | Allow the anonymous usage statistics sent to `bstats.org` (applies after a restart) |
| `privacy.keep-active-bans` | `true` | `/zn data delete` keeps the record of a ban still in force |
| `theme.prefix` | `<#C3A6FF>[ZN]</#C3A6FF>` | MiniMessage prefix on every chat reply; `""` hides it |
| `theme.colors.<role>` | see below | Hex colours (`#RRGGBB`) shared by chat messages and dialogs |
| `theme.tones.<tone>` | `info`, `muted`, `error`, `accent`, `muted` | Colour of the `info`, `hint`, `error`, `title` and `entry` message tones (a role name or a hex) |
| `theme.values.color` / `error_color` | `highlight` | Colour of values (names, numbers) inserted into a message |
| `theme.symbols.on` / `off` / `colorblind_on` / `colorblind_off` | `✔` `✖` `◆` `◇` | State symbols on toggle buttons |
| `logs.file-enabled` | `true` | Write the plugin log to `logs/nexus-<date>.log`, one file per day |
| `logs.retention-days` | `14` | Daily logs older than this are deleted on start; `0` keeps them all |
| `auto_reload.enabled` | `true` | Hot-reloads configuration files automatically when edited on disk |
| `auto_reload.check_interval_seconds` | `3` | File watcher check polling interval |
| `auto_reload.notify_admins` | `true` | Broadcast reload notices to administrators |
| `unsafe_defaults_notified` | absent | Marker written after the one-time console line about unsafe settings |
| `recommended_config_applied` | absent | Marker written after `recommended config` succeeds |
| `recommended_modules_applied` | absent | Marker written after `recommended modules` succeeds |
| `recommended_<module>_applied` | absent | Marker written after the recommended setup of that module succeeds |

Theme colour roles and defaults (pastel retro palette): `text` `#F2F2F2`, `muted` `#B0B0B8`, `dim` `#777780`, `info` `#8FD3FF`, `success` `#8FEDB7`, `warning` `#FFE08A`, `error` `#FF8A8A`, `highlight` `#FFB38A`, `accent` `#C3A6FF`, `accent2` `#FF9ECF`, `shadow` `#4F7FC4`, `colorblind_on` `#56B4E9`, `colorblind_off` `#E69F00`. Changes apply on `/zn reload`.

Paper dialogs are the native menu interface for Java players, using `DialogAfterAction.NONE` with `ClickCallback.UNLIMITED_USES` (with per-player, per-action idempotency guards on destructive actions) and closing directly through `Audience#closeDialog()` without touching inventories. Dialogs are always used. Bedrock players receive Floodgate forms when Floodgate is present and `bedrock_forms` is true.

Settings for the optional client mod are described in the [community section](../community/server-settings.md).

### Dialog menus and search

These apply at once and are edited in `/zn config` > Global Settings. Recommended client setting: GUI Scale 3.

| Key | Default | Notes |
|---|---|---|
| `dialog.sprites` | `true` | Item picture before each button label in vanilla dialogs (clients 1.21.9 or newer) |
| `dialog.sprite_heads` | `true` | Player head on buttons that name a player |
| `dialog.sprite_min_protocol` | `773` | Clients below this protocol (known through ViaVersion) get no pictures; 773 is 1.21.9 |
| `dialog.button_width` | `220` | Width of grid buttons, 150 to 300 pixels. Every button of a screen has the same width; a row never passes `dialog_max_row_width` |
| `dialog.body_width` | `400` | Width of the text above the buttons, in pixels |
| `dialog.page_size` | `12` | Settings per page in the configuration editor |
| `dialog.text_max_length` | `256` | Most characters a text box accepts |
| `dialog.text_lines` | `4` | Visible lines of the MOTD, message and reason boxes |
| `dialog.colors.on` | `#55FF55` | Colour of switches that are on |
| `dialog.colors.off` | `#AAAAAA` | Colour of switches that are off |
| `dialog.colors.number` | `#55FFFF` | Colour of numbers on buttons |
| `dialog.colors.text` | `#FFFF55` | Colour of text values on buttons |
| `config_search.page_size` | `12` | Search results per page |
| `config_search.min_chars` | `2` | Characters needed before searching |
| `config_search.recent_size` | `6` | Changed settings remembered per admin until the restart; 0 turns it off |

### Safe defaults

New installs ship `auth.min-password-length: 8`, `auth.premium.proxy-trust: false`,
`inventory.inspector.allow-modification: false`, blank ban URLs and `language: en`. Nexus
never changes your values. If one of them is set weaker, the console says so once at start,
for example: `Unsafe settings still in use (nothing was changed): auth.min-password-length=4.`
Change it in `/zn config`.

### Module switches

| Key | Fresh install | After `/zn recommended modules` |
|---|---|---|
| `enabled` in `modules/accounts/auth/config.yml` | `true` | `true` |
| `enabled` in `modules/accounts/antibot/config.yml` | `true` | `true` |
| `enabled` in `modules/travel/toolkit/config.yml` | `true` | `true` |
| `enabled` in `modules/accounts/ban/config.yml` | `true` | `true` |
| `enabled` in `modules/community/join/config.yml` | `true` | `false` |
| `enabled` in `modules/community/chat/config.yml` | `true` | `false` |
| `enabled` in `modules/admin/inventory/config.yml` | `true` | `true` |
| `enabled` in `modules/community/clans/config.yml` | `true` | `true` |
| `enabled` in `modules/items/itemedit/config.yml` | `true` | `true` |
| `enabled` in `modules/items/kits/config.yml` | `true` | `true` |
| `enabled` in `modules/community/tab/config.yml` | `true` | `false` |
| `enabled` in `modules/admin/integrations/config.yml` | `true` | `true` |
| `enabled` in `modules/admin/updater/config.yml` | `true` | `false` |
| `enabled` in `modules/admin/debug/config.yml` | `true` | `false` |
| `enabled` in `modules/admin/servercontrol/config.yml` | `true` | `false` |
| `enabled` in `modules/community/motd/config.yml` | `true` | `false` |
| `enabled` in `modules/accounts/jail/config.yml` | `true` | `false` |
| `enabled` in `modules/travel/homes/config.yml` | `true` | `true` |
| `enabled` in `modules/travel/warps/config.yml` | `true` | `true` |
| `enabled` in `modules/travel/economy/config.yml` | `true` | `false` |

A switch applies at once. A disabled module still
registers its commands; using one explains that the module is disabled and shows both
ways out (edit its folder or turn it on in `/zn config`).

### More keys of config.yml

| Key | Default | Description |
|---|---|---|
| `guide.book.cooldown_seconds` | `300` | Wait between books |
| `guide.book.lock` | `true` | Locked guide book |
| `guide.book.max_requests` | `3` | Book requests allowed |
| `guide.book.remove_when_finished` | `true` | Remove the book when done |
| `guide.enabled` | `true` | Starter guide |
| `guide.mode` | `dialog` | Guide format |
| `guide.wiki_buttons` | `true` | Wiki buttons in the guide |
| `links.wiki-base` | `https://zaynr-ecosystem.github.io/` | Wiki address for the guide |
| `guide.offer_delay_ticks` | `100` | Delay before offering it |
| `guide.offer_on_first_join` | `true` | Offer it on first join |
| `links.wiki-admins` | `https://zaynr-ecosystem.github.io/nexus/admins/` | Admin wiki link |
| `links.wiki-players` | `https://zaynr-ecosystem.github.io/nexus/players/` | Player wiki link |
| `messages.delivery.kinds.cooldown` | `actionbar` | Where cooldowns show |
| `messages.delivery.kinds.denied` | `actionbar` | Where refusals show |
| `messages.delivery.kinds.error` | `chat` | Where errors show |
| `messages.delivery.kinds.info` | `chat` | Where information shows |
| `messages.delivery.kinds.notice` | `actionbar` | Where notices show |
| `messages.delivery.kinds.result` | `chat` | Where results show |
| `messages.delivery.overrides` | `{}` | Per message channel: `<message.key>: chat`, `actionbar`, `title` or `none` |
| `messages.delivery.throttle_ms` | `1500` | Pause between equal messages |
| `messages.delivery.title_times.fade_in` | `5` | Title fade-in |
| `messages.delivery.title_times.fade_out` | `10` | Title fade-out |
| `messages.delivery.title_times.stay` | `40` | Title stay |
| `screens.templates.ban` | multi-line text | Ban screen |
| `screens.templates.full` | multi-line text | Server full screen |
| `screens.templates.kick` | multi-line text | Kick screen |
| `screens.templates.maintenance` | multi-line text | Maintenance screen |
| `screens.templates.restart` | multi-line text | Restart screen |
| `screens.templates.stop` | multi-line text | Stop screen |
| `screens.templates.suspend` | multi-line text | Suspension screen |
| `screens.templates.tempban` | multi-line text | Temporary ban screen |
| `screens.templates.whitelist` | multi-line text | Whitelist screen |
| `theme.colors.accent` | `#C3A6FF` | Main accent colour |
| `theme.colors.accent2` | `#FF9ECF` | Second accent colour |
| `theme.colors.colorblind_off` | `#E69F00` | Colour-blind: off |
| `theme.colors.colorblind_on` | `#56B4E9` | Colour-blind: on |
| `theme.colors.dim` | `#777780` | Colour: faint text |
| `theme.colors.error` | `#FF8A8A` | Colour: error |
| `theme.colors.highlight` | `#FFB38A` | Colour: highlight |
| `theme.colors.info` | `#8FD3FF` | Colour: information |
| `theme.colors.muted` | `#B0B0B8` | Colour: secondary text |
| `theme.colors.shadow` | `#4F7FC4` | Colour: shadow |
| `theme.colors.success` | `#8FEDB7` | Colour: success |
| `theme.colors.text` | `#F2F2F2` | Colour: normal text |
| `theme.colors.warning` | `#FFE08A` | Colour: warning |
| `theme.symbols.colorblind_off` | `◇` | Colour-blind symbol: off |
| `theme.symbols.colorblind_on` | `◆` | Colour-blind symbol: on |
| `theme.symbols.off` | `✖` | Symbol for off |
| `theme.symbols.on` | `✔` | Symbol for on |
| `theme.tones.entry` | `muted` | Tone of list entries |
| `theme.tones.error` | `error` | Tone of errors |
| `theme.tones.hint` | `muted` | Tone of hints |
| `theme.tones.info` | `info` | Tone of information |
| `theme.tones.title` | `accent` | Tone of titles |
| `theme.values.color` | `highlight` | Colour of values |
| `theme.values.error_color` | `highlight` | Colour of values in errors |

## Control from the console

Read this before you need it: if a setting stops everybody from joining, the console can still fix it, with no menu and no player online.

| Command | What it does |
|---|---|
| `/zn config modules` | Lists every module and whether it is on |
| `/zn config disable <module>` | Turns a module off at once |
| `/zn config enable <module>` | Turns a module on at once |
| `/zn config get <module> [setting]` | Shows one setting, or all of them |
| `/zn config set <module> <setting> <value>` | Changes one setting and applies it |

Use `core` as the module name for the settings of `config.yml`. Example, when nobody can log in: `zn config disable auth`.

Players with the admin permission can use the same commands. `console_control` limits only the console. What you see as a result: one chat or console line per change, and the new value in the module file.

Each module menu also has **What is this?**, which explains the module, its command and an example.

## modules/accounts/auth/config.yml

| Key | Default | Notes |
|---|---|---|
| `enabled` | `false` | Module switch; applies at once |
| `session-hours` | `12` | Session memory duration |
| `max-accounts-per-ip` | `3` | Account limit per address; only accounts whose address is still stored count (`privacy.ip-retention-days`) |
| `min-password-length` | `8` | Minimum password length; 8 or more recommended |
| `max-password-length` | `64` | Maximum password length |
| `max-failed-attempts` | `5` | Failed attempts before lockout |
| `lockout-seconds` | `60` | Lockout duration |
| `form-delay-ticks` | `20` | Delay before the auth form opens |
| `auto-login-bedrock` | `true` | Auto-login verified Floodgate Bedrock accounts (requires Geyser `auth-type: floodgate`, matching `key.pem`, and `send-floodgate-data: true` on proxies); offline/unverified clients still require Nexus password |
| `auto-register-bedrock` | `true` | Auto-create Nexus accounts on first join for verified Floodgate Bedrock sessions when `auto-login-bedrock` is enabled |
| `auto-login-premium` | `true` | Auto-login verified Mojang premium accounts |
| `auto-register-premium` | `true` | Auto-create Nexus accounts on first join for verified online-mode Mojang premium players when `auto-login-premium` is enabled |
| `require-password-for-staff` | `true` | Require manual password authentication for operators (`op`) and staff (`zn.admin`, `zn.auth.admin`) even when Bedrock or Premium auto-login is enabled |
| `mojang.negative-cache-seconds` | `60` | Negative Mojang lookup cache TTL in seconds |
| `premium.proxy-trust` | `true` | Trust forwarded Velocity/BungeeCord UUID verification when configured |
| `premium.direct-verification` | `true` | Verify premium accounts directly via Mojang session checks (default kept `true` pending live Mojang online-mode playtest step 7; a change applies at once) |
| `premium.name-protection` | `kick` | Handling for unverified connections using a premium name (`kick` or `password`) |
| `premium.fail-closed` | `true` | Deny auto-login if premium verification cannot complete |
| `bedrock.linked-accounts` | `true` | Allow Floodgate-linked accounts to auto-login via their Bedrock link |
| `isolated-world.enabled` | `true` | Confine unauthenticated players in an isolated void auth world |
| `isolated-world.name` | `"nexus_auth"` | Isolated auth world name (created at boot; not reloaded dynamically on Folia) |
| `login-timeout-seconds` | `60` | Seconds before an unauthenticated player is kicked |
| `security-effects.blindness` | `true` | Apply blindness while unauthenticated |
| `security-effects.slowness` | `true` | Apply slowness while unauthenticated |
| `security-effects.invulnerability` | `true` | Protect unauthenticated players from damage |
| `security-effects.mute-chat` | `true` | Block chat messages from unauthenticated players before login |
| `allowed-commands` | `[/zn auth, /zn help]` | Command prefixes allowed before login (supports multi-word commands alongside `/zn auth` and `/zn help`) |
| `mojang.timeout-seconds` | `4` | Premium verification timeout |
| `mojang.cache-seconds` | `3600` | Premium verification cache |

## modules/accounts/antibot/config.yml

| Key | Default | Notes |
|---|---|---|
| `enabled` | `false` | Module switch; applies at once |
| `window-seconds` | `10` | Rate-limit window per address |
| `max-joins-per-window` | `4` | Connections allowed per window |
| `attack-mode.auto-enable` | `true` | Automatically enable attack mode when global join spikes hit the threshold |
| `attack-mode.threshold` | `8` | Joins-per-window threshold that triggers automatic attack mode |
| `attack-mode.duration-seconds` | `60` | Duration in seconds that automatic attack mode remains active |
| `checks.require-ping` | `false` | Require a recent server-list ping from the IP before accepting login |
| `checks.alert-staff` | `true` | Notify online staff (`zn.antibot.admin`) when attack mode triggers |

## modules/travel/toolkit/config.yml

| Key | Default | Notes |
|---|---|---|
| `enabled` | `false` | Module switch; applies at once |
| `back.open-to-all` | `true` | `true`: every player can use `/zn back`; `false`: only operators (permission `zn.teleport.back`). A change applies on reload |
| `near-radius` | `100` | Radius of the "near" player list |
| `burn-ticks` | `100` | Burn duration applied by the burn action |
| `tpa-timeout-seconds` | `120` | Teleport request timeout |
| `teleport.warmup-seconds` | `3` | Warmup delay in seconds before spawn, back, and random teleports (`zn.toolkit.bypass.warmup` skips it) |
| `teleport.cancel-on-move` | `true` | Cancel pending toolkit teleport warmup when the player moves blocks |
| `teleport.cancel-on-damage` | `true` | Cancel pending toolkit teleport warmup when the player takes damage |
| `spawn.on-first-join` | `true` | Teleport players to the saved spawn on their first join |
| `spawn.on-death` | `false` | Set player respawn location to the saved spawn on death |
| `back.save-on-death` | `true` | Save the death location for `/zn back` |
| `back.cooldown-seconds` | `10` | Cooldown in seconds between `/zn back` uses (`zn.toolkit.bypass.cooldown` skips it) |
| `rtp.rtp-min` | `-1000` | Minimum coordinate in blocks for `/zn rtp`; updated and persisted with `/zn settpr` |
| `rtp.rtp-max` | `1000` | Maximum coordinate in blocks for `/zn rtp`; updated and persisted with `/zn settpr` |
| `rtp.cooldown-seconds` | `60` | Cooldown in seconds between `/zn rtp` uses (`zn.toolkit.bypass.cooldown` skips it) |

## Message delivery

Each chat message of Nexus can be shown in chat, in the action bar, as a title, or hidden.
Change it in Administration > Message Delivery, with `/zn messages delivery` (permission
`zn.messages.admin`), or in `config.yml` under `messages.delivery`.

| Kind | Examples | Recommended channel |
| --- | --- | --- |
| `denied` | no permission, chat or commands blocked in jail | action bar |
| `notice` | going AFK, muted reminder | action bar |
| `cooldown` | teleport warmup, cancelled teleport, cooldowns | action bar |
| `result` | home saved, payment sent | chat |
| `error` | player not found, invalid value | chat |
| `info` | help, usage lines, lists, status | chat |

- A message of more than one line always stays in chat, unless it is hidden. Clickable messages stay in chat.
- The console always reads chat.
- `throttle_ms` (default `1500`): the same action bar or title message is shown to a player at most once in that time. `0` turns the limit off.
- `title_times`: `fade_in`, `stay` and `fade_out` in ticks (20 ticks are 1 second). The message is the subtitle.
- The restart and stop countdown keeps its own chat, title and action bar switches in the ServerControl module.

One message can differ from its kind. Use its language key, for example to show the home cooldown in chat:

```yaml
messages:
  delivery:
    overrides:
      homes:
        cooldown: "chat"
```

In the menu (Message Delivery > Per Message) each message button shows the start of the message and its channel; the tooltip has the whole text and says whether the channel comes from the kind or from your own choice.

Command form: `/zn messages delivery homes.cooldown chat`, and `/zn messages delivery homes.cooldown default` to follow the kind again.

## Risky settings

These can weaken security or change player property. All are configurable and ship with the safe value.
Recommended (`/zn recommended` for the module) writes the safe value back when yours is weaker, and `/zn recommended undo` restores it.

| Setting | Safe default | Risk when changed | Recommended |
| --- | --- | --- | --- |
| `auth.min-password-length` | `8` | short passwords are easy to guess | raises it to 8 if lower |
| `auth.premium.proxy-trust` | `false` | a badly configured proxy can let someone impersonate an account | sets `false` |
| `inventory.inspector.allow-modification` | `false` | staff can change player inventories while inspecting | sets `false` |
| Fresh install modules | every module on | a module changes what players see | turns the recommended modules on |
| `trades` module | off | players move items and money between each other | not turned on |

## modules/travel/homes/config.yml

| Key | Default | Notes |
|---|---|---|
| `default-max-homes` | `3` | Homes a player may set without permission overrides |
| `warmup-seconds` | `3` | Seconds of particle warmup before the teleport |
| `cooldown-seconds` | `5` | Seconds between home teleports; `zn.homes.bypass.cooldown` skips it |
| `cancel-on-move` | `true` | Moving horizontally during the warmup cancels it; turning the head does not |
| `cancel-on-damage` | `true` | Taking damage during the warmup cancels it |

## modules/accounts/ban/config.yml

| Key | Default | Notes |
|---|---|---|
| `enabled` | `true` | Module switch; applies at once |
| `server-name` | `"the server"` | Server name shown as `<server>` on every disconnect screen |
| `default-suspend-duration` | `"7d"` | Duration applied by `/zn suspend` when none is given (`s`, `m`, `h`, `d`, `w` or `perm`) |

## modules/community/join/config.yml

| Key | Default | Notes |
|---|---|---|
| `enabled` | `false` | Module switch; applies at once |
| `title-fade.fade-in` | `10` | Title fade-in in ticks |
| `title-fade.stay` | `80` | Title stay in ticks |
| `title-fade.fade-out` | `10` | Title fade-out in ticks |
| `chat.enabled` | `true` | First-join, join and quit chat messages |
| `chat.use-lang-format` | `true` | Use the polished lines from the language files (`join.format.*`, EN/ES); a public group overrides them |
| `chat.vanilla-passthrough` | `false` | Keep the vanilla join/quit line and send no Nexus line |
| `chat.events.first-join / join / quit` | `true` | Per-event switch; `false` hides both the Nexus and the vanilla line |
| `chat.colors.symbol-first-join / symbol-join / symbol-quit` | `#FFD166` / `#7FD18B` / `#E57373` | Colour of the `<symbol>` part (hex or name) |
| `chat.colors.name / verb / extra` | `#FFFFFF` / `#B8B8C8` / `#6E6E7E` | Colours of `<name>`, `<verb>` and `<extra>` |
| `chat.public.first-join` | `[]` | Public chat message list for `first-join` |
| `chat.public.join` | `[]` | Public chat message list for `join` |
| `chat.public.quit` | `[]` | Public chat message list for `quit` |
| `chat.private.first-join` | `[]` | Private chat message list for `first-join` |
| `chat.private.join` | `[]` | Private chat message list for `join` |
| `chat.private.quit` | `[]` | Private chat message list for `quit` |
| `title.enabled` | `false` | Screen titles |
| `title.public.first-join` | `[]` | Public title list for `first-join` |
| `title.public.join` | `[]` | Public title list for `join` |
| `title.public.quit` | `[]` | Public title list for `quit` |
| `title.private.first-join` | `[]` | Private title list for `first-join` |
| `title.private.join` | `[]` | Private title list for `join` |
| `title.private.quit` | `[]` | Private title list for `quit` |
| `actionbar.enabled` | `false` | Action-bar lines |
| `actionbar.public.first-join` | `[]` | Public action-bar list for `first-join` |
| `actionbar.public.join` | `[]` | Public action-bar list for `join` |
| `actionbar.public.quit` | `[]` | Public action-bar list for `quit` |
| `actionbar.private.first-join` | `[]` | Private action-bar list for `first-join` |
| `actionbar.private.join` | `[]` | Private action-bar list for `join` |
| `actionbar.private.quit` | `[]` | Private action-bar list for `quit` |
| `sound.enabled` | `false` | Join and quit sounds |
| `sound.public.first-join` | `[]` | Public sound list for `first-join` |
| `sound.public.join` | `[]` | Public sound list for `join` |
| `sound.public.quit` | `[]` | Public sound list for `quit` |
| `sound.private.first-join` | `[]` | Private sound list for `first-join` |
| `sound.private.join` | `[]` | Private sound list for `join` |
| `sound.private.quit` | `[]` | Private sound list for `quit` |

`<event>` is `first-join`, `join` or `quit`. Every entry sets a `priority` and can set
an optional `permission`; message entries use `messages` (a list), title entries use
`title` and `subtitle`, and sound entries use `sound`, `volume` and `pitch`.
Placeholders: `<player>`, `<displayname>`, `<world>`, `<online>` and `<uniquejoins>`
(the counter kept in `join-stats.yml`).

## modules/community/chat/config.yml

### Channels

| Key | Default | Notes |
|---|---|---|
| `enabled` | `false` | Module switch; applies at once |
| `channels.default-channel` | `local` | Default channel for players |
| `channels.local-radius` | `100` | Radius of local chat |
| `channels.shout-prefix` | `!` | Prefix that sends a message to the whole server |
| `channels.shout-permission` | `zn.chat.shout` | Permission node enforced for the `!` shout prefix and `/zn chat shout` (falls back to `zn.chat.shout`) |

### Formatting

| Key | Default | Notes |
|---|---|---|
| `formatting.local-format` | gray `[L]` prefix/name/suffix: message | MiniMessage format for local chat |
| `formatting.global-format` | gold `[G]` prefix/name/suffix: message | MiniMessage format for global chat |
| `formatting.player-hover` | 6 lines (name, rank, ping, world, blank, hint) | Tooltip on player names |
| `formatting.player-click.action` | `SUGGEST_COMMAND` | Click action on player names |
| `formatting.player-click.value` | `/msg <player>` | Click action value |
| `formatting.groups.admin.priority` | `100` | Group priority |
| `formatting.groups.admin.permission` | `zn.chat.group.admin` | Group permission |
| `formatting.groups.admin.local-format` / `global-format` | admin formats | Group chat formats |
| `formatting.groups.admin.player-hover` | 6 lines | Group tooltip |
| `formatting.groups.admin.player-click.action` / `value` | `SUGGEST_COMMAND` / `/msg <player>` | Group click action |
| `formatting.groups.mod.priority` / `permission` | `80` / `zn.chat.group.mod` | Mod group |
| `formatting.groups.mod.local-format` / `global-format` | mod formats | Mod group formats |
| `formatting.groups.vip.priority` / `permission` | `50` / `zn.chat.group.vip` | VIP group |
| `formatting.groups.vip.local-format` / `global-format` | vip formats | VIP group formats |
| `formatting.groups.admin.global-format` | admin global format | Admin global chat format |
| `formatting.groups.admin.player-click.value` | `/msg <player> ` | Admin click action value |
| `formatting.groups.mod.permission` | `zn.chat.group.mod` | Mod group permission |
| `formatting.groups.mod.global-format` | mod global format | Mod global chat format |
| `formatting.groups.vip.permission` | `zn.chat.group.vip` | VIP group permission |
| `formatting.groups.vip.global-format` | vip global format | VIP global chat format |

### Placeholders

| Key | Default | Notes |
|---|---|---|
| `placeholders.item.enabled` | `true` | `[item]` and `[i]` |
| `placeholders.inventory.enabled` | `true` | `[inv]` |
| `placeholders.inventory.format` | gold `[Inventory]` | Inventory placeholder format |
| `placeholders.inventory.hover` | Click to inspect inventory | Hover text |
| `placeholders.inventory.command` | `/zn inventory see <player>` | Click command |
| `placeholders.enderchest.enabled` | `true` | `[ender]` |
| `placeholders.enderchest.format` | light purple `[EnderChest]` | Ender chest placeholder format |
| `placeholders.enderchest.hover` | Click to inspect ender chest | Hover text |
| `placeholders.enderchest.command` | `/zn inventory endersee <player>` | Click command |

### Mentions

| Key | Default | Notes |
|---|---|---|
| `mentions.enabled` | `true` | Player mentions |
| `mentions.format` | yellow bold `@target` | Mention format |
| `mentions.sound.enabled` | `true` | Sound on mention |
| `mentions.sound.type` | `block.note_block.bell` | Sound type |
| `mentions.sound.volume` | `1.0` | Sound volume |
| `mentions.sound.pitch` | `1.5` | Sound pitch |
| `mentions.actionbar.enabled` | `true` | Action bar notification |
| `mentions.actionbar.message` | mentioned-you message | Notification text |

### Moderation

| Key | Default | Notes |
|---|---|---|
| `moderation.cooldown-seconds` | `1.5` | Chat cooldown |
| `moderation.cooldown-bypass-permission` | `zn.chat.bypass.cooldown` | Bypass permission |
| `moderation.anti-duplicate.enabled` | `true` | Block repeated messages |
| `moderation.anti-caps.enabled` | `true` | Block excessive caps |
| `moderation.anti-caps.min-message-length` | `6` | Minimum length for the caps check |
| `moderation.anti-caps.max-caps-percent` | `60` | Maximum share of capital letters |
| `moderation.swear-filter.enabled` | `false` | Swear filter |
| `moderation.swear-filter.block-message` | `false` | Block instead of censoring |
| `moderation.swear-filter.censor-replacement` | `****` | Censoring replacement |
| `moderation.swear-filter.blocked-words` | `[]` | Blocked word list |

### Announcements

| Key | Default | Notes |
|---|---|---|
| `announcements.enabled` | `false` | Scheduled announcements |
| `announcements.interval-seconds` | `180` | Interval between announcements |
| `announcements.prefix` | Nexus prefix | Announcement prefix |
| `announcements.messages` | 3 lines | Rotating messages |

### Death

| Key | Default | Notes |
|---|---|---|
| `death.show-coordinates` | `false` | Include death coordinates in player death announcements |

## modules/community/clans/config.yml

| Key | Default | Notes |
|---|---|---|
| `enabled` | `false` | Module switch; applies at once |
| `invite-seconds` | `120` | Invitation validity |
| `naming.min-name-length` | `3` | Minimum clan name length enforced on create and rename |
| `naming.max-name-length` | `32` | Maximum clan name length |
| `naming.max-tag-length` | `0` | Letters of the clan name shown in the TAB list; `0` shows it whole |
| `naming.default-color` | `gold` | Tag colour of clans without their own colour: a colour name or `#RRGGBB` |
| `membership.max-members` | `10` | Maximum members per clan enforced on invite and accept |
| `membership.creation-cost` | `0` | Money charged to create a clan, paid from the Nexus economy; `0` = free. Not charged while the economy module is off |
| `gameplay.friendly-fire-default` | `false` | Default friendly fire state |
| `gameplay.home-warmup-seconds` | `3` | Warmup delay in seconds before `/zn clans home` teleports (`zn.toolkit.bypass.warmup` skips it) |
| `gameplay.max-allies` | `3` | Maximum allied clans allowed per clan on `ally add` |
| `gameplay.max-rivals` | `5` | Maximum rival clans allowed per clan on `rival add` |

## modules/admin/inventory/config.yml

| Key | Default | Notes |
|---|---|---|
| `enabled` | `true` | Module switch; applies at once |
| `rollback.save-on-death` | `true` | Save an automatic in-memory inventory snapshot when a player dies |
| `rollback.save-on-disconnect` | `true` | Save an automatic in-memory inventory snapshot when a player disconnects |
| `rollback.max-snapshots-per-player` | `20` | Maximum in-memory snapshots retained per player |
| `rollback.retention-days` | `7` | Maximum age in days before in-memory snapshots are pruned |
| `inspector.allow-modification` | `true` | Allow taking or placing items inside `/zn inventory see` and `/zn inventory endersee` views |

## modules/items/kits/config.yml

| Key | Default | Notes |
|---|---|---|
| `enabled` | `true` | Module switch; applies at once |
| `enchantments.allow-over-max-level` | `false` | `true` lets a kit enchantment go above the vanilla maximum level (up to 255); `false` keeps the vanilla maximum |
| `enchantments.allow-any-item` | `false` | `true` lets an enchantment go on any item (for example Sharpness on a pickaxe); `false` only on items it is valid for |
| `first-join-give` | `true` | `true` hands kits marked "first join" to a player the first time they ever join; `false` means those kits are only claimed by hand |

Both enchantment options and `first-join-give` are also in the config editor (Admin hub > Config editor > Kits).

## modules/items/itemedit/config.yml

| Key | Default | Notes |
|---|---|---|
| `enabled` | `true` | Module switch; applies at once |
| `lore-lines` | `8` | Maximum lore lines |
| `limits.max-name-length` | `64` | Maximum character length enforced on custom item names |
| `limits.max-lore-line-length` | `128` | Maximum character length enforced per item lore line |
| `formatting.allow-color-codes` | `true` | Allow legacy `&` and section color codes in item names and lore |
| `formatting.allow-minimessage` | `true` | Allow MiniMessage tags in item names and lore |
| `economy.repair-cost` | `0` | XP levels deducted by `/zn repair` when the sender lacks `zn.admin` (`0` for free) |

## modules/community/tab/config.yml

| Key | Default | Notes |
|---|---|---|
| `enabled` | `false` | Module switch; applies at once |
| `tablist.enabled` | `true` | Enable or disable the tablist header and footer renderer |
| `tablist.update-interval-ticks` | `20` | Refresh interval in server ticks for the tablist and header/footer |
| `tablist.colorize-ping` | `true` | Colorize the `<ping>` placeholder based on player latency |
| `tablist.nametag-color-admin` | `""` | Name tag colour of admins above the head and in chat (a Minecraft colour name such as `red` or `gold`); empty = no colour |
| `tablist.nametag-color-default` | `""` | Name tag colour of everyone else (a Minecraft colour name such as `gray`); empty = no colour |
| `tablist.header` | 2 lines | Configured MiniMessage header lines rendered above the player list |
| `tablist.footer` | 2 lines | Configured MiniMessage footer lines rendered below the player list |
| `bossbar.duration-ticks` | `200` | Display duration in ticks for `/zn tab bossbar <text>` announcements |
| `bossbar.color` | `BLUE` | Boss bar color used by `/zn tab bossbar <text>` |
| `bossbar.overlay` | `PROGRESS` | Boss bar overlay style used by `/zn tab bossbar <text>` |

## modules/admin/debug/config.yml

| Key | Default | Notes |
|---|---|---|
| `enabled` | `false` | Module switch; applies at once. Hidden commands stay registered |

## modules/admin/integrations/config.yml

| Key | Default | Notes |
|---|---|---|
| `enabled` | `false` | Module switch; applies at once |

## modules/admin/updater/config.yml

| Key | Default | Notes |
|---|---|---|
| `enabled` | `false` | Module switch; applies at once. The update check is controlled by `check-on-boot` |
| `check-on-boot` | `true` | Run the GitHub tag check asynchronously at boot when the module is enabled |

## modules/admin/servercontrol/config.yml

| Key | Default | Notes |
|---|---|---|
| `enabled` | `false` | Module switch; applies at once |
| `default-delay-seconds` | `30` | Default countdown delay before stopping or restarting |
| `broadcast.chat` | `true` | Broadcast countdown notifications to public chat |
| `broadcast.title` | `true` | Display title and subtitle countdown alerts |
| `broadcast.actionbar` | `true` | Send action bar ticker alerts |
| `broadcast.bossbar` | `true` | Render countdown progress on a boss bar |
| `broadcast.bossbar-color` | `red` | Countdown boss bar colour: pink, blue, red, green, yellow, purple or white |
| `restart_eta_seconds` | `60` | Seconds shown as `<eta>` on the restart disconnect screen |
| `restart-script` | `start.sh` | Script started after the server shuts down on `/zn servercontrol restart` (empty = `start.bat` on Windows, `start.sh` elsewhere; if missing, the `spigot.yml` restart script; if none exists, the server just stops) |

## modules/community/motd/config.yml

| Key | Default | Notes |
|---|---|---|
| `enabled` | `false` | Module switch; applies at once |
| `line-1` | `<gold><bold>Zelly's Nexus</bold></gold> <dark_gray>\| <yellow>Survival Server</yellow>` | Top line of the multiplayer server list MOTD |
| `line-2` | `<gray>Welcome to our server!</gray>` | Bottom line of the multiplayer server list MOTD |
| `icon-file` | `server-icon.png` | 64x64 PNG server icon located in `modules/community/motd/icons/` |
| `presets.maintenance.line-1` | `<red><bold>Server Maintenance</bold></red>` | Line 1 for the `maintenance` preset (`presets.maintenance`) |
| `presets.maintenance.line-2` | `<gray>We are currently updating. Back soon!</gray>` | Line 2 for the `maintenance` preset |
| `presets.event.line-1` | `<gold><bold>Special Weekend Event!</bold></gold>` | Line 1 for the `event` preset (`presets.event`) |
| `presets.event.line-2` | `<yellow>Double XP active right now! Join in!</yellow>` | Line 2 for the `event` preset |

## modules/accounts/jail/config.yml

| Key | Default | Notes |
|---|---|---|
| `enabled` | `false` | Module switch; applies at once |
| `default-duration` | `15m` | Default sentence duration if unspecified |
| `blocked-commands` | `[/spawn, /home, /homes, /warp, /warps, /tp, /tpa, /tpaccept, /pay, /msg, /tell, /r]` | Commands restricted while jailed |
| `block-chat` | `true` | Disallow chat and messages while jailed |
| `release-to-previous-location` | `true` | Teleport back to pre-imprisonment location when released |

## modules/travel/homes/config.yml

| Key | Default | Notes |
|---|---|---|
| `enabled` | `false` | Module switch; applies at once |
| `default-max-homes` | `3` | Base maximum home count without permissions |
| `warmup-seconds` | `3` | Teleportation warmup delay |
| `cooldown-seconds` | `5` | Cooldown period between home teleports |
| `cancel-on-move` | `true` | Cancel teleportation if player moves |
| `cancel-on-damage` | `true` | Cancel teleportation if player takes damage |

## modules/travel/warps/config.yml

| Key | Default | Notes |
|---|---|---|
| `enabled` | `false` | Module switch; applies at once |
| `warmup-seconds` | `3` | Teleportation warmup delay |
| `cancel-on-move` | `true` | Cancel teleportation if player moves |
| `cancel-on-damage` | `true` | Cancel teleportation if player takes damage |
| `per-warp-permission` | `false` | Require `zn.warps.<warp>` rather than global `zn.warps.use` |

## Language files

Translations ship inside the jar and are not data-folder files. `language` selects `en`
or `es`; a key missing in the active language falls back to English, and a language that
fails to load falls back to English entirely. `/zn reload` applies language changes
immediately.

## Data folder

```
plugins/ZellysNexus/
  config.yml                global settings, copied from the jar on first start
  modules/<group>/<module>/ one config.yml per module, copied on first start when missing
  lang/                     translations_en.yml, translations_es.yml (edit a line to override it; delete the file to regenerate)
  data/<group>/<module>/    player and server data of that module
  logs/                     nexus-<date>.log, debug/ (debug reports), audit/ (auth access audit)
  backups/                  timestamped copies taken before every migration
```

`<group>` is the folder of the module group (see [Module groups](modules.md#module-groups)): `accounts`, `community`, `travel`, `items` or `admin`. Examples: `modules/accounts/auth/config.yml`, `data/accounts/auth/auth.yml`, `data/community/clans/clans.yml`, `data/travel/homes/homes.yml`, `data/travel/economy/balances.yml`, `data/items/itemedit/items.yml`.
No database is used: every store is a UTF-8 YAML file.

## Sensitive auth data

Passwords, PIN, recovery codes and admin reset codes are stored as bcrypt hashes; a code is never written to a log. The TOTP secret
is encrypted (AES-256-GCM) with a key in `data/accounts/auth/secret.key`. The file is created readable by its owner only and is never copied into the backups in `backups/`, nor exported; restoring a backup therefore needs the server's own `secret.key`.
To read them an admin needs the access code:

| Command | What it does | Example |
|---|---|---|
| `/zn authdata setcode <code>` | Creates the admin access code (once) | `/zn authdata setcode 482913` |
| `/zn authdata changecode <old> <new>` | Changes it | `/zn authdata changecode 482913 771204` |
| `/zn authdata view <player> <code>` | Shows 2FA, PIN and recovery code status (never a code) | `/zn authdata view Steve 482913` |

The same lookup is in `/zn auth` as the **Sensitive data** button (permission `zn.auth.admin`). Every attempt is written to
`logs/audit/auth-access-<date>.log`; codes and secrets never reach any log. Options in `modules/accounts/auth/config.yml`:
`admin-access.min-code-length` (6), `admin-access.max-attempts` (3), `admin-access.lockout-seconds` (300).
