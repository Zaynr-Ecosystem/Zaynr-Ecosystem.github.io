# Configuration

Zelly's Guard uses a fully modular architecture. Global settings live in `config.yml`, while each of its 14 feature modules owns an isolated configuration file under `modules/<group>/<module>/config.yml`. Multi-world rules and profiles are managed through `modules/world/worlds/config.yml`. Files are automatically merged on startup and reloaded with `/zg reload`. Module activation switches take effect upon server restart. The player hub is accessible via `/zg user`, staff administration through `/zg admin`, and recommended defaults can be applied using `/zg recommended`.

## Control from the console

Read this before you need it: if a setting blocks players or locks everybody out, the console can still fix it, with no menu and no player online.

| Command | What it does |
|---|---|
| `/zg config modules` | Lists every module with a switch and whether it is on |
| `/zg config disable <module>` | Turns a module off at once |
| `/zg config enable <module>` | Turns a module on at once |
| `/zg config get <module> [setting]` | Shows one setting, or all of them |
| `/zg config set <module> <setting> <value>` | Changes one setting and applies it |

Use `core` as the module name for the settings of `config.yml`. Example, when the blocked block list stops players from building: `zg config disable blacklist`.

`database` has no switch: storage is always on and `storage.type` chooses the engine. `updater` starts off; switching it takes a full server restart. Passwords are shown as dots. A value must have the same kind as the current one and stay inside the limits of the settings menu.

Players with the admin permission can use the same commands. `console_control` limits only the console. Each change answers with one line, and the new value is saved in the module file.

Each module menu also has **What is this?**, which explains the module, its command and an example; `/zg help <module>` prints the same text.

## config.yml

### General

