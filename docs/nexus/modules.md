# Modules

Zelly's Nexus is modular: every feature is a module that can be enabled or disabled
independently, and all modules are reached strictly through `/zn <module> <action>`.

- **The module list.** 21 modules live in individual folders (`modules/<group>/<module>/config.yml`): `auth`,
  `antibot`, `toolkit`, `ban`, `join`, `chat`, `inventory`, `clans`, `itemedit`, `kits`, `tab`,
  `integrations`, `updater`, `debug`, `servercontrol`, `motd`, `jail`,
  `homes`, `warps`, `economy`, and `trades` (a fresh install turns every module on; `/zn recommended modules` turns on `auth`, `antibot`, `ban`, `inventory`, `clans`, `itemedit`, `toolkit`, `homes`, `warps` and `integrations` (never `motd`, `tab`, `join` or `chat`, which change what players see), and a single module is switched in `/zn config`).
- **Where settings live.** Global settings are in `config.yml`; per-module settings are in
  `modules/<group>/<module>/config.yml` in the plugin data folder. Default templates for all 21
  modules ship in the jar and are copied on first start when missing.
- **Switches apply at once.** Changing an `enabled` value in `/zn config` turns the module on or off
  without a restart; after editing the file by hand, run `/zn reload`.
- **Boot report.** On enable, the plugin loads modules in an ordered sequence. Each module
  ends up LOADED, DISABLED, or FAILED, and the boot report prints the detected integrations,
  every module state, and a one-line summary.
