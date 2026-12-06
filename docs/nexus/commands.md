# Commands

Every feature of Zelly's Nexus is reached through `/zn <module> <action>`, with no command or subcommand aliases. Running `/zn`, `/zn user`, or `/zn menu` opens the player hub,
`/zn admin` opens the admin hub (tier t1 and above), and `/zn recommended` applies the recommended setup.
Direct `/zn <action>` shortcuts are supported for registered toolkit convenience actions (e.g. `/zn spawn`, `/zn back`, `/zn fly`, `/zn heal`, `/zn rtp`, `/zn god`, `/zn speed`); the remaining toolkit actions run under `/zn toolkit <action>`.

Every screen renders as native Paper dialogs on Java (or the interface of a compatible client mod)
and Floodgate forms for Bedrock players. `/zn help` lists the commands the sender can use, player commands first and admin commands only for staff.

With `use-menus` on (the default), bare `/zn` opens the menu and, as in BlockProt Reloaded, tab completion and help show a player only `user` (plus `admin` for staff); other typed `/zn` commands are blocked with a hint (menu buttons and client mod users are not affected, and `/zn guide` links and `/zn about` keep working). Loose verbs such as `pay` or `balance` also live under their module (`/zn economy pay`). With `use-menus` off, tab completion and help show every command except `user` and `admin`, which are blocked. `/zn <module>` with no arguments opens that module's menu, and `/zn <module> help` shows what it is, its usage and an example.

| Module | Route |
|---|---|
| Core / Config | `/zn config` |
| Core / Admin | `/zn admin` |
| `/zn guide` | `[<topic>\|done]` | Opens the in-game player guide (chat, dialog or book, from `guide.mode`). See [Player guide](guide.md). | `zn.guide` | Everyone | No |
| Auth | `/zn auth` |
| Antibot | `/zn antibot` |
| Ban (routed via Toolkit) | `/zn ban` |
| Toolkit (teleportation, player, server, moderation, kits, items) | `/zn toolkit` |
| Chat | `/zn chat` |
| Inventory | `/zn inventory` |
| Clans | `/zn clans` |
| ItemEdit | `/zn itemedit` |
| Join | `/zn join` |
| Tab | `/zn tab` |
| Integrations | `/zn integrations` |
| Updater | `/zn updater` |
| Data | `/zn data` |
| My data | `/zn mydata` |
| Debug | `/zn debug` |
| ServerControl | `/zn servercontrol` |
| MOTD | `/zn motd` |
| Jail | `/zn jail` |
| Homes | `/zn homes` |
| Warps | `/zn warps` |

A module loads only when `enabled: true` in its own `modules/<group>/<module>/config.yml` (a fresh install turns every module on; `/zn recommended modules` turns on `auth`, `antibot`, `ban`, `inventory`, `clans`, `itemedit`, `toolkit`, `homes`, `warps` and `integrations`; see [Configuration](configuration.md)). A disabled module still
registers its commands and answers with a message that names it and shows both ways out
(edit its folder or turn it on in `/zn config`). All commands live strictly under `/zn <module> <action>`.

Angle brackets mark a required argument and square brackets mark an optional one.

## Permissions

Every table lists the node and its default. "Everyone" means the node is granted to all
players by default and "Operators" means it is granted to operators only.

Teleportation, Player, Server, Moderation, Kits and Items actions use the node
`zn.<domain>.<action>`, where the domain is `teleport`, `player`, `server`, `moderation`,
`kit` or `items`. The following nodes are also accepted for these actions:

- `zn.admin` and `zn.toolkit.admin` grant every action of these domains.
- `zn.toolkit.<action>` grants a single action, for example `zn.toolkit.heal`.
- `zn.toolkit.mod` is accepted for `socialspy` and for the moderation actions `kick`,
  `kickall`, `mute`, `unmute` and `whois`.
- `zn.moderation.mute` is also accepted for `unmute`.
- `zn.teleport.home` is also accepted for `sethome`, `delhome`, `homes` and `renamehome`;
  `zn.teleport.tpa` for `tpahere`,
  `tpaccept`, `tpdeny`, `tpacancel` and `tptoggle`; and `zn.teleport.rtp` or
  `zn.toolkit.rtp` for `rtp`.

Alias nodes: `zellysnexus.itemedit` grants `zn.itemedit.admin`, and `zn.antibot`
grants `zn.antibot.admin`.

`zn.admin` is declared with default `OP` (granting `zn.admin.t1`) and is checked by `/zn admin`, `/zn config`, `/zn reload` and the administrative Clans actions. A player without it who runs `/zn admin`, `/zn config` or `/zn reload` reads in chat which command needs which permission, for example `/zn admin needs the permission zn.admin. Ask a server administrator.`

### Admin tiers

With `admin_tiers.enabled: false` (the default) `zn.admin` grants every admin capability.
With it set to `true`, the admin chain is `zn.admin.t1` (everyday moderation),
`zn.admin.t2` (actions on other players and their items), `zn.admin.t3` (world and server
settings) and `zn.admin.owner` (reload, stop and restart, recommended, permissions and
integrations). Each tier also satisfies the lower ones. `zn.admin.custom` is opt-in for
granular action nodes. Every click re-checks its node at click time in Paper
dialogs and Bedrock forms; the admin hub lists only what the viewer's tier allows.

## Console

The Console column states whether the console can run the command. "Yes (target required)"
means the console must name a target player. Commands marked "No" must be run by a player.

## Login gate

When the Auth module is enabled, a player who has not logged in is gated. Movement, block
breaking and placing, interaction, item drops and pickups, damage and inventory
clicks are blocked, and chat is blocked while `security-effects.mute-chat` is `true` (default).
The commands that work by default are `/zn`, `/zn menu`, `/zn help`, `/zn auth` and any command prefix listed in `allowed-commands`
(supporting multi-word prefixes); `/zn` and `/zn menu` open the login form instead of the menu,
or send `cmd.dialogs_unavailable` directing the player to `/zn auth` commands when dialogs are unavailable. Every other command is cancelled and the player
is asked to log in. Inside `/zn auth`, only `login`, `register`, `recover`, `recovery reset`, 
`form` and `menu` work before login. `/zn antibot` is not open before login.

If the Auth module is enabled but fails to load, no player can join: every join is refused
with a translated message until the module loads again after a restart.

The arguments of `login`, `register`, `setpassword`, `changepassword`,
`recovery`, `unregister`, `pin` and `totp` under `/zn auth` (and `/zn auth <action>`), and the access code of `admin reset`, `admin resetcancel` and `admin forcelogin`, are replaced with `***` in the server log.

## Core

These commands belong directly to `/zn` and are always available.