| Key | Default | Notes |
|---|---|---|
| `config-version` | `3` | Config schema version; upgraded automatically |
| `language_file` | `es` | Active language code (`en`, `es` or any `lang/translations_<code>.yml` you add); pick it from the list in Admin hub > Languages or in the settings |
| `fallback_string` | `Unknown translation` | Text shown when a translation is missing |
| `replace_translations` | `true` | On update, add new texts and refresh unedited ones, keeping edited ones |
| `dialog_max_row_width` | `600` | Widest row of buttons in vanilla dialogs, in pixels (300 to 1000). Buttons grow to fit their label up to this limit; 600 fits GUI Scale 3 on 1920x1080, use 460 for GUI Scale 4 |
| `use-menus` | `true` | Bare `/zg` opens the user menu. `false` prints the help instead; `/zg menu` and `/zg admin` still open menus and every feature stays a command |
| `bedrock_forms` | `true` | Bedrock players see native Floodgate forms when Floodgate is installed |
| `setup_notice` | `true` | Admins see the first-start notice until the recommended setup is applied or this key is false |
| `apply_recommended_on_start` | `false` | Apply `recommended all` on the next start, then reset to false |
| `admin_tiers.enabled` | `false` | Segment admin capabilities by tier. False means `zguard.admin` grants every admin capability |
| `blockprot_recommendation` | `true` | Show the recommendation to install BlockProt Reloaded when it is absent. It never controls the link when BlockProt Reloaded is present |
| `colorblind_default` | `false` | Default colorblind display mode |
| `console_control` | `full` | What the server console may do with `/zg config`: `full`, `toggles` (list, enable, disable and read only) or `off`. Players with the admin permission are not affected. See [Control from the console](#control-from-the-console) |
| `auto_reload.enabled` | `true` | Automatically watch and hot-reload changed configuration files |
| `auto_reload.check_interval_seconds` | `3` | Polling interval in seconds for configuration file watching |
| `auto_reload.notify_admins` | `true` | Notify online admins when automatic reloads trigger |
| `logs.keep_days` | `14` | Days to keep the daily files in `logs/` (reloads, migrations); older files are deleted on start |
| `logs.debug` | `false` | Also write detailed lines to `logs/debug/`. Turn it on only while diagnosing a problem |
| `backups.keep` | `10` | Timestamped folders kept in `backups/` |

Menus render natively via Paper Dialogs for Java 26.x players (with an optional client mod interface via Zelly's Nexus), using `DialogAfterAction.NONE` with `ClickCallback.UNLIMITED_USES` (with per-player, per-action idempotency guards on destructive actions) and closing directly via `Audience#closeDialog()` without calling `closeInventory()`, and Bedrock players receive native Floodgate modal forms when Floodgate is present and `bedrock_forms` is `true`.

### Dialog menus and settings search

These apply at once and are edited in `/zg config` > Global Settings. Recommended client setting: GUI Scale 3.

| Key | Default | Notes |
|---|---|---|
| `dialog.sprites` | `true` | Item picture before each button label in vanilla dialogs (clients 1.21.9 or newer) |
| `dialog.sprite_min_protocol` | `773` | Clients below this protocol (known through ViaVersion) get no pictures; 773 is 1.21.9 |
| `dialog.button_width` | `220` | Width of grid buttons, 150 to 300 pixels. Every button of a screen has the same width; a row never passes `dialog_max_row_width` |
| `dialog.fixed_size` | `true` | Every dialog keeps one size (the same row width, two columns) so the mouse does not travel between screens; the client mod always uses one fixed card size. Turn off to let each vanilla screen fit its content. Edit: Admin hub > Configuration > Global settings |
| `dialog.body_width` | `400` | Width of the text above the buttons, in pixels |
| `dialog.page_size` | `12` | Entries per page of the lists, rounded up so every full page ends on a complete row |
| `dialog.text_max_length` | `256` | Most characters a text box of the configuration editor accepts (a longer stored value always opens) |
| `dialog.text_lines` | `4` | Visible lines of the boxes for lists, lore and messages |
| `dialog.colors.on` | `#55FF55` | Colour of switches that are on |
| `dialog.colors.off` | `#AAAAAA` | Colour of switches that are off |
| `dialog.colors.number` | `#55FFFF` | Colour of numbers on buttons |
| `dialog.colors.text` | `#FFFF55` | Colour of text values on buttons |
| `config_search.page_size` | `12` | Search results per page |
| `config_search.min_chars` | `2` | Characters needed before searching |
| `config_search.recent_size` | `6` | Changed settings remembered per admin until the restart; 0 turns it off |

**Finding a setting.** `/zg config` has a search box: type part of a name, key or description (English or Spanish, accents optional) and press **Search**; with the client mod the list filters while you type. **Recent** lists the settings you changed last. `/zg config search <text>` opens the same results, and the console prints `[ZG] module.key = value` lines. Database passwords are shown as dots. Example: `/zg config search cooldown`.

**Editing.** Switches change on click. **Edit this page** changes the switches, numbers and choices of the page with one **Save** (Bedrock players get a form, mod players the vanilla screen). Long values are shown whole in the button tooltip. Every change applies at once, without `/zg reload`; mod screens that are open redraw themselves, vanilla screens show the new value the next time they are drawn.

**Layout.** Screens without pages use one or two columns and end with Back (when opened from another screen) or Close (top-level screen). Paged screens use three columns with Previous, Back or Close, and Next in the last row; only the last page can end short. Buttons sit under section headers (Overview, Use, Setup, People and access, Maintenance); bulk actions come first and destructive ones last, under a Danger zone header, in red and behind a confirmation. Vanilla dialogs cannot draw headers between buttons, so they show the same order without them; the client mod draws the headers. Escape closes any screen except a confirmation. Back on a later page of the configuration screens returns to the previous page; on the first page it leaves the screen.

### Chat look and message delivery

| Key | Default | Notes |
|---|---|---|
| `theme.prefix` | `<#8FD3FF>[ZG]</#8FD3FF>` | Prefix of every chat message (MiniMessage); empty hides it |
| `theme.colors.<role>` | see the file | Hex colour of `text`, `muted`, `success`, `warning`, `error`, `highlight` and `accent` |
| `messages.delivery.kinds.denied` | `actionbar` | Blocked actions: building in a claim, entering it, no permission |
| `messages.delivery.kinds.notice` | `actionbar` | Notices that happen by themselves: claim greeting and farewell, combat tag |
| `messages.delivery.kinds.cooldown` | `actionbar` | Cooldowns and waits |
| `messages.delivery.kinds.result` | `chat` | Confirmations of something you did |
| `messages.delivery.kinds.error` | `chat` | Mistakes and failures |
| `messages.delivery.kinds.info` | `chat` | Help, lists and status |
| `messages.delivery.overrides` | `{}` | One message with its own channel, `<message.key>: chat`, `actionbar`, `title` or `none` |
| `messages.delivery.throttle_ms` | `1500` | The same action bar or title message shows to a player at most once in this many milliseconds; `0` = no limit |
| `messages.delivery.title_times.fade_in` / `stay` / `fade_out` | `5` / `40` / `10` | Title times in ticks (20 ticks = 1 second) |

Every channel is edited in game in Admin hub > Message Delivery (bulk actions, one row per kind, Per Message) or with `/zg messages delivery`. Messages with more than one line always go to chat, and the console always reads chat.

### Privacy

Every free-text box that stores text (claim names, welcome and farewell texts, region names, stone item names and lore) shows a reminder not to type real names, addresses, e-mails or phone numbers. E-mail addresses and phone numbers are detected and blocked or masked before anything is saved, in Java dialogs, Bedrock forms and when the same text is typed as a command (the console is not screened). Coordinates such as `120 64 -300` are not read as phone numbers; names and numbers typed to pick a player, a world or a material are not stored text and are not screened. The filter reduces accidents, it does not guarantee anything. The typed text is never written to the logs. Edit these in game in Admin hub > Configuration > Privacy.

| Key | Default | Notes |
|---|---|---|
| `privacy.pii.warn` | `true` | Show the reminder in text boxes |
| `privacy.pii.mode` | `block` | `block` asks again, `mask` replaces the e-mail or phone with `***`, `off` turns the filter off |
| `privacy.pii.min_phone_digits` | `7` | A group of digits counts as a phone number from this many digits |
| `privacy.export_enabled` | `true` | Let players and admins export the stored data of a player to `data/exports/` |
| `privacy.audit_days` | `365` | Days to keep the lines of `logs/data-deletions.log`; `0` keeps them forever |
| `network.update_checks` | `true` | Ask GitHub for newer releases (`api.github.com`); applies on `/zg reload` |
| `network.metrics_enabled` | `true` | Anonymous bStats statistics (`bstats.org`); applies on restart |

### First-start guide

The setup guide is printed once to the console and sent once to the first administrator who joins. It does not repeat on later starts or after modules are switched. The flags are kept in `data/setup-guide.yml`; delete the file to see the guide again.

### Nexus link

| Key | Default | Notes |
|---|---|---|
| `nexus.follow_language` | `true` | Use the language selected in Zelly's Nexus (applied on start and `/zg reload`) |
| `nexus.integrate_command_and_menu` | `true` | Register Guard inside Zelly's Nexus user/admin hubs when both plugins run |

### Modules (restart required)

Each module controls its `enabled` toggle inside its own `modules/<group>/<module>/config.yml` file.

| Key | Default | Notes |
|---|---|---|
| `modules/admin/integrations/config.yml` | `true` | Ecosystem integration detection and boot report |
| `modules/admin/updater/config.yml` | `true` | Looks for newer releases on GitHub and tells the console and admins; never downloads. Each result (a failure on a private repository, no releases, an update for a version) is told once per server start |
| `modules/admin/debug/config.yml` | `true` | Diagnostics suite |
| `modules/land/regions/config.yml` | `true` | Region engine and boundary protection |
| `modules/land/stones/config.yml` | `true` | Protection stones |
| `modules/land/claims/config.yml` | `true` | Golden shovel claim tool and claim management |
| `modules/world/blacklist/config.yml` | `true` | Experimental block and item restrictions |
| `modules/admin/logging/config.yml` | `true` | Experimental action logging |
| `modules/combat-pvp/combat/config.yml` | `true` | Combat tag and combat log protection |
| `modules/combat-pvp/pvp/config.yml` | `true` | Personal and regional PvP control |
| `modules/land/graves/config.yml` | `true` | Death grave protection and coordinate tracking |
| `modules/world/antixray/config.yml` | `true` | Experimental anti-xray heuristics and mining alerts |
| `modules/world/worlds/config.yml` | `true` | [World profiles](modules/worlds.md), edited with `/zg worlds`; `/zg recommended` turns them on |

A disabled module still registers its commands; using one explains that the module is disabled and shows both ways out (edit its folder or run `/zg recommended <module>`).

### More keys of config.yml

| Key | Default | Description |
|---|---|---|
| `messages.delivery.title_times.fade_in` | `5` | Time of the title in ticks, 20 ticks = 1 second. |
| `messages.delivery.title_times.fade_out` | `10` | Time of the title in ticks, 20 ticks = 1 second. |
| `messages.delivery.title_times.stay` | `40` | Time of the title in ticks, 20 ticks = 1 second. |
| `pranks_enabled` | `false` | Admin pranks |
| `theme.colors.accent` | `8FD3FF` | Chat colour: accent |
| `theme.colors.error` | `FF8A8A` | Chat colour: error |
| `theme.colors.highlight` | `FFB38A` | Chat colour: highlight |
| `theme.colors.muted` | `B0B0B8` | Chat colour: muted |
| `theme.colors.success` | `8FEDB7` | Chat colour: success |
| `theme.colors.text` | `F2F2F2` | Chat colour: text |
| `theme.colors.warning` | `FFE08A` | Chat colour: warning |

## Data folder

`plugins/ZellysGuard/` follows the BlockProt Reloaded layout:

| Folder | Holds |
|---|---|
| `config.yml` | Global settings |
| `modules/<group>/<module>/` | One `config.yml` per module, in its group folder: `land`, `combat-pvp`, `world`, `admin` (the groups of `/zg modules`) |
| `lang/` | Language files |
| `data/` | The SQLite database (`guard.db`) and the shared state; the files only one module owns are in `data/<group>/<module>/` (`graves.yml`, `antixray.txt`, `pending-lock-transfers.yml`) |
| `logs/` | Daily files `guard-YYYY-MM-DD.log` (reloads, migrations); `logs/debug/` holds the debug files |
| `backups/` | A timestamped copy taken before every data migration |

## modules/land/regions/config.yml

| Key | Default | Notes |
|---|---|---|
| `enabled` | `true` | Module switch; requires a restart |
| `max_per_player` | `3` | Maximum regions or claims per player |
| `min_size` | `4` | Minimum claim size in X and Z |
| `max_size` | `500` | Maximum claim size in X and Z |
| `default_auto_expand_vertical` | `true` | Expand claims from bedrock to sky |
| `entry_titles` | `true` | Titles on region enter and leave |
| `visualizer_duration_seconds` | `15` | Boundary particle duration |
| `visualizer_particle` | `FLAME` | Boundary particle type |

## modules/land/claims/config.yml

| Key | Default | Notes |
|---|---|---|
| `enabled` | `true` | Module switch; requires a restart |
| `tool_material` | `GOLDEN_SHOVEL` | Material of the claim creation wand |
| `selection_corner_particle` | `HAPPY_VILLAGER` | Particle displayed at selected corners |
| `protected_blocks.use_blockprot_lockables` | `true` | Visitors cannot place or lock anything BlockProt Reloaded can lock |
| `protected_blocks.use_blockprot_entities` | `true` | Visitors cannot place armor stands and item frames BlockProt Reloaded can protect |
| `protected_blocks.materials` | `SPAWNER, BEACON, CONDUIT, RESPAWN_ANCHOR, ENDER_CHEST` | Extra protected materials, from any plugin |
| `protected_blocks.groups` | `shulker_boxes, containers` | Block groups; `containers` is every block with an inventory |
| `protected_blocks.plugin_hooks` | `true` | Let other plugins deny a visitor's block through `GuardProtectedBlockEvent` |
| `protected_blocks.notice_cooldown_seconds` | `3` | Seconds between two denial notices |
| `block_locks.enabled` | `true` | Locks follow claim trust and the claim menu lists them |
| `block_locks.bind_member_locks` | `false` | A lock made by a member with `build` or more belongs to the owner |
| `block_locks.on_abandon` | `keep` | `keep` or `unlock` the owner's locks when a claim is abandoned, expires or is deleted |
| `block_locks.count_cache_seconds` | `30` | Seconds a claim's lock count is reused |
| `block_locks.locks_per_page` | `8` | Rows per page of the claim locks menu |
| `block_locks.queue_unloaded` | `true` | Lock changes in unloaded areas wait and run when the area loads |
| `default_protection.protected_blocks` | `true` | Visitors cannot place or lock protected blocks until the claim owner changes the flag |
| `default_protection.build` / `interact` / `use` / `chest_access` / `pvp` / `explosions` / `fire` / `mob_griefing` | `true` | Visitor protection of new claims and stones until the owner changes the flag |
| `default_protection.mob_spawning` / `entry` / `item_drop` / `item_pickup` | `false` | Same, off unless you turn it on |

## modules/combat-pvp/combat/config.yml

| Key | Default | Notes |
|---|---|---|
| `enabled` | `true` | Module switch; requires a restart |
| `tag_duration_seconds` | `15` | Combat tag duration after dealing or receiving damage |
| `disable_elytra` | `true` | Prevent elytra flight while tagged |
| `punish_disconnect` | `true` | Punish combat disconnects |
| `punish_action` | `WARN` | Action on combat disconnect: `WARN`, `KILL`, `DROP_INVENTORY`, `DROP_ALL`, `COMMANDS` or `NONE` ([details](modules/combat.md)) |
| `punish_commands` | `[]` | Console commands for `COMMANDS`; `<player>` is replaced with the player name |
| `actionbar_timer` | `true` | Display combat timer in action bar |

## modules/land/graves/config.yml

| Key | Default | Notes |
|---|---|---|
| `enabled` | `true` | Module switch; requires a restart |
| `expiration_minutes` | `60` | Minutes before an unopened grave breaks and drops its items and experience on the ground; `0` never |
| `retain_xp_percent` | `80` | Percentage of experience preserved in the grave |
| `give_compass` | `true` | Give player a compass pointing to their grave |
| `hologram` | `true` | Floating text above the grave with the owner's name |

## modules/combat-pvp/pvp/config.yml

| Key | Default | Notes |
|---|---|---|
| `enabled` | `true` | Module switch; requires a restart |
| `default_enabled` | `true` | Default PvP state for new players |
| `toggle_cooldown_seconds` | `30` | Cooldown period between `/zg pvp` toggles |

## modules/world/antixray/config.yml

| Key | Default | Notes |
|---|---|---|
| `enabled` | `false` | Module switch; requires a restart |
| `alert_staff` | `true` | Alert staff upon suspicious mining patterns |
| `suspicion_threshold` | `10` | Ore-mining rate threshold |

## modules/admin/logging/config.yml

| Key | Default | Notes |
|---|---|---|
| `enabled` | `false` | Module switch; requires a restart |
| `retention_days` | `30` | Days to retain logged actions in database |
| `queue_batch_size` | `100` | In-memory action buffer flush size |

## modules/world/blacklist/config.yml

| Key | Default | Notes |
|---|---|---|
| `enabled` | `false` | Module switch; requires a restart |
| `notify_admins` | `true` | Notify admins on blocked item/block actions |
| `denied_blocks` | `[]` | List of restricted material names |

## modules/admin/database/config.yml

Storage settings take effect on restart.

| Key | Default | Notes |
|---|---|---|
| `enabled` | `true` | Module switch; requires a restart |
| `storage.type` | `sqlite` | `sqlite` or `mysql` |
| `storage.sqlite.file` | `guard.db` | SQLite file name |
| `storage.mysql.host` | `localhost` | MySQL host |
| `storage.mysql.port` | `3306` | MySQL port |
| `storage.mysql.database` | `guard` | MySQL database |
| `storage.mysql.user` | `guard` | MySQL user |
| `storage.mysql.password` | (empty) | MySQL password |
| `storage.mysql.pool_size` | `10` | MySQL pool size |

With `mysql`, Guard connects to MySQL and MariaDB servers through MariaDB Connector/J (LGPL), downloaded at startup. The keys keep their `storage.mysql.` names.

## modules/land/stones/config.yml

| Key | Default | Notes |
|---|---|---|
| `enabled` | `true` | Module switch; requires a restart |
| `require_tag` | `true` | Only tagged stone items create an area |
| `drop_on_break` | `true` | Breaking a stone returns its item |
| `max_per_player` | `5` | Stones per player |
| `tiers.<stone>` | `small`, `medium`, `large` | Block, radius, name, lore, glow, price and item model of each stone; see [Protection Stones](modules/stones.md) |

## modules/world/worlds/config.yml

`WorldProfileService` manages world profiles across distinct server worlds (`pvp` and `peaceful` by default). Multiverse-Core world alias lookup is implemented through reflection, not verified against a real Multiverse-Core jar.

| Key | Default | Notes |
|---|---|---|
| `config-version` | `2` | World profile schema version |
| `enabled` | `false` | Master toggle for world profile service |
| `worlds.pvp.enabled` | `true` | Whether the profile applies |
| `worlds.pvp.world` | `world_pvp` | World the profile applies to |
| `worlds.pvp.alias` | `PvP` | Display name, used by Zelly's Nexus |
| `worlds.pvp.pvp` | `true` | PvP between players (PvP module) |
| `worlds.pvp.claims.enabled` | `true` | Claims can be created |
| `worlds.pvp.claims.max-claims` | `4` | Claims per player; `0` no limit |
| `worlds.pvp.claims.max-size` | `64` | Largest claim side in blocks; `0` no limit |
| `worlds.pvp.keep-inventory` | `false` | Keep items and experience on death (Graves module) |
| `worlds.pvp.allow-pranks` | `true` | Pranks allowed (Guard and Zelly's Nexus) |
| `worlds.pvp.explosions` | `true` | `false`: explosions destroy no blocks, paintings or item frames |
| `worlds.pvp.mob-spawning` | `true` | `false`: no natural mob spawning |
| `worlds.pvp.difficulty` | (empty) | `PEACEFUL`, `EASY`, `NORMAL`, `HARD`; empty leaves the world as it is |
| `worlds.pvp.game-mode` | (empty) | Mode set on entering, except with `zguard.bypass`; empty changes nothing |
| `worlds.pvp.respawn-world` | (empty) | World where players who die here respawn (bed and anchor win) |
| `worlds.pvp.spawn.x` | (empty) | Respawn point X; needs X, Y and Z |
| `worlds.pvp.spawn.y` | (empty) | Respawn point Y |
| `worlds.pvp.spawn.z` | (empty) | Respawn point Z |
| `worlds.pvp.spawn.yaw` | `0` | Direction faced, degrees |
| `worlds.pvp.spawn.pitch` | `0` | Look angle, degrees |
| `worlds.pvp.border.size` | (empty) | World border width in blocks; empty leaves the border |
| `worlds.pvp.border.center-x` | `0` | Border centre X |
| `worlds.pvp.border.center-z` | `0` | Border centre Z |
| `worlds.pvp.blockprot-reloaded.enabled` | `true` | Players may lock blocks (BlockProt Reloaded) |
| `worlds.pvp.blockprot-reloaded.max-locks` | `0` | Block locks per player in this world; `0` no limit |
| `worlds.peaceful.enabled` | `true` | Whether the profile applies |
| `worlds.peaceful.world` | `world_peaceful` | World the profile applies to |
| `worlds.peaceful.alias` | `Peaceful` | Display name, used by Zelly's Nexus |
| `worlds.peaceful.pvp` | `false` | PvP between players (PvP module) |
| `worlds.peaceful.claims.enabled` | `true` | Claims can be created |
| `worlds.peaceful.claims.max-claims` | `8` | Claims per player; `0` no limit |
| `worlds.peaceful.claims.max-size` | `64` | Largest claim side in blocks; `0` no limit |
| `worlds.peaceful.keep-inventory` | `true` | Keep items and experience on death (Graves module) |
| `worlds.peaceful.allow-pranks` | `false` | Pranks allowed (Guard and Zelly's Nexus) |
| `worlds.peaceful.explosions` | `true` | `false`: explosions destroy no blocks, paintings or item frames |
| `worlds.peaceful.mob-spawning` | `true` | `false`: no natural mob spawning |
| `worlds.peaceful.difficulty` | (empty) | `PEACEFUL`, `EASY`, `NORMAL`, `HARD`; empty leaves the world as it is |
| `worlds.peaceful.game-mode` | (empty) | Mode set on entering, except with `zguard.bypass`; empty changes nothing |
| `worlds.peaceful.respawn-world` | (empty) | World where players who die here respawn (bed and anchor win) |
| `worlds.peaceful.spawn.x` | (empty) | Respawn point X; needs X, Y and Z |
| `worlds.peaceful.spawn.y` | (empty) | Respawn point Y |
| `worlds.peaceful.spawn.z` | (empty) | Respawn point Z |
| `worlds.peaceful.spawn.yaw` | `0` | Direction faced, degrees |
| `worlds.peaceful.spawn.pitch` | `0` | Look angle, degrees |
| `worlds.peaceful.border.size` | (empty) | World border width in blocks; empty leaves the border |
| `worlds.peaceful.border.center-x` | `0` | Border centre X |
| `worlds.peaceful.border.center-z` | `0` | Border centre Z |
| `worlds.peaceful.blockprot-reloaded.enabled` | `true` | Players may lock blocks (BlockProt Reloaded) |
| `worlds.peaceful.blockprot-reloaded.max-locks` | `0` | Block locks per player in this world; `0` no limit |

## BlockProt Reloaded

Guard works without BlockProt Reloaded, but it cannot protect individual blocks on its
own. When the plugin named `BlockProtReloaded` is installed and enabled,
Guard links to it; when it is absent, the console and `/zg blockprot` show a recommendation controlled by `blockprot_recommendation`. Direct menu access is available via `/zg blockprot`.

## In-game editor

`/zg config` (or Admin hub > Configuration) opens the editor. The first screen lists the
module switches; bulk actions (Enable All / Disable All, Apply Recommended Defaults) come
first and always ask for confirmation. Inside a module, large files open on a list of
sections (for example `track` in logging); each option shows a readable name, a coloured
value (green check on, red cross off, `(empty)` when blank) and a tooltip with what it does,
its unit (seconds, ticks, blocks...) and its allowed range. Long lists are paged with a fixed
Previous / Next row, the page number is in the title, and Back or Close sits in the footer.

## When menus are unavailable

If the server's Paper build has no dialog API, opening a menu answers in chat: update Paper, or set `use-menus: false` in `config.yml` and use the commands. `/zg about` shows in console, and in chat on such a server, whether dialog menus are available.

## Language files

The `lang/` folder holds `lang.yml` (the list of enabled bundled languages) and the
bundled `translations_en.yml` and `translations_es.yml`, kept at full key parity. On
startup and on reload the bundled files are synchronized into the data folder; with
`replace_translations: true`, newly added keys are merged and shipped texts you never edited are updated (for
example spelling fixes), while texts you edited are preserved. The last shipped copy is
kept in `lang/.shipped/` to tell the two apart.

The plugin data folder contains `config.yml`, `modules/world/worlds/config.yml`, 14 modular
folders under `modules/<group>/<module>/config.yml`, the `lang/` folder, and the database file (`guard.db` by default).
