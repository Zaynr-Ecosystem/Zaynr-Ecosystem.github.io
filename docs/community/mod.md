# Zaynr Client (Fabric 26.3)

!!! warning "Community information, not part of the plugins"
    This section is for members of the community server. Nothing here is part of Zelly's Nexus, Zelly's Guard or BlockProt Reloaded, and none of them needs it.

**Zaynr Client** is an optional Fabric client mod for Java Edition players. It connects to Zelly's Nexus and Zelly's Guard through the `zelly:clientmod` `ui/v1` plugin channel to improve their menus (a login gate on `K` and `M`, a control hub, animations and a custom title screen). The plugins and the server stay fully playable without it, through native Paper dialogs, Floodgate forms and the `/zn`, `/zg` and `/bp` commands.

!!! info "Optional and client-side"
    The mod adds no gameplay changes and is never required. Players without it keep the vanilla menus and the server dialogs. Bedrock players cannot run Fabric mods and use Floodgate forms instead.

## Purpose and philosophy

The server menus are already complete without the mod; Zaynr Client only makes them feel native to the game.

- **One place for everything.** The `K` hub opens every menu of the plugins you can use, in one screen.
- **Same order everywhere.** The mod draws the same dialogs as the server, in the same order, so nothing has to be learned twice.
- **Optional, client-side.** No gameplay changes; leave it out and nothing is missing.
- **Built for current Fabric.** Minecraft 26.3, English and Spanish included.

## Installation requirements

Values below come from the mod's `fabric.mod.json` and `gradle.properties`:

| Requirement | Value |
|---|---|
| Minecraft Java Edition | `~26.3` |
| Fabric Loader | `>=0.19.5` |
| Fabric API | `0.163.0+26.3` |
| Java | `>=25` |
| Artifact | `zaynr-client-0.1.0-alpha.jar` (built with `.\gradlew.bat build` into `build/libs/`) |