| Command | Syntax | Description | Permission | Default | Console |
|---|---|---|---|---|---|
| `/zn players` | `[name]` | Online players and what you can do with each one (see [Players](menus.md#players)). The console gets the names. | each action's own | Everyone | Yes |
| `/zn` | `[menu]` | Opens the player hub. | none | Everyone | Yes (module list) |
| `/zn user` | none | Opens the player hub. | none | Everyone | No |
| `/zn admin` | none | Opens the admin hub with the sections the viewer's tier allows. | `zn.admin` | Operators | No |
| `/zn import` | `essentials` | Imports homes and warps from the EssentialsX files in `plugins/Essentials/`; names that already exist are kept. | `zn.admin.import` | Operators | Yes |
| `/zn config` | `[module]` | Opens the global and modular configuration editor dialog. An unknown module name is refused with a message. | `zn.admin` | Operators | No |
| `/zn config search` | `<text>` | Finds settings by name, key or description and opens the results (the console reads `module.key = value`). Example: `/zn config search timeout`. | `zn.admin` | Operators | Yes |
| `/zn menu` | none | Opens the player hub dialog. | none | Everyone | No |
| `/zn modules` | none | Lists every module by group (Accounts & Safety, Community & Chat, Travel & Economy, Admin & Tools) with its state and a one-line purpose; players get a screen, admins also get Enable all and the config editor. | `zn.modules` | Everyone | Yes |
| `/zn recommended` | `<all\|config\|modules> [force] [exclude <plugin> ...]` or `undo <same targets> [exclude <plugin> ...]` | Applies or undoes the recommended values across Nexus and installed siblings (`guard`, `bpr`). `exclude` exists only in Nexus. A second run without `force` does nothing and says so. | `zn.admin.owner` | Operators | Yes |
| `/zn about` | none | Opens the About dialog (version, server, whether dialog menus are available, integrations). The console, and players when no dialog can be shown, read version, server and menu availability in chat. | none | Everyone | Yes |
| `/zn help` | none | Lists the commands the sender can use, grouped as player and admin commands, with a description and a click to run each. | none | Everyone | Yes |
| `/zn reload` | none | Reloads `config.yml`. Every change, module switches included, applies at once. | `zn.admin` | Operators | Yes |

## Disconnect screens

Route: `/zn screens`. Menu: `/zn admin` > Disconnect Screens. Server name: [Ban module](modules/ban.md).

| Action | Syntax | Description | Permission | Default | Console |
|---|---|---|---|---|---|
| `/zn screens` | none | Opens the Disconnect Screens menu; console lists the screens. | `zn.screens.admin` | Operators | Yes |
| `list` | none | Lists the screens and whether each is custom. | `zn.screens.admin` | Operators | Yes |
| `preview` | `<screen>` | Shows a screen with sample data. | `zn.screens.admin` | Operators | Yes |
| `edit` | `<screen>` | Opens the multi-line editor. | `zn.screens.admin` | Operators | No |
| `set` | `<screen> <text>` | Saves a custom text; `\n` is a new line. | `zn.screens.admin` | Operators | Yes |
| `reset` | `<screen> [-y]` | Restores the default text after a confirmation. | `zn.screens.admin` | Operators | Yes |
| `link` | `<help\|appeal\|store\|discord> <url\|clear>` | Sets or removes a screen link. | `zn.screens.admin` | Operators | Yes |
| `date` | `<format>` | Sets the date format of the screens. | `zn.screens.admin` | Operators | Yes |
| `toggle` | `<enabled\|maintenance> [on\|off]` | Switches custom screens or maintenance mode. | `zn.screens.admin` | Operators | Yes |

## Message delivery

Route: `/zn messages delivery`. Menu: `/zn admin` > Message Delivery. See [Message delivery](configuration.md#message-delivery).

| Command | Arguments | What it does | Permission | Default | Console |
| --- | --- | --- | --- | --- | --- |
| `/zn messages delivery` | none | Opens the menu; console lists the channel of each kind. | `zn.messages.admin` | Operators | Yes |
| `delivery` | `<kind\|message> [chat\|actionbar\|title\|none\|default]` | Shows or sets the channel of a kind or of one message. | `zn.messages.admin` | Operators | Yes |
| `delivery all-chat` | `-y` | Sends every kind to chat and removes single message choices. | `zn.messages.admin` | Operators | Yes |
| `delivery recommended` | none | Restores the recommended channel of each kind and the repeat limit. | `zn.messages.admin` | Operators | Yes |
| `delivery reset` | `-y` | Removes every single message choice. | `zn.messages.admin` | Operators | Yes |
| `delivery throttle` | `<ms>` | Sets the repeat limit. | `zn.messages.admin` | Operators | Yes |
| `delivery title` | `<fade_in\|stay\|fade_out> <ticks>` | Sets the title times. | `zn.messages.admin` | Operators | Yes |

Example: `/zn messages delivery cooldown chat`

## Data

Route: `/zn data`. Opens the Player Data menu for players. See [Player data and privacy](privacy.md).

| Subcommand | Syntax | Description | Permission | Default | Console |
|---|---|---|---|---|---|
| `delete` | `<player> <code>` | Deletes everything Nexus stores about one player, online or offline. The code is masked in the log. | `zn.data.admin` | Operators | Yes |
| `purge` | none | Removes now every kind of data older than its retention limit and prints the counts. | `zn.data.admin` | Operators | Yes |
| `purgeips` | none | Removes IP addresses older than `privacy.ip-retention-days` now. | `zn.data.admin` | Operators | Yes |
| `network` | none | Lists every outgoing network call, whether it is on and its switch. | `zn.data.admin` | Operators | Yes |
| `setcode` | `<code>` | Creates the admin access code (once). | `zn.data.admin` | Operators | Yes |
| `changecode` | `<old> <new>` | Changes the admin access code. | `zn.data.admin` | Operators | Yes |

Example: `/zn data delete Steve 482913`

## My data

Route: `/zn mydata`. Player-only; permission `zn.mydata` (everyone). Opens the My data menu. See [My data](privacy.md#my-data-for-players).

| Subcommand | Syntax | Description | Permission | Default | Console |
|---|---|---|---|---|---|
| `view` | none | Shows what is stored about you. | `zn.mydata` | Everyone | No |
| `export` | none | Writes a file with your own records to `data/exports`. | `zn.mydata` | Everyone | No |
| `delete` | `[password]` | Deletes everything stored about you and disconnects you; type the password if you have an account, otherwise `confirm`. | `zn.mydata` | Everyone | No |

Example: `/zn mydata export`

## Auth

Route: `/zn auth`. All Auth commands are player-only. The module permission is
`zn.auth.player`, which everyone holds by default. Administrative actions also need
`zn.auth.admin`, which operators hold by default. Before login only `login`, `register`,
`recovery reset`, `form` and `menu` work.

| Action | Syntax | Description | Permission | Default | Console |
|---|---|---|---|---|---|
| `/zn auth` | `[action]` | Opens the Auth menu, or runs an action below. | `zn.auth.player` | Everyone | No |
| `register` | `<password>` | Registers an account. | `zn.auth.player` | Everyone | No |
| `login` | `<password>` | Logs in. | `zn.auth.player` | Everyone | No |
| `logout` | none | Logs out of the current session. | `zn.auth.player` | Everyone | No |
| `unregister` | `<password>` | Unregisters the account. | `zn.auth.player` | Everyone | No |
| `setpassword` | `<password>` | Sets an initial password on an auto-created premium or Bedrock account. | `zn.auth.player` | Everyone | No |
| `changepassword` | `<old> <new>` | Changes the password. | `zn.auth.player` | Everyone | No |
| `recovery` | `generate <password>`, `reset <code> <newPassword>`, `status` | Creates a one-time recovery code (asks the current password), uses a code or an admin code to set a new password before login, or shows when the code was created and last used. | `zn.auth.player` | Everyone | No |
| `recover` | none | Opens the single recovery screen (code, new password, repeat) before login. | `zn.auth.player` | Everyone | No |
| `totp` | `setup`, `confirm <code>`, `disable <password>` | Manages two-factor codes; turning it off asks the password. | `zn.auth.player` | Everyone | No |
| `pin` | `set <pin>`, `verify <pin>`, `reset <password>` | Manages the secondary PIN (digits only); removing it asks the password. | `zn.auth.player` | Everyone | No |
| `remember` | `<on\|off>` | Turns remembering the session on or off. | `zn.auth.player` | Everyone | No |
| `form` | none | Opens the login and register form when dialogs are enabled. | `zn.auth.player` | Everyone | No |
| `menu` | none | Opens the Auth menu. | `zn.auth.player` | Everyone | No |
| `delacc` | `<player>` | Deletes a player's account, online or offline. Everything else: `/zn data delete`. | `zn.auth.admin` | Operators | No |
| `admin reset` | `<player> <accessCode>` | Issues a temporary reset code for an account. Console: no access code. Operators: console only. | `zn.auth.admin` | Operators | Yes |
| `admin resetcancel` | `<player> <accessCode>` | Cancels a reset code that was not used yet. | `zn.auth.admin` | Operators | Yes |
| `admin forcelogin` | `<player> <accessCode>` | Signs an online player in without a password. Audited. | `zn.auth.admin` | Operators | Yes |
| `admin recovery` | `[page]` | Lists which accounts have a recovery code, when it was created and last used; never a code. | `zn.auth.admin` | Operators | Yes |
| `premium` | `<player>` | Marks an online player as premium. | `zn.auth.admin` | Operators | No |
| `passwordonly` | `<player>` | Makes an online player always sign in with the password, even when the connection could be verified as premium. | `zn.auth.admin` | Operators | No |
| `autodetect` | `<player>` | Returns an online player to the default mode: the server decides at each join whether the connection is verified. | `zn.auth.admin` | Operators | No |
| `getlogs` | `<player>` | Shows the authentication log of an online player. | `zn.auth.admin` | Operators | No |
| `admin` | `reload`, `purge [days]`, `forcelogin <player>` | Reloads auth data, purges inactive accounts (30 days by default) or logs an online player in. | `zn.auth.admin` | Operators | No |
| `antibot` | `[action]` | Runs an Antibot action; requires the Antibot permission. | `zn.antibot.admin` | Operators | No |

## Antibot

Route: `/zn antibot`. Permission: `zn.antibot.admin`, held by operators by default;
`zn.antibot` grants it. The commands work from the console and are not available before
login.

| Action | Syntax | Description | Permission | Default | Console |
|---|---|---|---|---|---|
| `/zn antibot` | `[action]` | Opens the Antibot menu for players, or prints the usage. | `zn.antibot.admin` | Operators | Yes |
| `menu` | none | Opens the Antibot menu. | `zn.antibot.admin` | Operators | Yes |
| `status` | none | Shows the connection rate, blocked count and panic state. | `zn.antibot.admin` | Operators | Yes |
| `panic` | `<on\|off>` | Turns panic mode on or off; panic mode blocks every new connection. | `zn.antibot.admin` | Operators | Yes |
| `list` | none | Lists the blocked addresses. | `zn.antibot.admin` | Operators | Yes |
| `add`, `block` | `<address>` | Adds an address to the block list. | `zn.antibot.admin` | Operators | Yes |
| `remove`, `unblock` | `<address>` | Removes an address from the block list. | `zn.antibot.admin` | Operators | Yes |

## Toolkit

The toolkit also registers all six command domains under `/zn toolkit <action>`. Actions listed in `TOOLKIT_CONVENIENCE` also work directly under `/zn <action>` without aliases.

### Teleportation

Route: `/zn toolkit <action>` (and `/zn <action>` for convenience routes). The nodes `zn.teleport.sethome`, `zn.teleport.delhome`,
`zn.teleport.homes`, `zn.teleport.renamehome`,
`zn.teleport.tpahere`, `zn.teleport.tpaccept`, `zn.teleport.tpdeny`, `zn.teleport.tpacancel`
and `zn.teleport.tptoggle` are declared for operators, but those actions are open to
everyone through `zn.teleport.home` and `zn.teleport.tpa`.

| Action | Syntax | Description | Permission | Default | Console |
|---|---|---|---|---|---|
| `spawn` | none | Teleports to the server spawn. | `zn.teleport.spawn` | Everyone | No |
| `setspawn` | none | Sets the server spawn to the current position. | `zn.teleport.setspawn` | Operators | No |
| `home` | `[name]` | Teleports to a home; the name defaults to `home`. | `zn.teleport.home` | Everyone | No |
| `sethome` | `[name]` | Saves the current position as a home; the name defaults to `home`. | `zn.teleport.sethome` | Everyone | No |
| `delhome` | `<name>` | Deletes a home. | `zn.teleport.delhome` | Everyone | No |
| `homes` | none | Lists the saved homes. | `zn.teleport.homes` | Everyone | No |
| `renamehome` | `<home> <newName>` | Renames a home. | `zn.teleport.renamehome` | Everyone | No |
| `tpa` | `<player>` | Sends a teleport request to a player. | `zn.teleport.tpa` | Everyone | No |
| `tpahere` | `<player>` | Asks a player to teleport to you. | `zn.teleport.tpahere` | Everyone | No |
| `tpaccept` | none | Accepts the pending teleport request. | `zn.teleport.tpaccept` | Everyone | No |
| `tpdeny` | none | Denies the pending teleport request. | `zn.teleport.tpdeny` | Everyone | No |
| `tpacancel` | none | Cancels the requests you sent. | `zn.teleport.tpacancel` | Everyone | No |
| `tptoggle` | none | Toggles whether you receive teleport requests. | `zn.teleport.tptoggle` | Everyone | No |
| `rtp` | none | Teleports to a random location within the configured range. | `zn.teleport.rtp` | Operators | No |
| `settpr` | `<min> <max>` | Sets and persists the random teleport range (`rtp.rtp-min` and `rtp.rtp-max` in `modules/travel/toolkit/config.yml`). | `zn.teleport.settpr` | Operators | Yes |
| `back` | none | Returns to the last saved location. Open to every player by default; set `back.open-to-all: false` in `modules/travel/toolkit/config.yml` to limit it to operators. | `zn.teleport.back` | Everyone (configurable) | No |
| `top` | none | Teleports to the highest block at the current position. | `zn.teleport.top` | Operators | No |
| `bottom` | none | Teleports to the bottom of the world at the current position. | `zn.teleport.bottom` | Operators | No |
| `jump` | none | Teleports to the block you are looking at, up to 32 blocks away. | `zn.teleport.jump` | Operators | No |
| `tphere` | `<player>` | Teleports a player to you. | `zn.teleport.tphere` | Operators | No |
| `tpall` | none | Teleports every online player to you. | `zn.teleport.tpall` | Operators | No |
| `tppos` | `<x> <y> <z>` | Teleports to coordinates in the current world. | `zn.teleport.tppos` | Operators | No |
| `tp` | `<player>` | Teleports you to an online player. | `zn.teleport.tp` | Operators | No |
| `tpauto` | none | Accepts the teleport requests you receive automatically. Run it again to turn it off; it lasts until the server restarts. | `zn.teleport.tpauto` | Operators | No |
| `world` | `<world>` | Teleports you to the spawn of a world. | `zn.teleport.world` | Operators | No |

### Player

Route: `/zn toolkit <action>` (and `/zn <action>` for registered convenience actions).

| Action | Syntax | Description | Permission | Default | Console |
|---|---|---|---|---|---|
| `heal` | `[player]` | Restores health to full. | `zn.player.heal` | Operators | Yes (target required) |
| `feed` | `[player]` | Restores the food level to full. | `zn.player.feed` | Operators | Yes (target required) |
| `fly` | `[player]` | Toggles flight. | `zn.player.fly` | Operators | Yes (target required) |
| `god` | `[player]` | Toggles god mode. | `zn.player.god` | Operators | Yes (target required) |
| `speed` | `<1-10> [player]` | Sets walk and fly speed. | `zn.player.speed` | Operators | Yes (target required) |
| `workbench` | none | Opens a crafting table. | `zn.items.workbench` | Operators | No |
| `enderchest` | none | Opens your ender chest. | `zn.items.enderchest` | Operators | No |
| `disposal` | none | Opens a disposal inventory. | `zn.items.disposal` | Operators | No |
| `hat` | none | Places the held item on your head. | `zn.items.hat` | Operators | No |
| `ping` | `[player]` | Shows the latency of a player. | `zn.player.ping` | Everyone | Yes (target required) |
| `near` | none | Lists players within the configured radius. | `zn.player.near` | Everyone | No |
| `msg` | `<player> <text>` | Sends a private message. | `zn.player.msg` | Everyone | Yes |
| `reply` | `<text>` | Replies to the last private message. | `zn.player.reply` | Everyone | No |
| `msgtoggle` | none | Toggles receiving private messages. | `zn.player.msgtoggle` | Everyone | No |
| `socialspy` | none | Toggles viewing the private messages of others. | `zn.player.socialspy` | Operators | No |
| `nick` | `[name]` | Sets the display name (3 to `nick.max-length` letters, digits or underscores), or resets it when no name is given. | `zn.player.nick` | Everyone | No |
| `realname` | `<nick>` | Shows the real name behind a nickname. | `zn.player.realname` | Everyone | Yes |
| `mail` | `read \| clear \| send <player> <text> \| sendall <text>` | Reads or clears your mail, sends mail to a player who has joined before, or (`sendall`, needs `zn.player.mail.sendall`, operators) to every player who has joined. Each message carries its date and time. | `zn.player.mail` | Everyone | Yes (send and sendall) |
| `getpos` | none | Shows your coordinates and world. | `zn.player.getpos` | Everyone | No |
| `seen` | `<player>` | Shows how long ago a player was last online. | `zn.player.seen` | Everyone | Yes |
| `helpop` | `<text>` | Sends a message to online staff. | `zn.player.helpop` | Everyone | Yes |
| `more` | none | Fills the held stack to its maximum size. | `zn.items.more` | Operators | No |
| `repair` | none | Restores the durability of the held item. | `zn.items.repair` | Operators | No |
| `unlimited` | none | Toggles unlimited block placement. | `zn.items.unlimited` | Operators | No |
| `gamemode` | `<survival\|creative\|adventure\|spectator> [player]` | Sets the game mode. | `zn.player.gamemode` | Operators | Yes (target required) |
| `afk` | none | Toggles your AFK state; players are also marked AFK automatically after `afk.auto-minutes` idle minutes. | `zn.player.afk` | Everyone | No |
| `playtime` | `[player]` | Shows how long a player has played. | `zn.player.playtime` | Everyone | Yes (target required) |
| `ptime` | `<day\|night\|reset>` | Sets your personal time (`day` is 1000 ticks and `night` is 13000). | `zn.player.ptime` | Operators | No |
| `pweather` | `<clear\|rain\|reset>` | Sets your personal weather. | `zn.player.pweather` | Operators | No |

### Server

Route: `/zn toolkit <action>` (and `/zn <action>`).

| Action | Syntax | Description | Permission | Default | Console |
|---|---|---|---|---|---|
| `time` | `<day\|noon\|night\|midnight\|ticks> [world]` | Sets the world time. | `zn.server.time` | Operators | Yes |
| `weather` | `<clear\|rain\|thunder> [world]` | Sets the weather. | `zn.server.weather` | Operators | Yes |
| `broadcast` | `<text>` | Broadcasts a message to all players. | `zn.server.broadcast` | Operators | Yes |
| `motd` | none | Shows the server message of the day. | `zn.server.motd` | Everyone | Yes |
| `rules` | none | Shows the server rules. | `zn.server.rules` | Everyone | Yes |
| `powertool` | `<command\|clear\|list\|toggle>` | Binds a command to the held item, clears the binding, lists the bindings or toggles powertools. | `zn.items.powertool` | Operators | No |
| `table` | `<grindstone\|smithing\|loom\|stonecutter\|cartography>` | Opens the chosen station. The nodes `zn.toolkit.grindstone`, `smithingtable`, `loom`, `stonecutter` and `cartographytable` are also accepted. | `zn.items.table` | Operators | No |

### Moderation

Route: `/zn toolkit <action>` (and `/zn <action>`). See the Permissions overview for the alias nodes accepted here. The ban, IP ban,
kick, suspend and unsuspend actions need the ban module: with `modules.ban.enabled:
false` they reply that it is disabled, and their screens and settings come from
`modules/accounts/ban/config.yml`.

| Action | Syntax | Description | Permission | Default | Console |
|---|---|---|---|---|---|
| `kick` | `<player> [reason]` | Kicks a player. | `zn.moderation.kick` | Operators | Yes |
| `kickall` | none | Kicks every online player except the sender. | `zn.moderation.kickall` | Operators | Yes |
| `vanish` | none | Toggles invisibility from other players. | `zn.moderation.vanish` | Operators | No |
| `mute` | `<player>` | Mutes a player in chat. | `zn.moderation.mute` | Operators | Yes |
| `unmute` | `<player>` | Unmutes a player. | `zn.moderation.unmute` | Operators | Yes |
| `sudo` | `<player> <command>` | Makes a player run a command. | `zn.moderation.sudo` | Operators | Yes |
| `whois` | `[player]` | Shows the address, UUID and game mode of a player. | `zn.moderation.whois` | Operators | Yes (target required) |
| `ban` | `<player\|ip> [duration] [reason] [--ip]` | Bans a player or an IP address; the duration (`30m`, `2h`, `7d`) is optional and omitting it makes the ban permanent. IPs are detected automatically or forced with `--ip`. Replaces `banip`, `tempban` and `tempbanip`. | `zn.moderation.ban` | Operators | Yes |
| `suspend` | `<player>` | Opens the interactive suspension dialog with reason and duration. | `zn.moderation.ban` | Operators | No |
| `unsuspend` | `<player>` | Unsuspends a previously suspended player. | `zn.moderation.ban` | Operators | Yes |
| `unban` | `<player\|ip>` | Lifts a player or IP ban (IPs are detected automatically). Replaces `unbanip`. | `zn.moderation.unban` | Operators | Yes |
| `suspend` | `<player> [duration] [reason]` | Suspends a player; without a reason it opens the suspend dialog for online staff. | `zn.moderation.suspend` | Operators | Yes |
| `unsuspend` | `<player>` | Lifts a suspension. | `zn.moderation.unsuspend` | Operators | Yes |
| `nuke` | `[player]` | Spawns five primed TNT above the target, or above yourself. | `zn.moderation.nuke` | Operators | Yes (target required) |

### Kits

Route: `/zn toolkit <action>` (and `/zn <action>`).

| Action | Syntax | Description | Permission | Default | Console |
|---|---|---|---|---|---|
| `kit` | `[name] [player]` | Gives you a kit, or lists the kits when no name is given. With a player (admins, `zn.kit.admin`) it gives the kit to that online player and ignores cooldown and price. | `zn.kit.kit` | Everyone | Yes (list only) |
| `kits` | none | Opens the kits screen: each kit with its items, price, one-time flag and ready or wait state; click one to claim it. Admins also get Create a kit, and per kit Take it myself, Give to a player, Preview, Edit and Delete (last, with a confirmation). | `zn.kit.kits` | Everyone | Yes |
| `showkit` | `<name>` | Shows the items of a kit. | `zn.kit.showkit` | Everyone | Yes |
| `createkit` | `[name] [cooldownSeconds] [preset]` | With no arguments opens the kit builder (six pages: Start, Armour, Items, Enchantments, Rules, Review). With a name creates the kit at once from a preset (`iron_starter`, `diamond_pvp`, `netherite_max`, `archer`, `miner`) or from `inventory` (default: your own items). | `zn.kit.admin` | Operators | No |
| `editkit` | `<name> [cooldown\|price\|onetime\|firstjoin <value>]` | Opens the builder on that kit; with a rule and a value it changes that one rule, also from the console. | `zn.kit.admin` | Operators | Yes |
| `delkit` | `<name>` | Deletes a kit (asks for confirmation in the screen). | `zn.kit.delkit` | Operators | Yes |
| `kitreset` | `<player> [kit]` | Resets the cooldown of one kit, or of every kit, for a player. | `zn.kit.kitreset` | Operators | Yes |

Kit rules: the price is charged from the Nexus economy (the `economy` module must be on, otherwise the kit answers that it costs money); a one-time kit can be claimed once per player; a first-join kit is handed to a player the first time they ever join (once per kit; switch `first-join-give` in `modules/items/kits/config.yml`); items that do not fit drop at the player's feet with a notice. By default enchantments stay at the vanilla maximum and only go on items they are valid for; turn on `enchantments.allow-over-max-level` or `enchantments.allow-any-item` to allow more. Every kit command answers "module disabled" when the `kits` module is off. Rules are stored in `data/items/kits/kits.yml` under `rules:`.

### Additional toolkit actions

The toolkit also registers the actions below, reached the same way
(`/zn toolkit <action>`). They follow the same permission scheme, so the node is
`zn.<domain>.<action>`.

| Action | Description | Permission | Default | Console |
|---|---|---|---|---|
| `compass` | Shows your bearing and facing direction. | `zn.player.compass` | Everyone | No |
| `depth` | Shows your depth relative to sea level. | `zn.player.depth` | Everyone | No |
| `exp` | Shows a player's level and total experience, and grants experience when an amount is given. | `zn.player.exp` | Operators | Yes |
| `ignore` | Toggles ignoring an online player: their messages, replies, mail, chat, clan chat and teleport requests no longer reach you. Saved across restarts. | `zn.player.ignore` | Operators | No |
| `rules` | Shows the server rules. | `zn.server.rules` | Operators | Yes |
| `backup` | Saves players and all worlds. | `zn.server.backup` | Operators | Yes |
| `broadcastworld` | Sends a message to the players of one world: broadcastworld <world> <text>. | `zn.server.broadcastworld` | Operators | Yes |
| `removeentities` | Removes every hostile mob in your world (the main world from the console). Dropped items and animals stay. | `zn.moderation.removeentities` | Operators | Yes |
| `anvil` | Opens an anvil. | `zn.items.anvil` | Operators | No |
| `book` | Unlocks a written book (restores its generation to original). | `zn.items.book` | Operators | No |
| `break` | Breaks the block you are looking at. | `zn.items.break` | Operators | No |
| `clearinventory` | Clears the inventory of a player; defaults to yourself. | `zn.items.clearinventory` | Operators | Yes |
| `condense` | Condenses items into their block form. | `zn.items.condense` | Operators | No |
| `editsign` | Rewrites a line of the sign you are looking at: editsign <1-4> <text>. | `zn.items.editsign` | Operators | No |
| `item` | Gives an item by material name: item <material> [amount]. | `zn.items.item` | Operators | No |
| `itemdb` | Shows the material and amount of the item in your main hand. | `zn.items.itemdb` | Everyone | No |
| `skull` | Gives you a player head of the target player, or of yourself. | `zn.items.skull` | Operators | No |
| `spawner` | Changes the type of the spawner you are looking at: spawner <mob>. | `zn.items.spawner` | Operators | No |

## Clans

Route: `/zn clans`. All Clans commands are player-only. The module permission is `zn.clans.player`,
held by everyone by default. Administrative actions also need `zn.admin`. Running the
command without an action opens the clan menu when dialogs are enabled.

| Action | Syntax | Description | Permission | Default | Console |
|---|---|---|---|---|---|
| `create` | `<name>` | Creates a clan. | `zn.clans.player` | Everyone | No |
| `disband` | none | Disbands your clan. | `zn.clans.player` | Everyone | No |
| `invite` | `<player>` | Invites an online player. | `zn.clans.player` | Everyone | No |
| `color` | `[colour\|#RRGGBB\|default]` | The leader picks the clan tag colour; without an argument it opens the palette. | `zn.clans.player` | Everyone | No |
| `accept` | none | Accepts a clan invitation. | `zn.clans.player` | Everyone | No |
| `kick` | `<player>` | Removes a member. | `zn.clans.player` | Everyone | No |
| `leave` | none | Leaves your clan. | `zn.clans.player` | Everyone | No |
| `ally` | `<add\|remove> <clan>` | Adds or removes an alliance. | `zn.clans.player` | Everyone | No |
| `rival` | `<add\|remove> <clan>` | Adds or removes a rivalry. | `zn.clans.player` | Everyone | No |
| `rank` | `create <rank> \| delete <rank> \| set <player> <rank> \| list` | Manages clan ranks. | `zn.clans.player` | Everyone | No |
| `home` | none | Teleports to the clan home. | `zn.clans.player` | Everyone | No |
| `home-set`, `sethome` | none | Sets the clan home at the current position. | `zn.clans.player` | Everyone | No |
| `description` | `<text>` | Sets the clan description. | `zn.clans.player` | Everyone | No |
| `verify` | `<clan>` | Marks a clan as verified. | `zn.clans.player` and `zn.admin` | Operators | No |
| `ban` | `<player>` | Bans a player from clans. | `zn.clans.player` and `zn.admin` | Operators | No |
| `unban` | `<player>` | Lifts a clan ban. | `zn.clans.player` and `zn.admin` | Operators | No |
| `ff` | `<on\|off>` | Turns your personal friendly fire on or off. | `zn.clans.player` | Everyone | No |
| `clanff` | `<on\|off>` | Turns friendly fire inside the clan on or off. | `zn.clans.player` | Everyone | No |
| `globalff` | `<on\|off>` | Turns global friendly fire on or off. | `zn.clans.player` and `zn.admin` | Operators | No |
| `bb` | `[text]` | Posts to the clan bulletin board, or shows it when no text is given. | `zn.clans.player` | Everyone | No |
| `stats` | `[clan]` | Shows the statistics of a clan (yours without a name). | `zn.clans.player` | Everyone | No |
| `roster` | `<clan>` | Shows the members of a clan. | `zn.clans.player` | Everyone | No |
| `list` | none | Lists the clans. | `zn.clans.player` | Everyone | No |
| `lookup` | `<player>` | Shows the clan of an online player. | `zn.clans.player` | Everyone | No |
| `regroup` | none | Teleports online clan members to you. | `zn.clans.player` | Everyone | No |
| `mute` | `<player>` | Stops a member from writing in clan chat (leaders only). | `zn.clans.player` | Everyone | No |
| `unmute` | `<player>` | Lets a muted member write in clan chat again (leaders only). | `zn.clans.player` | Everyone | No |
| `kills` | none | Shows your clan kills. | `zn.clans.player` | Everyone | No |
| `mostkilled` | none | Shows who your clan has killed most. | `zn.clans.player` | Everyone | No |
| `coords` | none | Shows the coordinates of online clan members. | `zn.clans.player` | Everyone | No |
| `vitals` | none | Shows the health and food of online clan members. | `zn.clans.player` | Everyone | No |
| `rivalries` | none | Lists your clan rivals. | `zn.clans.player` | Everyone | No |
| `profile`, `info` | `[clan]` | Shows the profile of a clan; defaults to your own. | `zn.clans.player` | Everyone | No |
| `chat` | `<text>` | Sends a message to the online members of your clan. | `zn.clans.player` | Everyone | No |
| `rename` | `<name>` | Renames your clan. | `zn.clans.player` | Everyone | No |
| `help` | none | Lists the clan subcommands. | `zn.clans.player` | Everyone | No |
| `menu`, `settings` | none | Opens the clan menu. The menu asks for confirmation before leaving a clan; the `leave` command does not. | `zn.clans.player` | Everyone | No |

## Chat

Route: `/zn chat`. All Chat commands are player-only. While typing in chat, `[item]`,
`[inv]` and `[ender]` are replaced by the held item and by clickable inventory and ender
chest links.

| Action | Syntax | Description | Permission | Default | Console |
|---|---|---|---|---|---|
| `/zn chat`, `menu` | none | Opens the Chat menu when dialogs are enabled. | none | Everyone | No |
| `shout` | `[on\|off]` | Toggles, or sets, chatting to the whole server instead of nearby players. | `zn.chat.shout` | Operators | No |
| `toggle` | `[on\|off]` | Toggles, or sets, hiding chat messages for yourself. | `zn.chat.toggle` | Everyone | No |
| `mentions` | `[on\|off]` | Toggles, or sets, whether `@mention` alerts reach you. | none | Everyone | No |
| `clear` | none | Clears the chat of every logged-in player who lacks `zn.chat.bypass.clear` and announces who did it. | `zn.chat.admin.clear` | Operators | No |
| `mute` | none | Toggles a global chat mute and announces it. | `zn.chat.admin.mute` | Operators | No |

## Inventory

Route: `/zn inventory`. All Inventory commands are player-only. The `/zn inventory` route needs
`zn.inventory.see` to be entered, in addition to the node of the action. All nodes are held by operators by default.

| Action | Syntax | Description | Permission | Default | Console |
|---|---|---|---|---|---|
| `/zn inventory`, `menu` | none | Opens the Inventory dialog menu (`cmd.dialogs_unavailable` if unavailable). | `zn.inventory.see` | Operators | No |
| `see` | `<player>` | Opens the inventory of a player; for an offline player, the last saved state (editable when `inspector.allow-modification` is true, applied on next join). | `zn.inventory.see` | Operators | No |
| `endersee` | `<player>` | Opens the ender chest of a player; for an offline player, the last saved state. | `zn.inventory.see` | Operators | No |
| `clear` | `[player]` | Clears the inventory of an online player; defaults to yourself. | `zn.inventory.clear` | Operators | No |
| `enderclear` | `<player>` | Clears the ender chest of an online player. | `zn.inventory.clear` | Operators | No |
| `clone` | `<source> <target>` | Copies the inventory of one online player to another. | `zn.inventory.clone` | Operators | No |
| `enderclone` | `<source> <target>` | Copies the ender chest of one online player to another. | `zn.inventory.clone` | Operators | No |
| `give` | `<player> <material> [amount]` | Gives items to an online player. | `zn.inventory.give` | Operators | No |
| `endergive` | `<player> <material> [amount]` | Adds items to the ender chest of an online player. | `zn.inventory.give` | Operators | No |
| `rollback` | `[player]` | Restores the inventory of the latest snapshot of the player. Without a player it opens the snapshot browser when dialogs are active, or restores the caller's own latest snapshot otherwise. | `zn.inventory.rollback` | Operators | No |
| `snapshot` | `[player]` | Saves a manual snapshot of an online player; defaults to yourself. | `zn.inventory.rollback` | Operators | No |
| `snapshots` | `[player]` | Opens the snapshot browser, or the snapshot list of a player (printed in chat when dialogs are unavailable). | `zn.inventory.rollback` | Operators | No |
| `preview` | `<player> <id> [inventory\|enderchest]` | Opens a read-only view of a saved inventory or ender chest. | `zn.inventory.rollback` | Operators | No |
| `restore` | `<player> <id> [inventory\|enderchest\|all]` | Restores a snapshot; offline players get it on their next join. Defaults to `all`. | `zn.inventory.rollback` | Operators | No |
| `reload` | none | Reloads the inventory settings and removes snapshots past the retention limits. | `zn.inventory.admin` | Operators | No |

## ItemEdit

Route: `/zn itemedit`. All ItemEdit commands are player-only and need
`zn.itemedit.admin`, held by operators by default; the alias node `zellysnexus.itemedit`
grants it. Most actions edit the item in the main hand.

| Action | Syntax | Description | Permission | Default | Console |
|---|---|---|---|---|---|
| `/zn itemedit`, `menu` | none | Opens the item editor when dialogs are enabled. Running `/zn itemedit` without an action does the same. | `zn.itemedit.admin` | Operators | No |
| `rename` | `<name>` | Renames the held item. | `zn.itemedit.admin` | Operators | No |
| `lore` | `add <text> \| set <line> <text> \| clear` | Adds, replaces or clears lore lines; line numbers start at 0 and the line limit is configurable. | `zn.itemedit.admin` | Operators | No |
| `enchant` | `<enchantment> <level>` | Adds an enchantment to the held item. | `zn.itemedit.admin` | Operators | No |
| `unbreakable` | `[true\|false]` | Toggles, or sets, the unbreakable flag. | `zn.itemedit.admin` | Operators | No |
| `attribute` | `add <attribute> <amount> [slot] [operation] \| remove <attribute>` | Adds or removes an attribute modifier. | `zn.itemedit.admin` | Operators | No |
| `custommodeldata` | `<number>` | Sets the custom model data. | `zn.itemedit.admin` | Operators | No |
| `flags` | `add <flag> \| remove <flag> \| clear` | Adds, removes or clears item flags. | `zn.itemedit.admin` | Operators | No |
| `amount` | `<1-99>` | Sets how many items the held stack holds. | `zn.itemedit.admin` | Operators | No |
| `damage` | `<number> \| reset` | Sets how much durability the held item has lost. | `zn.itemedit.admin` | Operators | No |
| `maxdurability` | `<number> \| reset` | Sets the maximum durability of the held item. | `zn.itemedit.admin` | Operators | No |
| `maxstacksize` | `<1-99> \| reset` | Sets how many of the held item fit in one slot. | `zn.itemedit.admin` | Operators | No |
| `glow` | `true \| false \| reset` | Forces or hides the enchantment glint. | `zn.itemedit.admin` | Operators | No |
| `rarity` | `common \| uncommon \| rare \| epic \| reset` | Sets the rarity, which colors the item name. | `zn.itemedit.admin` | Operators | No |
| `itemmodel` | `<namespace:key> \| reset` | Makes the item use another item model, such as one from a resource pack. | `zn.itemedit.admin` | Operators | No |
| `hidetooltip` | `true \| false` | Hides or shows the whole tooltip. | `zn.itemedit.admin` | Operators | No |
| `color` | `#RRGGBB \| r,g,b \| reset` | Colors leather armor or potions. | `zn.itemedit.admin` | Operators | No |
| `skullowner` | `<player> \| reset` | Sets whose head a player head shows. | `zn.itemedit.admin` | Operators | No |
| `repaircost` | `<number> \| reset` | Sets the anvil repair cost in levels. | `zn.itemedit.admin` | Operators | No |
| `info` | none | Shows the type, model data, flags and enchantments of the held item. | `zn.itemedit.admin` | Operators | No |
| `import` | `<data>` | Adds an item from its Base64-encoded form to your inventory. | `zn.itemedit.admin` | Operators | No |
| `storage` | `list \| save <key> \| get <key> \| delete <key>` | Saves the held item under a key, gives a saved item, deletes it or lists the keys. | `zn.itemedit.admin` | Operators | No |
| `serveritem` | `create <key> \| give <key> [player] [amount]` | Saves the held item as a server item, or gives a server item to yourself or another online player. | `zn.itemedit.admin` | Operators | No |

## Tab

Route: `/zn tab`. All Tab commands are
player-only.

| Action | Syntax | Description | Permission | Default | Console |
|---|---|---|---|---|---|
| `menu` / default | none | Opens the Tab menu when dialogs are enabled. Running `/zn tab` without an action does the same. | none | Everyone | No |
| `info` | none | Shows the number of teams and online players. | none | Everyone | No |
| `reload` | none | Reloads the tab list for every online player. | `zn.admin.reload` | Operators | No |
| `toggle` | `[on\|off]` | Toggles the custom tab list for yourself. | none | Everyone | No |
| `bossbar` | `<text>` | Broadcasts a boss bar message to every player. | `zn.admin.reload` | Operators | No |
| `placeholders` | none | Lists every argument you can use in header, footer, sidebar and boss bar lines. | none | Everyone | Yes |
| `/zn sidebar` | none | Hides or shows your sidebar scoreboard; kept across restarts. | `zn.tab.sidebar` | Everyone | No |

## Economy

Route: `/zn economy [balance|pay|paytoggle|baltop|eco|help]` (the short forms `/zn balance`, `/zn pay`... also work), available while the `economy` module is on (off by default).

| Command | Syntax | Description | Permission | Default | Console |
|---|---|---|---|---|---|
| `/zn balance` | `[player]` | Shows your balance, or another player's with `zn.economy.balance.others`. | `zn.economy.balance` | Everyone | Yes (with a player) |
| `/zn pay` | `<player> <amount>` | Pays an online or known player. | `zn.economy.pay` | Everyone | No |
| `/zn paytoggle` | `[on\|off]` | Accepts or refuses payments from other players; without an argument it switches. `/zn eco` still works on players who refuse. | `zn.economy.pay` | Everyone | No |
| `/zn baltop` | `[page]` | Lists the highest balances. | `zn.economy.baltop` | Everyone | Yes |
| `/zn eco` | `give\|take\|set <player> <amount>` | Changes a balance. | `zn.economy.admin` | Operators | Yes |
| `/zn economy` | none | Opens the Economy dialog. | `zn.economy.balance` | Everyone | No |

## Trades

Route: `/zn trade [...]`, available while the `trades` module is on (off by default). Full behaviour: [Trades](modules/trades.md).

| Command | Syntax | Description | Permission | Default | Console |
|---|---|---|---|---|---|
| `/zn trade` | `[menu]` | Opens the running trade, or the trade menu. | `zn.trade` | Everyone | No |
| `/zn trade` | `<player>` | Sends a trade request to a nearby player. | `zn.trade` | Everyone | No |
| `/zn trade` | `accept\|deny` | Answers the pending request. | `zn.trade` | Everyone | No |
| `/zn trade` | `toggle` | Accepts or refuses trade requests. | `zn.trade` | Everyone | No |
| `/zn trade` | `add [amount]` | Offers the held stack, or part of it. | `zn.trade` | Everyone | No |
| `/zn trade` | `remove [all]` | Takes back the held stack, or the whole offer. | `zn.trade` | Everyone | No |
| `/zn trade` | `money <amount>` | Sets the money you offer. | `zn.trade` | Everyone | No |
| `/zn trade` | `ready [off]` | Marks or unmarks yourself as ready. | `zn.trade` | Everyone | No |
| `/zn trade` | `confirm` | Confirms the trade after both are ready. | `zn.trade` | Everyone | No |
| `/zn trade` | `cancel` | Ends the trade. | `zn.trade` | Everyone | No |
| `/zn trade` | `log` | Shows the latest completed trades. | `zn.trade.admin` | Operators | Yes |

## Integrations

Route: `/zn integrations`. All
Integrations commands are player-only and need `zn.admin.integrations`, held by operators
by default.

| Action | Syntax | Description | Permission | Default | Console |
|---|---|---|---|---|---|
| `menu` / default | none | Opens the Integrations menu when dialogs are enabled. Running `/zn integrations` without an action does the same. | `zn.admin.integrations` | Operators | No |
| `perms` | `<player>` | Shows the LuckPerms primary group and prefix of an online player. | `zn.admin.integrations` | Operators | No |
| `bedrock` | `<player>` | Reports whether an online player joined through Floodgate. | `zn.admin.integrations` | Operators | No |
| `discord` | `[on\|off]` | Shows or switches the Discord relay through DiscordSRV (`discordsrv.enabled`). | `zn.admin.integrations` | Operators | No |
| `status` | none | Reports whether LuckPerms, Floodgate, PlaceholderAPI, Zelly's Guard, Multiverse-Core, Vault, DiscordSRV and ViaVersion are installed. | `zn.admin.integrations` | Operators | No |

## Debug

Route: `/zn debug`. The Debug module is disabled by default; enable it with
`enabled: true` in `modules/admin/debug/config.yml` and restart the server. Each run saves a dated report under the plugin data folder.

| Action | Syntax | Description | Permission | Default | Console |
|---|---|---|---|---|---|
| default | `[area]` | Runs the self-tests of an area, or of every area when none is given. The areas are `translation`, `auth`, `clans`, `files`, `toolkit`, `threads`, `world` and `all`. | `zn.debug` | Operators | Yes |
| `menu` | none | Opens the diagnostics menu for players when dialogs are enabled. | `zn.debug` | Operators | Yes |

Menu checks run with a simulated player, so the result is the same with or without players online.

## ServerControl

Route: `/zn servercontrol`.
Controls automated server shutdown and restart sequences with countdown broadcasts.

| Action | Syntax | Description | Permission | Default | Console |
|---|---|---|---|---|---|
| `/zn servercontrol` | none | Opens the Server Control management menu for players; console prints status. | `zn.admin.owner` | Operators | Yes |
| `menu` | none | Opens the Server Control menu explicitly. | `zn.admin.owner` | Operators | No |
| `stop` | `[seconds] [reason]` | Initiates an automated shutdown countdown with broadcasts. | `zn.admin.owner` | Operators | Yes |
| `restart` | `[seconds] [reason]` | Initiates an automated restart countdown with broadcasts. | `zn.admin.owner` | Operators | Yes |
| `cancel` | none | Cancels any currently running shutdown or restart countdown. | `zn.admin.owner` | Operators | Yes |
| `status` | none | Displays the current countdown status and remaining seconds. | `zn.admin.owner` | Operators | Yes |

## MOTD

Route: `/zn motd`.
Customizes the multiplayer server list MOTD lines, icon, and switchable presets.

| Action | Syntax | Description | Permission | Default | Console |
|---|---|---|---|---|---|
| `/zn motd` | none | Sends the rendered MOTD preview in chat for console, or opens the editor menu for players. | `zn.admin.t3` | Operators | Yes |
| `preview` | none | Sends the rendered MiniMessage MOTD preview in chat. | `zn.admin.t3` | Operators | Yes |
| `edit` / `menu` | none | Opens the MOTD configuration dialog/menu. | `zn.admin.t3` | Operators | No |
| `setline` | `<1\|2> <text>` | Updates line 1 or line 2 of the MOTD directly. | `zn.admin.t3` | Operators | Yes |
| `preset` | `<name>` | Switches active MOTD to a named preset from configuration. | `zn.admin.t3` | Operators | Yes |
| `icon` | `<filename>` | Changes server icon from `modules/community/motd/icons/`. | `zn.admin.t3` | Operators | Yes |
| `reload` | none | Reloads the MOTD settings and presets from `modules/community/motd/config.yml`. | `zn.admin.t3` | Operators | Yes |

## Jail

Route: `/zn jail`.
Imprisonment moderation system for penalizing disruptive players.

| Action | Syntax | Description | Permission | Default | Console |
|---|---|---|---|---|---|
| `/zn jail` | none | Opens the Jail management menu for players, or lists cells in console. | `zn.admin.t1` | Operators | Yes |
| `menu` | none | Opens the interactive Jail dialog. | `zn.admin.t1` | Operators | No |
| `list` | none | Lists all established jail locations. | `zn.admin.t1` | Operators | Yes |
| `set` | `<name>` | Sets a new jail cell at the player's current location. | `zn.admin.t1` | Operators | No |
| `del` | `<name>` | Deletes an established jail cell. | `zn.admin.t1` | Operators | Yes |
| `player` | `<player> <jail> [duration] [reason]` | Imprisons a player in a specific jail cell. | `zn.admin.t1` | Operators | Yes |
| `unjail` | `<player>` | Releases an imprisoned player and returns them to their previous spot. | `zn.admin.t1` | Operators | Yes |
| `jailed` | none | Lists all currently imprisoned players and remaining sentence durations. | `zn.admin.t1` | Operators | Yes |

## Homes

Route: `/zn homes`.
Dedicated personal teleportation home points.

| Action | Syntax | Description | Permission | Default | Console |
|---|---|---|---|---|---|
| `/zn homes` | none | Opens the personal homes browser menu. | `zn.homes.use` | Everyone | No |
| `menu` | none | Opens the homes menu explicitly. | `zn.homes.use` | Everyone | No |
| `list` | none | Lists the names of all homes set by the player. | `zn.homes.use` | Everyone | No |
| `set` | `[name]` | Sets a home at the player's current location (default name: `home`). | `zn.homes.use` | Everyone | No |
| `del` | `[name]` | Deletes the specified home (default: `home`). | `zn.homes.use` | Everyone | No |
| `tp` | `[name]` | Teleports to the specified home with warmup delay (default: `home`). | `zn.homes.use` | Everyone | No |
| `tp` | `<player> <home>` | Visits a home that another player made public. Also in the homes menu: **Visit public homes**. | `zn.homes.use` | Everyone | No |
| `rename` | `<old> <new>` | Renames an existing home. | `zn.homes.use` | Everyone | No |
| `public` | `<name> <true\|false>` | Toggles whether a home is publicly accessible. | `zn.homes.use` | Everyone | No |
| `player` | `<target>` | Lists all homes set by another player. | `zn.homes.admin` | Operators | Yes |

## Warps

Route: `/zn warps`.
Public and staff warp destinations.

| Action | Syntax | Description | Permission | Default | Console |
|---|---|---|---|---|---|
| `/zn warps` | none | Opens the interactive warp browser menu. | `zn.warps.use` | Everyone | No |
| `menu` | none | Opens the warp browser explicitly. | `zn.warps.use` | Everyone | No |
| `list` | none | Lists all accessible warps. | `zn.warps.use` | Everyone | Yes |
| `tp` | `<name>` | Teleports to the specified warp destination with warmup delay. | `zn.warps.use` / `zn.warps.<name>` | Everyone | No |
| `info` | `<name>` | Displays coordinates and world of the warp destination. | `zn.warps.use` | Everyone | Yes |
| `set` | `<name>` | Sets a warp destination at the player's location. | `zn.warps.admin` | Operators | No |
| `del` | `<name>` | Deletes an existing warp destination. | `zn.warps.admin` | Operators | Yes |
| `rename` | `<old> <new>` | Renames an existing warp destination. | `zn.warps.admin` | Operators | Yes |
| `holograms` | `[on\|off]` | Shows or switches the floating names over warps and spawns (`holograms.enabled`). | `zn.warps.admin` | Operators | Yes |

## Join

Route: `/zn join`. From console, any `/zn join` call prints the unique player count.

| Subcommand | Description | Permission | Default | Console |
|---|---|---|---|---|
| none / `menu` | Opens the Join settings dialog for players, or prints the unique count in console. | `zn.admin` | Operators | Yes |
| `stats` / `unique` | Shows the total unique joined players count. | `zn.admin` | Operators | Yes |
| `test` | Previews the configured join flow on yourself. | `zn.admin` | Operators | No |

## Updater

Route: `/zn updater`. From console, any `/zn updater` call runs an immediate update check.

| Subcommand | Description | Permission | Default | Console |
|---|---|---|---|---|
| none / `menu` | Opens the Updater dialog for players, or triggers a check in console. | `zn.admin` | Operators | Yes |
| `check` | Starts an update check immediately. | `zn.admin` | Operators | Yes |

## Complete Granular Permissions Registry

Beyond the per-command permissions above, the following nodes are declared or checked in code:

| Group | Permission | Default |
|---|---|---|
| Admin Tiers & Core | `zn.admin` | Operators |
| Admin Tiers & Core | `zn.admin.t1` | Operators |
| Admin Tiers & Core | `zn.admin.t2` | Operators |
| Admin Tiers & Core | `zn.admin.t3` | Operators |
| Admin Tiers & Core | `zn.admin.owner` | Operators |
| Admin Tiers & Core | `zn.screens.admin` | Operators |
| Admin Tiers & Core | `zn.admin.custom` | Nobody (off) |
| Admin Tiers & Core | `zn.admin.reload` | Operators |
| Admin Tiers & Core | `zn.admin.integrations` | Operators |
| Admin Tiers & Core | `zn.debug` | Operators |
| Auth & AntiBot | `zn.data.admin` | Operators |
| Auth & AntiBot | `zn.auth.player` | Everyone |
| Auth & AntiBot | `zn.auth.admin` | Operators |
| Auth & AntiBot | `zn.antibot.admin` | Operators |
| Auth & AntiBot | `zn.antibot` | Operators (alias node) |
| Chat | `zn.chat.toggle` | Everyone |
| Chat | `zn.chat.shout` | Operators |
| Chat | `zn.chat.admin.clear` | Operators |
| Chat | `zn.chat.admin.mute` | Operators |
| Chat | `zn.chat.color` | Operators |
| Chat | `zn.chat.minimessage` | Operators |
| Chat | `zn.chat.bypass.cooldown` | Operators |
| Chat | `zn.chat.bypass.mute` | Operators |
| Chat | `zn.chat.bypass.clear` | Operators |
| Chat | `zn.chat.group.admin` | Not stated |
| Chat | `zn.chat.group.mod` | Not stated |
| Chat | `zn.chat.group.vip` | Not stated |
| Clans, Homes & Warps | `zn.clans.player` | Everyone |
| Clans, Homes & Warps | `zn.homes.use` | Everyone |
| Clans, Homes & Warps | `zn.homes.set` | Everyone |
| Clans, Homes & Warps | `zn.homes.delete` | Everyone |
| Clans, Homes & Warps | `zn.homes.rename` | Everyone |
| Clans, Homes & Warps | `zn.homes.public` | Everyone |
| Clans, Homes & Warps | `zn.homes.bypass.cooldown` | Operators |
| Clans, Homes & Warps | `zn.homes.bypass.warmup` | Operators |
| Clans, Homes & Warps | `zn.homes.bypass.limit` | Operators |
| Clans, Homes & Warps | `zn.homes.limit.unlimited` | Operators |
| Clans, Homes & Warps | `zn.homes.admin` | Operators |
| Clans, Homes & Warps | `zn.warps.use` | Everyone |
| Clans, Homes & Warps | `zn.warps.admin` | Operators |
| Clans, Homes & Warps | `zn.warps.bypass.warmup` | Operators |
| Inventory & ItemEdit | `zn.inventory.see` | Operators |
| Inventory & ItemEdit | `zn.inventory.give` | Operators |
| Inventory & ItemEdit | `zn.inventory.clear` | Operators |
| Inventory & ItemEdit | `zn.inventory.clone` | Operators |
| Inventory & ItemEdit | `zn.inventory.rollback` | Operators |
| Inventory & ItemEdit | `zn.inventory.admin` | Operators |
| Inventory & ItemEdit | `zn.itemedit.admin` | Operators |
| Toolkit & Standalone Admin Modules | `zn.toolkit.admin` | Operators |
| Toolkit & Standalone Admin Modules | `zn.toolkit.mod` | Operators |
| Toolkit & Standalone Admin Modules | `zn.toolkit.heal` | Operators |
| Toolkit & Standalone Admin Modules | `zn.toolkit.feed` | Operators |
| Toolkit & Standalone Admin Modules | `zn.toolkit.fly` | Operators |
| Toolkit & Standalone Admin Modules | `zn.toolkit.god` | Operators |
| Toolkit & Standalone Admin Modules | `zn.toolkit.workbench` | Operators |
| Toolkit & Standalone Admin Modules | `zn.toolkit.enderchest` | Operators |
| Toolkit & Standalone Admin Modules | `zn.toolkit.disposal` | Operators |
| Toolkit & Standalone Admin Modules | `zn.toolkit.hat` | Operators |
| Toolkit & Standalone Admin Modules | `zn.toolkit.rtp` | Operators |
| Toolkit & Standalone Admin Modules | `zn.toolkit.bypass.cooldown` | Operators |
| Toolkit & Standalone Admin Modules | `zn.toolkit.bypass.warmup` | Operators |
| Toolkit & Standalone Admin Modules | `zn.jail.admin` | Operators |
| Toolkit & Standalone Admin Modules | `zn.kit.admin` | Operators |
| Toolkit & Standalone Admin Modules | `zn.motd.admin` | Operators |
| Toolkit & Standalone Admin Modules | `zn.servercontrol.admin` | Operators |
| Economy, Tab & Social | `zn.economy.balance` | Everyone |
| Economy, Tab & Social | `zn.economy.balance.others` | Operators |
| Economy, Tab & Social | `zn.economy.pay` | Everyone |
| Economy, Tab & Social | `zn.economy.baltop` | Everyone |
| Economy, Tab & Social | `zn.economy.admin` | Operators |
| Economy, Tab & Social | `zn.tab.sidebar` | Everyone |
| Economy, Tab & Social | `zn.toolkit.afk.exempt` | Operators |
| Economy, Tab & Social | `zn.trade` | Everyone |
| Economy, Tab & Social | `zn.trade.admin` | Operators |