- **Routes.** Every module is reached strictly as `/zn <module>` with no short module aliases (`auth`, `antibot`, `toolkit`, `chat`, `inventory`, `clans`, `itemedit`, `tab`, `integrations`, `updater`, `debug`, `servercontrol`, `motd`, `jail`, `homes`, `warps`, plus `/zn trade` for the `trades` module and `/zn ban` routing to toolkit's ban actions). All commands live strictly under `/zn`.
- **Menu order.** The user menu lists modules in a fixed order with dynamic badges and
  permissions gating. All menus render as Paper dialogs or Bedrock Floodgate forms
  (sending `cmd.dialogs_unavailable` to direct players to `/zn` commands when dialogs are
  unavailable; container views exist strictly for `/zn inventory see` and `/zn inventory endersee`).
- **Login gate.** While the auth module is loaded, unauthenticated players are blocked
  from movement, block breaking and placing, interaction, chat, item drops and pickups,
  damage, and inventory clicks, and from every command except `/zn`, `/zn menu`,
  `/zn help`, `/zn auth`, and `allowed-commands`.
  If the auth module fails to load, joins are refused until the next restart.
- **Translations.** `language` accepts `en` or `es`; missing keys fall back to English,
  and a language that fails to load falls back to English entirely.
- **Public API.** The plugin registers `NexusApi` as a Bukkit service, exposing the
  version, language, dialog state, and registration of custom menu entries and
  subcommands for other plugins.

## Module groups

Modules are shown in five groups everywhere: the console start list, `/zn modules`, the menus, the config editor and the folders on disk. Each group is one folder under `modules/` (settings) and `data/` (data files).

<!-- zp-groups:start -->

### Accounts & Safety

Folder: `modules/accounts/` (settings), `data/accounts/` (data).

| Module | What it does |
|---|---|
| [`auth`](modules/auth.md) | Make players register and log in with a password before they can play, and let them recover a lost account. |
| [`antibot`](modules/antibot.md) | Stop join floods: watch connections per IP, switch on panic mode and keep a list of blocked addresses. |
| [`ban`](modules/ban.md) | Ban, temp-ban, suspend or kick players and IPs, with a clear screen for the sanctioned player and an audit log. |
| [`jail`](modules/jail.md) | Send players to a named jail cell for a set time and release them back where they were. |

### Community & Chat

Folder: `modules/community/` (settings), `data/community/` (data).

| Module | What it does |
|---|---|
| [`chat`](modules/chat.md) | Run the server chat: local and global channels, group formats, mentions, spam filters and scheduled announcements. |
| [`join`](modules/join.md) | Choose what players see and hear when someone joins, quits or arrives for the first time. |
| [`clans`](modules/clans.md) | Let players form clans with invites, ranks, homes, alliances, rivalries and wars. |
| [`tab`](modules/tab.md) | Design the player list: header, footer, name formats by group, ping, TPS and player counts. |
| [`motd`](modules/motd.md) | Set the two-line message and the icon shown in the server list, and switch between saved presets. |

### Travel & Economy

Folder: `modules/travel/` (settings), `data/travel/` (data).

| Module | What it does |
|---|---|
| [`homes`](modules/homes.md) | Give each player named homes they can teleport to, with a limit, a warmup and a cooldown that you set. |
| [`warps`](modules/warps.md) | Create server-wide destinations players can teleport to, optionally behind a permission. |
| [`toolkit`](modules/toolkit.md) | Use everyday server commands for teleporting, healing, flying, time, weather, kits and moderation. |
| [`economy`](modules/economy.md) | Keep player balances with payments, top balances, staff adjustments and a Vault economy provider for shops. |
| [`trades`](modules/trades.md) | Let two players swap items and money in one safe step; both confirm or nothing changes. |

### Objects & Kits

Folder: `modules/items/` (settings), `data/items/` (data).

| Module | What it does |
|---|---|
| [`kits`](modules/kits.md) | Build ready-made item kits in a dialog and let players claim them, with cooldown, price and first-join rules. |
| [`itemedit`](modules/itemedit.md) | Edit the item in your hand: name, lore, enchantments, attributes and flags, and save items for later. |

### Admin & Tools

Folder: `modules/admin/` (settings), `data/admin/` (data).

| Module | What it does |
|---|---|
| [`inventory`](modules/inventory.md) | Look at, edit, clear or copy a player's inventory and ender chest, and restore what they had when they died. |
| [`servercontrol`](modules/servercontrol.md) | Shut down or restart the server with a countdown, announcements and a custom kick message. |
| [`integrations`](modules/integrations.md) | See which companion plugins Nexus found on the server and look up their data for a player. |
| [`updater`](modules/updater.md) | Find out whether a newer version of the plugin exists, at startup or whenever you ask. |
| [`debug`](modules/debug.md) | Check that the plugin works: run the built-in diagnostics and read the dated reports. |

<!-- zp-groups:end -->

## auth

Route `/zn auth`; menu order 10; on by default.

- Registration, login, and logout with configurable password length limits.
- Session memory, TOTP, PIN and recovery codes.
- A login gate for unauthenticated players with the restrictions listed above.
- Mojang premium-account verification with a timeout and cache.
- Administrative account tools: delete account, mark premium/passwordonly/autodetect, auth
  logs, purge, and forced login.
- Credentials are masked in the server log.

Commands under `/zn auth`: `register`, `login`, `logout`,
`setpassword`, `changepassword`, `recovery`, `totp`, `pin`,
`unregister`, `remember`, `form`, `menu`, `delacc`,
`premium`, `passwordonly`, `autodetect`, `getlogs`, `admin`, and `antibot`.

Permissions: `zn.auth.player` (everyone), `zn.auth.admin` (operators).
Storage: `modules/accounts/auth/config.yml`, `data/accounts/auth/auth.yml`, `data/accounts/auth/auth_locations.yml`.
See also: [Auth and Bedrock accounts](auth.md) and [module details](modules/auth.md).

## antibot

Route `/zn antibot`; on by default. No root-menu entry; its menu opens
from the command.

- Connection rate throttling per address within a time window.
- Panic mode that blocks every new connection, an address block list, and status
  reporting.
- A staff permission gate for every action.

Commands under `/zn antibot`: `menu`, `status`, `panic <on|off>`, `list`,
`add`/`block <address>`, `remove`/`unblock <address>`.

Permissions: `zn.antibot.admin` (operators); the alias node `zn.antibot` grants it.
Storage: `modules/accounts/antibot/config.yml`, `data/accounts/antibot/antibot.yml`.

## toolkit

Route `/zn toolkit`; menu order 30; on by default.

- Registers six command domains: teleportation, player, server, moderation, kits, and
  items, plus their listeners and data store.
- Keeps homes, warps, spawn, jails, kits, mail, last-seen data, and nicknames in YAML
  files.
- The random teleport range can be changed at runtime with `/zn settpr`.

The full command list lives on the [Commands](commands.md) page.

Permissions: per action `zn.<domain>.<action>` (domains: teleport, player, server,
moderation, kit, items), also accepted as `zn.toolkit.<action>`; `zn.admin` and
`zn.toolkit.admin` grant every action, and several alias nodes are accepted.
Storage: `modules/travel/toolkit/config.yml`, `data/travel/toolkit/{spawn,mail,lastseen,nicknames}.yml` (plus module stores for homes, warps, and jail).

## ban

On by default; no command route of its own: the toolkit's ban, IP ban, kick,
suspend and unsuspend actions run on it.

- Permanent, temporary and IP bans, plus suspensions, with a login-refusal screen for
  banned or suspended players and a screen on kick; see
  [Disconnect screens](commands.md#disconnect-screens) (server name in `modules/accounts/ban/config.yml`).
- Suspensions use `default-suspend-duration` when no duration is given; `/zn suspend`
  without a reason opens the suspend dialog for online staff.
- Ban actions are recorded to `ban-audit.yml`.
- With `enabled: false` in `modules/accounts/ban/config.yml`, those actions reply that the module is disabled.

Commands: none of its own; the actions live in the toolkit (`/zn toolkit` or `/zn <action>`:
`ban`, `tempban`, `unban`, `banip`, `tempbanip`, `unbanip`, `suspend`, `unsuspend`).

Permissions: the toolkit nodes `zn.moderation.*`.
Storage: `modules/accounts/ban/config.yml`, `data/accounts/ban/ban-audit.yml`.

## join

On by default; route `/zn join` (`zn.admin`): reacts to joins, first joins and quits, and exposes `menu`, `stats`, and `test`.

- Four independent channels: chat messages, screen titles, action-bar lines and
  sounds, each with public (everyone) and private (the player) variants.
- Every entry sets a priority and can carry an optional permission, so different
  groups can receive different messages.
- First joins are detected automatically; titles share the `title-fade` timings unless
  an entry overrides them.
- Placeholders: `<player>`, `<displayname>`, `<world>`, `<online>` and `<uniquejoins>`
  (the counter kept in `join-stats.yml`).

Commands: none.

Permissions: none of its own; the per-entry `permission` values are optional and
defined by the server.
Storage: `modules/community/join/config.yml`, `data/community/join/join-stats.yml`.

## chat

Route `/zn chat`; menu order 40; on by default; switch it off in `/zn config`.

- Local and global channels: a shout prefix sends to the whole server, a local radius
  limits the rest; per-player shout toggle and chat hiding.
- MiniMessage formats for local and global chat with per-group overrides (admin, mod,
  vip) chosen by priority and permission.
- Hover tooltips and click actions on player names.
- Interactive placeholders: `[item]`/`[i]`, `[inv]`, and `[ender]`.
- Player mentions with an optional sound and action-bar notification.
- Moderation: cooldown with bypass permission, anti-duplicate, anti-caps, and a swear
  filter with blocked words.
- Scheduled announcements, disabled by default.

Commands: `/zn chat` (menu), `/zn chat shout`, `/zn chat toggle`.

Permissions: `zn.chat.shout`, `zn.chat.admin.clear`, `zn.chat.admin.mute`,
`zn.chat.color`, `zn.chat.minimessage`, `zn.chat.bypass.cooldown`,
`zn.chat.bypass.mute`, and `zn.chat.bypass.clear` (operators); `zn.chat.toggle`
(everyone).
Storage: none; toggle and mute state is kept in memory.

## inventory

Route `/zn inventory`; menu order 50; On by default.

- Live inspection of another player's inventory and ender chest, with an optional
  modification mode.
- Clear, clone, give, and ender-chest equivalents, a rollback command that restores a
  death snapshot, and a purge of offline death snapshots.
- Death snapshots are captured through a death listener.

Commands under `/zn inventory`: `menu`, `see`, `endersee`, `clear`,
`enderclear`, `clone`, `enderclone`, `give`, `endergive`, `rollback`, `reload`.

Permissions: `zn.inventory.see`, `zn.inventory.clear`, `zn.inventory.clone`,
`zn.inventory.give`, `zn.inventory.rollback`, `zn.inventory.admin` (operators).
Storage: snapshots are saved to disk in the plugin's data folder.

## clans

Route `/zn clans`; menu order 60; on by default.

- Clan creation and lifecycle: disband, invite, accept, kick, leave, rename,
  description, ranks, home, and home-set.
- Diplomacy: allies, rivals, and friendly fire (personal,
  clan, and global).
- Community tools: bulletin board, stats, roster, list, lookup, regroup, mute
  and unmute, kills, most-killed, coords, vitals, profile, help, and menu.

Commands: 39 actions, all player-only; the full list lives on the
[Commands](commands.md) page.

Permissions: `zn.clans.player` (everyone); the administrative actions (`verify`, `ban`,
`unban`, `globalff`) additionally need `zn.admin`.
Storage: `modules/community/clans/config.yml`, `data/community/clans/clans.yml`.

## kits

Route `/zn kits`; On by default.

- Admins build kits in a six-page builder (Start with a preset or your inventory, Armour with trim and leather colour, Items, Enchantments, Rules, Review) in vanilla dialogs, Bedrock forms and the Zaynr Client renderer.
- Players see each kit with its items, price, one-time flag and ready or wait state, and click to claim it.
- Rules per kit: cooldown, price (needs the `economy` module), one time only, give on first join.
- By default enchantments stay at the vanilla maximum and only go on valid items; two options in `modules/items/kits/config.yml` relax that.

Commands: `/zn kit`, `/zn kits`, `/zn showkit`, `/zn createkit`, `/zn editkit`, `/zn delkit`, `/zn kitreset` (see [Commands](commands.md)).
Permissions: `zn.kit.<name>` to claim, `zn.kit.admin` (operators) to create, edit and give.
Storage: `modules/items/kits/config.yml`, `data/items/kits/kits.yml`.

## itemedit

Route `/zn itemedit`; menu order 70; On by default.

- Edits the item in the main hand: rename, lore lines, enchantments, unbreakable flag,
  attribute modifiers, custom model data, and item flags.
- Shows item info, including its data tags (`namespace:key = value`), imports Base64 item data, stores items under keys, and manages server
  items.
- A dialog-based editor opens when dialogs are enabled.

Commands under `/zn itemedit`: `menu`, `rename`, `lore`, `enchant`, `unbreakable`,
`attribute`, `custommodeldata`, `flags`, `amount`, `damage`, `maxdurability`, `maxstacksize`, `glow`, `rarity`, `itemmodel`, `hidetooltip`, `color`, `skullowner`, `repaircost`, `info`, `import`, `storage`, `serveritem`. Every property takes `reset` to restore the item default where the item has one.

Permissions: `zn.itemedit.admin` (operators); the alias node `zellysnexus.itemedit`
grants it.
Storage: `modules/items/itemedit/config.yml`, `data/items/itemedit/items.yml`.

## tab

Route `/zn tab`; menu order 80; on by default; switch it off in `/zn config`.

- Renders the tab-list header and footer and sets the player list name.
- Per-player toggle, info, and a reload of the tab list for every online player.

Commands: `menu`, `info`, `reload`, `toggle`.

Permissions: `menu`, `info`, and `toggle` require no permission; `reload` requires
`zn.admin.reload` (operators).
Storage: none.

## integrations

Route `/zn integrations`; menu order 90; enabled by default (`enabled: true` in `modules/admin/integrations/config.yml`); `/zn recommended modules` turns it on.

- Reports whether known plugins were found at boot: PlaceholderAPI, LuckPerms,
  Geyser-Spigot, Floodgate, and BlockProt or BlockProtReloaded.
- Looks up the LuckPerms primary group and prefix of a player, and reports whether a
  player joined through Floodgate.

Commands: `menu`, `perms <player>`, `bedrock <player>`.

Permissions: `zn.admin.integrations` (operators).
Storage: none; configured in `modules/admin/integrations/config.yml`.

## updater

Route `/zn updater` (permission `zn.admin`); enabled by default (`enabled: true` in `modules/admin/updater/config.yml`). It checks the GitHub repository on boot when `check-on-boot` is true, or on demand via `/zn updater check`.

Asynchronously checks the GitHub repository for a newer tag on boot and logs one of
three translated messages: update available (with version and URL), up to date, or check
failed.

## debug

Route `/zn debug`; menu order 100; enabled by default (switch it with
`enabled: true` in `modules/admin/debug/config.yml` and restart).

- Runs self-tests of one area or of all areas and reports pass/fail lines with a summary;
  each area has a 10-second timeout.
- The 16 areas are: environment, configuration, translation, persistence, storage,
  listeners, commands_permissions, user_interface, utilities, player_simulation, auth,
  clans, files, toolkit, threads, and world.
- Writes a dated report to the plugin data folder under `debug/`.

Commands: `/zn debug [area]`, `/zn debug menu`.

Permissions: `zn.debug` (operators).
Storage: `logs/debug/debug-<date>.log`.

## servercontrol

Route `/zn servercontrol`; menu order 80; enabled by default.

- Graceful server shutdown and restart with configurable countdown delays.
- Multi-channel countdown broadcasts across chat, title, action bar, and boss bar.
- Its own `stop` and `restart` [disconnect screens](commands.md#disconnect-screens).
- On restart, starts `restart-script` after the shutdown (without any script, the server just stops).
Commands: `/zn servercontrol [menu]`, `stop [seconds] [reason]`, `restart [seconds] [reason]`, `cancel`, `status`.

Permissions: `zn.admin.owner` (inherits `zn.servercontrol.admin`).
Storage: `modules/admin/servercontrol/config.yml`.

## motd

Route `/zn motd`; menu order 90; enabled by default.

- Server list message of the day (MOTD) manager with 2 customizable lines supporting MiniMessage and legacy color codes.
- Dynamic 64x64 server icon manager reading from `modules/community/motd/icons/server-icon.png`.
- Switchable named presets for events, maintenance, holidays, and regular play.
- Live in-game preview command and dialog editor.

Commands: `/zn motd [preview]`, `edit`, `menu`, `setline <1|2> <text>`, `preset <name>`, `icon <filename>`, `reload`.

Permissions: `zn.admin.t3` (inherits `zn.motd.admin`).
Storage: `modules/community/motd/config.yml`, `modules/community/motd/icons/`.

## jail

Route `/zn jail`; menu order 75; enabled by default.

- Moderation imprisonment system with support for multiple named jail locations.
- Configurable sentence duration (e.g. `15m`, `1h`, `1d`) with automated sentence expiration.
- Configurable command blocking list and chat silencing for prisoners.
- Automated restoration of the player's previous coordinates upon release.

Commands: `/zn jail [menu]`, `list`, `set <name>`, `del <name>`, `player <player> <jail> [duration] [reason]`, `unjail <player>`, `jailed`.

Permissions: `zn.admin.t1` (inherits `zn.jail.admin`).
Storage: `modules/accounts/jail/config.yml`, `data/accounts/jail/jails.yml`, `data/accounts/jail/jailed-players.yml`.

## homes

Route `/zn homes`; menu order 35; on by default.

- Dedicated home teleports with custom naming, default limits (3 per player), and permission tiers.
- Warmup delay with cancel-on-move and cancel-on-damage safeguards.
- Cooldown timer between home teleports.
- Admin inspection and management: list homes of other players.

Commands: `/zn homes [menu]`, `list`, `set [name]`, `del [name]`, `tp [name]`, `rename <old> <new>`, `public <name> <true|false>`, `player <target>`.

Permissions: `zn.homes.use` (everyone), `zn.homes.admin` (`player <target>` inspection).
Storage: `modules/travel/homes/config.yml`, `homes.yml`.

## warps

Route `/zn warps`; menu order 36; on by default.

- Server warp points with coordinates, yaw/pitch and target world, with an optional per-warp permission.
- Warmup delay with cancel-on-move and cancel-on-damage safeguards.
- Optional granular per-warp permissions (`zn.warps.<name>`).
- Interactive warp browser and warp info inspection.

Commands: `/zn warps [menu]`, `list`, `set <name>`, `del <name>`, `tp <name>`, `info <name>`, `rename <old> <new>`.

Permissions: `zn.warps.use` (everyone), `zn.warps.admin` (operators).
Storage: `modules/travel/warps/config.yml`, `warps.yml`.

## economy

Route `/zn economy`; enabled by default.

- Balances, payments, top balances and staff adjustments.
- Registers the Vault economy provider when Vault is installed.

Commands: `/zn balance [player]`, `/zn pay <player> <amount>`, `/zn paytoggle [on|off]`, `/zn baltop [page]`, `/zn eco <give|take|set> <player> <amount>`, `/zn economy`.

Permissions: `zn.economy.balance`, `zn.economy.pay`, `zn.economy.baltop` (everyone), `zn.economy.balance.others`, `zn.economy.admin` (operators).
Storage: `modules/travel/economy/config.yml`, `balances.yml`.

## trades

Route `/zn trade`; enabled by default.

- Player to player trades of items and money: both offers on one screen, Ready and Confirm by both players, all-or-nothing swap, cancel on logout, damage, teleport, distance or timeout.
- Trade log in `logs/trades.log`. Details: [Trades](modules/trades.md).

Commands: `/zn trade <player>`, `accept`, `deny`, `cancel`, `toggle`, `menu`, `add [amount]`, `remove [all]`, `money <amount>`, `ready [off]`, `confirm`, `log`.

Permissions: `zn.trade` (everyone), `zn.trade.admin` (operators).
Storage: `modules/travel/trades/config.yml`, `logs/trades.log`.