1. Install **Fabric Loader** for **Minecraft 26.3** and copy **Fabric API** into your Minecraft `mods/` directory.
2. Copy `zaynr-client-0.1.0-alpha.jar` into `%APPDATA%\.minecraft\mods\` on Windows (or `~/.minecraft/mods/` on Linux).
3. Launch Minecraft 26.3 with Java 25 or newer. Client settings save to `.minecraft/config/zaynr.json`, and edits made on disk are picked up automatically.

## Recommended client settings

Set **GUI Scale** to **3** (Options > Video Settings > GUI Scale). It applies to the plain Minecraft client and to the client with the mod, and the screenshots of the server menus are taken with it.

## Language

The mod follows the game language. Spanish (`es_*`) and English (`en_*`) clients get their own texts, and any other or unknown language falls back to Spanish (`es_es`) for the mod's own keys only, without touching vanilla or other mods' translations. The English and Spanish locale files carry the same keys.

## Credits

A Credits screen is shown once on the first launch (the `menu.creditsShown` flag in `zaynr.json`) and stays reachable at any time from:

- the **Credits** tab of the `K` hub, and
- the **Credits** button of the in-game pause menu.

It names Gianfranco Casado (Gian), for the Play, Options and Quit buttons of the title screen and ideas for server features, and Milo Pavone Pingaro (Zizlar), for the resource pack and the artwork of the main screen. Both work is under CC BY 4.0.

## Login gate on K and M

When the server Auth module is active and the player is not logged in, pressing `K` or `M` opens only the login and register screen (`ZaynrAuthScreen`). Password fields are masked with `*` and are never logged or echoed. The screen rebuilds live when the server sends a new `auth_status`, and once `authenticated` is `true` the keys open the hub and switch the menu mode again.

## Control hub (K key)

The `K` key opens the hub (`ZaynrInGameMenuScreen`) with five tabs, plus `ZN Admin` and `ZG Admin` shortcuts in the header when the server permits them:

| Tab | Contents |
|---|---|
| Travel | Server spawn, personal homes with inline creation, relocation, renaming and deletion (`/zn homes`), public warps (`/zn warps`) and random teleport |
| Clans | Clan overview, clan creation and clan chat input, teleport to the clan home, members and clan stats (`/zn clans`). The leave button asks for a second click ("Confirm leave?") before it runs `/zn clans leave` |
| Protection | Land claims (`/zg claim`), graves (`/zg graves`), PvP status (`/zg pvp`), regions (`/zg region`), protection stones (`/zg stone`) and the BlockProt shortcut (`/zg blockprot`, which needs `use_menus: true` in BlockProt Reloaded) |
| Mod Settings | Client visual and animation preferences |
| Credits | The credits screen |

The `M` key switches between the custom menu and the vanilla menu. The hub is a shortcut: every function it triggers also exists as a server command.

The bar at the bottom of the hub is a console for the answers of the server. A long answer wraps into up to **Console lines** lines (Settings > Speed, 3 by default) and opens over the buttons for a few seconds, or while the pointer is on the bar, so the whole text shows. Click the bar to copy the full text.

## Custom client screens

- **`DialogThemeRenderer`:** dark theme applied to server-driven dialogs.
- **Window frame:** the hub, settings, login, credits, welcome, dialogs and server menus share one window with a title bar and a bevel on all four sides. Hub tabs are as wide as their labels, and paged menus have **◄ Previous** and **Next ►** buttons.
- **`ZaynrMenuScreen`:** renders menus sent by the server over `ui/v1` as a dark dialog: title, breadcrumb and body text, then labelled buttons with the action's icon beside the label (one column for up to four buttons, two columns above that), dropdowns and text fields. Long lists scroll with the mouse wheel; the dialog grows up to the screen width, or uses one column, so that every label is shown whole (a label wider than the screen shows in full in the tooltip). Right-click on a button sends a right-click action. Colours come from one shared pastel palette (`HkTheme`) and button clicks follow `menu.uiSounds`. Buttons fade in when the screen opens and light up on hover. Input labels and hints use translation keys.
    - **Footer row:** `Prev | Back or Close | Next` on every menu. Back (or Close when the screen was not opened from another one) is the single way out; Prev and Next are greyed when there is no other page. There is no Home button.
    - **Menu switch:** a small button in the corner of the title bar changes to the vanilla menu (and `M` or `/zc menu` change it back). It never shares the footer, so no label is pushed out of the dialog.
    - **Forms:** when the server sends a `fields` list, the screen shows each field in the same style (text box, on/off button, slider with steps, dropdown) and one confirm button. Enter in a text box confirms. Servers without this list send single-field screens, which render as before.

## Client-server protocol (`ui/v1`)

The mod talks to the server over the plugin channel `zelly:clientmod`, protocol `ui/v1`:

| Message | Direction | Purpose |
|---|---|---|
| `hello` | client to server | Handshake with the protocol, mod version and supported feature ids (`ui_menus`, `hub`, `auth_gate`, `animations`, `custom_title`) |
| `welcome` | server to client | Confirms the protocol, the active profile (`consumer`) and the enabled features |
| `profile_update` | server to client | Pushes a profile or feature change without rejoining, for example on `/zn reload` |
| `auth_status`, `auth_submit` | both | Login and register state, and the credentials submitted from the login screen |
| `request_hub`, `hub_data` | both | Data for the `K` hub |
| `menu_mode` | client to server | Reports whether the player uses the `custom` or `vanilla` menu |
| `open`, `update`, `action`, `close` | both | Render, refresh, interact with and close a server-driven menu |
| `feedback`, `error` | server to client | Status and error notices |
| `submit_form` (inside `action`) | client to server | Values of a form screen: one entry per `key` of the `fields` list (`text`: the typed text; `toggle`: `true` or `false`; `slider`: the snapped number; `dropdown`: the option id) |

The client enables only the features present in both lists and ignores unknown ids. Server permissions are never inferred from client messages. On vanilla servers, or servers without the channel, the mod runs on its own under the `consumer` profile, and the session state is reset on join and disconnect so a stale login gate or profile never persists.

## Animations

- **`ChatAnimManager`:** the chat slides up into place when a message arrives.
- **`HotbarAnimManager`:** the hotbar selection frame glides between slots and gives a small bounce.
- **`ScreenAnimManager`:** eased entry and exit for screens.
- **`ScrollAnimManager`:** inertia-based wheel scrolling. It moves every vanilla scroll area one frame at a time, so the mouse wheel scrolls server dialogs and not only their scroll bar; turn it off in Settings > Transitions > Smooth scroll to get the vanilla step.
- Smooth hand swapping (its speed is adjustable), a pulsing glow on the container slot under the cursor, dark dialogs, plus a master reduce-motion switch and compatibility with other animation mods.

## Client commands

Everything is also available from the graphical settings, but `/zc` and `/zaynr` offer the same options as client commands:

| Command | Description |
|---|---|
| `/zc help`, `/zc list` | Show the commands, or the current settings and animation flags |
| `/zc gui` | Open the configuration screen |
| `/zc welcome` | Show the welcome screen |
| `/zc reload` | Reload `zaynr.json` from disk |
| `/zc reset` | Restore the visual and animation settings to their defaults |
| `/zc menu <custom\|vanilla>` | Choose the custom or the vanilla menu |
| `/zc disclaimer <true\|false>` | Show or hide the alpha notice at the top of the title screen |
| `/zc motion <true\|false>` | Turn reduced motion on or off |
| `/zc anim <feature> [true\|false]` | Toggle `swapping`, `glow`, `dialogs`, `screen`, `hotbar`, `chat` or `scroll` |
| `/zc speed <feature> <value>` | Set the timing of `screen`, `hotbar`, `chat`, `scroll` or `swapping` |

## Settings panel (K, Mod Settings)

The hub, Mod Settings, login and themed server dialogs share one look: a stone panel (the game's own `stone` texture, so a resource pack restyles it) with raised borders. In Mod Settings, tabs, cards and buttons are raised slabs, and each on/off pill is green when on and grey when off.

| Tab | Option | Values |
|---|---|---|
| General | Menu style | Custom or vanilla |
| General | Custom menu | on or off |
| General | Start screen (image and title) | on or off |
| General | Alpha notice | on or off |
| General | Reduce motion | on or off |
| General | Respect other mods | on or off |
| General | Direct server | address typed in place (empty by default) |
| General | Chat prefix | text typed in place (default `[ZN]`); the coloured tag before every chat line the mod writes |
| General | Prefix colour | violet, green, aqua, gold, red or white |
| Animations | Master switch | on or off |
| Animations | Smooth hand swapping | on or off |
| Animations | Slot glow | on or off |
| Animations | Dark dialogs | on or off |
| Animations | Readable labels (light plate behind container titles when the active resource pack declares no label layout) | on or off |
| Animations | Container Screens (opens the screen described under [Container screens](#container-screens)) | button |
| Transitions | Screen animation | on or off |
| Transitions | Fluid hotbar | on or off |
| Transitions | Animated chat | on or off |
| Transitions | Smooth scroll | on or off |
| Speed | Screen duration (ms) | 120, 220, 320, 450 |
| Speed | Chat fade (ms) | 90, 180, 300, 450 |
| Speed | Console lines | 1, 2, 3, 5, 8 |
| Play | Direct server | on or off (needs an address in General) |
| Play | Server list | on or off |
| Play | Singleplayer | on or off |
| Play and menus | Menu width (px) | 380, 420, 460 (default), 520, 580 |
| Play and menus | Menu height (px) | 240, 280, 320 (default), 380, 440 |

The title screen has a **Client settings** button that opens these settings before you join anything. **Play** opens a small menu with the entries switched on in the Play tab; with only one entry on, Play goes straight to it, and with none on it opens the settings. The tab is called **Play and menus**: **Menu width** and **Menu height** set, in pixels, the card every server menu is drawn in (`menu.menuWidth` 460 and `menu.menuHeight` 320 in `zaynr.json`; values outside 320 to 640 and 200 to 480 are kept inside that range, and a small screen still caps the card). Every card explains itself in a tooltip.

The Speed tab also holds the screen displacement, hotbar, scroll and hand swap speeds. Clicking a speed card moves to the next preset and wraps around. Reset Defaults asks for confirmation, and the bottom button is "Done" (every toggle already saves immediately). `/zc speed`: `screen` and `chat` are milliseconds; `hotbar`, `scroll` and `swapping` are speeds where a higher value is faster. `/zc reload` reports the file path when `zaynr.json` cannot be read, and keeps a `zaynr.json.bak` copy instead of overwriting it. Extra keys in `zaynr.json`: `menu.menuWidth` and `menu.menuHeight` (menu size), `menu.chatPrefix`, `menu.chatPrefixColor` and `menu.consoleMaxLines` (the three settings above), `menu.uiSounds` (click sounds), `animations.hotbarPulseMs` (250) and `animations.hotbarResetMs` (600). Command arguments are English (`mode`, `enabled`, `reduce`); `/zc welcome` is listed in `/zc help`.

## Container screens

The mod's resource pack draws a title plate and an Inventory tab on every container. The mod puts the labels inside them. A text longer than its plate keeps its size on a raised plate of its own: a title above the panel, the Inventory label in its place. Open **Settings > Animations > Container Screens**:

| Option | What it does | Default |
|---|---|---|
| Pack layout | Draws titles and the Inventory label where the active resource pack leaves room. Off: vanilla places | On |
| Inventory label | Shows or hides the word Inventory on every container | Shown |
| Recipe button | Furnace, smoker and blast furnace: moves the green recipe book button outside the panel, left of it. With the book open it goes to the right edge | Moved |
| Screen | Chooses the container whose offsets the next four rows change | Chest |
| Title X, Title Y, Inventory X, Inventory Y | Extra pixels for that container; positive is right or down | 0 px |
| Button X, Button Y | Pixels from the vanilla button place | -42, 0 px |

### The resource pack without the mod

The pack is not published; it only improves the Java menus. It has its own logo and the description "Cleaner, easier-to-read Java Edition menus", and it loads on Minecraft 26.1 to 26.3 without the incompatible warning.

The pack also works alone: its language files shift each title onto its plate, colour it for the background and raise the smithing table title, with shorter wording where a Spanish or English title does not fit. Only the mod can do these, because a resource pack cannot: move the Inventory label on the villager screen into its tab, move the recipe book button, and give a long title its own plate.

## Known limits

- Automated tests cover state transitions, key routing, translation parity, the Spanish fallback, first-run credits persistence, layout bounds and packet handling, and a local client game test captures screenshots. Live multiplayer rendering has not been verified by automated tests.
- Java Edition only. Bedrock players connect through Geyser and Floodgate and use the server forms.
