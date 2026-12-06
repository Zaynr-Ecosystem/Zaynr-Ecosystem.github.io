# Menus and dialogs

Every function of Zelly's Nexus is a `/zn` command with arguments, tab completion and a
permission. Menus are optional shortcuts on top of those commands: a button runs the same
command you could type, with the same permission check, so nothing is menu-only.

## Players

`/zn players` (or the **Players** button in the user menu and the admin hub) lists the other online players you can see. Clicking one shows only the actions you have permission for; `/zn players <name>` opens that menu directly. Each button runs the command shown in its tooltip.

| Button | Command | Permission |
|---|---|---|
| Send message | `/zn toolkit msg <player> <text>` | `zn.player.msg` |
| Ask to teleport | `/zn toolkit tpa <player>` | `zn.teleport.tpa` |
| Information | `/zn toolkit whois <player>` (staff) or `/zn toolkit seen <player>` | `zn.moderation.whois` / `zn.player.seen` |
| Invite to clan | `/zn clans invite <player>` | clan leader; the other player has no clan |
| Teleport to player | `/zn toolkit tp <player>` | `zn.teleport.tp` |
| View inventory | `/zn inventory see <player>` | `zn.inventory.see` |
| Mute / Unmute | `/zn toolkit mute <player>` / `unmute` | `zn.moderation.mute` |
| Kick | `/zn toolkit kick <player> [reason]` | `zn.moderation.kick` |
| Ban | `/zn ban <player> [duration] [reason]` | `zn.moderation.ban` |

Kick and Ban come last, in the danger colour, and ask for confirmation.

## How a menu reaches each player

| Player | What they see |
| --- | --- |
| Java Edition | A native Paper dialog. |
| Bedrock Edition (through Geyser and Floodgate) | A Floodgate form with the same buttons and fields: a button list for menus, a form with dropdowns, sliders, toggles and text fields, and a yes/no screen for confirmations. |
| Java with an optional client mod | The Paper dialog. |

If no menu can be shown (dialogs turned off in `config.yml`, or no renderer for that client),
the player gets a translated notice telling them which `/zn` command to use instead.

If the server itself has no dialog API (an outdated Paper build), the notice says how to fix it:
update Paper to the latest build, or set `use-menus: false` in `config.yml` and use the `/zn`
commands. `/zn about` shows whether dialog menus are available on the server.

Each button shows only when you have the permission for the command behind it, and
destructive actions (clearing an inventory, leaving a clan, clearing lore) always ask for
confirmation first.

The main menu, Teleport, Homes, Warps and Clans screens start with a path line (for example
`Home > Teleportation > Homes Manager`) and an icon with a short description; all but the main menu end with a Home
button that returns to the main menu next to the Back button.

Every module menu starts with a location line (for example `Home > Tab`) and the
module icon, and ends with a Home button back to the main menu. Every button has a
tooltip, actions that cannot be undone ask for confirmation first, and buttons are shown
only to players who hold the permission of the command they run. Holders of `zn.admin`
also get a Module settings button that opens every option of that module in the
configuration editor.

## Hub and modules screens

`/zn` opens the hub with what you can use. `/zn modules` lists every module and whether it is on. **Enable all modules** turns on every module that is off; if Auth is off it asks you to confirm first, because Auth changes how players join.

<figure class="zp-shot" markdown>
![Player hub with the features the player can use (Vanilla)](../assets/images/shots/en/hub-player.png)
<figcaption>Player hub · Vanilla</figcaption>
</figure>

<figure class="zp-shot" markdown>
![Player hub with the features the player can use (Mod)](../assets/images/shots/en/hub-player.mod.png)
<figcaption>Player hub · Mod</figcaption>
</figure>

<figure class="zp-shot" markdown>
![Admin hub with the staff sections (Vanilla)](../assets/images/shots/en/hub-admin.png)
<figcaption>Admin hub · Vanilla</figcaption>
</figure>

<figure class="zp-shot" markdown>
![Admin hub with the staff sections (Mod)](../assets/images/shots/en/hub-admin.mod.png)
<figcaption>Admin hub · Mod</figcaption>
</figure>

<figure class="zp-shot" markdown>
![Modules screen grouped by area with each module on or off (Vanilla)](../assets/images/shots/en/modules-screen.png)
<figcaption>Modules screen · Vanilla</figcaption>
</figure>

<figure class="zp-shot" markdown>
![Modules screen grouped by area with each module on or off (Mod)](../assets/images/shots/en/modules-screen.mod.png)
<figcaption>Modules screen · Mod</figcaption>
</figure>

<figure class="zp-shot" markdown>
![Confirmation that appears before Enable all turns Auth on (Vanilla)](../assets/images/shots/en/enable-all-confirm.png)
<figcaption>Enable all confirmation · Vanilla</figcaption>
</figure>

<figure class="zp-shot" markdown>
![Confirmation that appears before Enable all turns Auth on (Mod)](../assets/images/shots/en/enable-all-confirm.mod.png)
<figcaption>Enable all confirmation · Mod</figcaption>
</figure>

## Command to menu map

### Player menus

The hub (`/zn`) shows everything the player may use, in this order: Teleport, Homes, Warps, Clans, Players, Chat, Toolkit, Account, entries other modules add (Economy, Trade, Server guide), then About. A module appears only when it is on **and** the player holds its permission (`zn.homes.use`, `zn.warps.use`). When nothing is on, the hub says so: players are told to ask an admin or read the guide; admins get a **Set up modules** button that opens the config editor. Admins also see **Administration**.

| Command | Menu | What it holds |
| --- | --- | --- |
| `/zn`, `/zn menu` | Main menu | Toolkit, Teleport, Clans, Chat, Account (with their permissions), menu entries added by other plugins (for example Zelly's Guard), Administration (staff). Staff tools (Inventory, Item editor) live only in the admin hub (`/zn admin`), together with Diagnostics, Debug, Updater, Integrations, About and the first-setup guide. |
| `/zn toolkit` | Toolkit | Heal, feed, fly, god mode, vanish, hat, workbench, ender chest, and disposal as buttons; the Kits screen (claim, and for admins create and manage kits); Social; then the staff entries: a Server form with dropdowns for world time, weather and your game mode, and set spawn. |
| Main menu > Teleport | Teleport | Spawn, random teleport, back, your home, your homes list, warps, and a Request teleport form (pick an online player; toggle to bring them to you). |
| `/zn homes menu` | Homes | Your homes; per home: teleport, rename, move here, delete (with confirmation); set a new home. |
| `/zn warps` | Warps | Warp list and teleport; set a warp (staff). |
| `/zn clans` | Clans | Without a clan: accept an invite, create a clan. In a clan: members (paged, with kick and mute/unmute), invite an online player from a list, description, friendly fire, clan home and set home, regroup, stats, leave (with confirmation). |
| `/zn chat` | Chat | Hide chat, shout, mentions, private messages, social spy. |
| `/zn auth` | Account | Before login: the login or register form. After login: change or set password, email, PIN, two-factor (TOTP), recovery code (create, status), remember me, log out. Admins also get Recovery overview, Cancel pending reset and Reset access. |
| `/zn itemedit` | Item editor | Rename, lore line, enchant, attribute, custom model data, item flags (pick a flag, add or remove), item properties (pick a property, type a value or `reset`), unbreakable switch, clear lore (with confirmation). |
| Toolkit > Social | Social | AFK on or off, read mail, send mail (player and message), clear mail, set or reset your nickname, check when a player was last online. |
| `/zn tab` | Tab | Toggle the custom tab list, show or hide your sidebar (when the sidebar is available), info, reload (staff). |
| `/zn economy` or Main menu > Economy | Economy | Your balance, a Pay form with a dropdown of online players and an amount, an Accept payments switch, and Top balances. Shown only when the economy module is on and you hold `zn.economy.balance`. |
| `/zn trade` or Main menu > Trade | Trade | Accept or deny the pending request, start a trade with a nearby player, accept or refuse requests, trade log (staff). In a trade: both offers, Add items, Set money (with the economy module), Ready, Confirm and Cancel trade (with confirmation). Shown only when the trades module is on. See [Trades](modules/trades.md). |
| `/zn guide` or Main menu > Server guide | Player guide | Topics of the in-game guide (chat, dialog or book, from `guide.mode`). Shown with `zn.guide`. See [Player guide](guide.md). |

### Staff menus

| Command | Menu | What it holds |
| --- | --- | --- |
| `/zn admin` | Administration | Reload, First-time setup guide (opens the browser), About (maintainer, version, build, server, Integrations), Configuration, Debug, Updater, Antibot, Integrations, Join, Tab (each only when its module is on). |
| `/zn config [module]` | Configuration | Search box on top (name, key or description, in English or Spanish). Module list and per-module settings, 12 per page; Edit this page changes switches, small numbers and choices in one form with one Save; Recent lists the settings you changed last; apply recommended values, reset defaults. |
| `/zn config search <text>` | Search results | Matching settings, 12 per page; each opens its editor. With the client mod the list filters while you type. |
| `/zn screens` or Administration > Disconnect Screens | Disconnect screens | Links, date format and preview of every screen; per screen: edit (multi-line), preview, reset to default; custom screens and maintenance switches. Shown with `zn.screens.admin`. |
| `/zn messages delivery` or Administration > Message Delivery | Message delivery | All to chat, Recommended, the channel of each kind (click to cycle), per message list (grouped, paged), repeat limit, title times, reset message choices. Shown with `zn.messages.admin`. |
| `/zn inventory` | Inventory | Clear your inventory, open the snapshot browser, Player inventory form (pick a player and see, view ender chest, clone or clear with confirmation), reload and prune snapshots. |
| `/zn inventory snapshots` | Inventory snapshots | Players with snapshots (online first), each player's snapshots newest first, and a detail screen with inventory and ender chest preview, restore of the inventory, the ender chest or everything with confirmation, teleport to the location and Take snapshot now. |
| `/zn ban` | Sanctions | Permanent ban, suspension, unban, ban list. |
| `/zn jail` | Jail | Create and delete cells, jail and release players, list jailed players. |
| `/zn motd` | MOTD | Edit both lines, presets, server icon, preview. |
| `/zn servercontrol` | Server control | Restart, stop, immediate stop, cancel a pending countdown. |
| `/zn tab` | Tab list | Toggle your tab list, info, reload. |
| `/zn antibot` | Antibot | Status, panic mode, blocked list. |
| `/zn integrations` | Integrations | Permission check for a player, Bedrock status. |
| `/zn debug` | Debug | Run all checks, threads, translations. |
| `/zn join` | Join | Join messages: channels, send a test, count of unique players. |
| `/zn updater` | Updater | Check for updates, repository link. |

With Zelly's Guard installed, the Protection tab of the client mod hub shows how many claims you have and how many locks they hold. Every hub tab and button has a tooltip, and the action buttons have an item icon.

## What is not a menu

Commands that only make sense with arguments stay commands: messages (`/zn toolkit msg`),
teleport requests by name, give, speed, nick and the rest of the toolkit list in
[Commands](commands.md). A menu never replaces a command; when you need an exact value or
want to script it, type the command.

## Screen layout and origin

Every screen follows one order in vanilla dialogs, Bedrock forms and the mod: bulk actions first on their own row, then the options (section titles start a new row and are never buttons), module settings, destructive actions, and the footer `◄ Previous | Next ►` with Home as the bottom button. Previous and Next show grey with no action when there is no page.

A menu opened from the client mod screen (K) remembers it: Back on its first screen reopens the K screen instead of closing.

## Navigation and safety (mod menus and dialogs)

- Pages: Previous and Next always sit together in the same final place on every page of a paged screen, greyed out when there is no page (a single-page screen shows neither). In vanilla dialogs the last grid row is Previous | Next and Home is the button below; when the items would leave a row half full, one empty disabled filler pads it so Previous starts its own row. In the mod, Previous and Next sit in the footer row, with Home in the centre between them; Back is at the left of the footer and the vanilla switch at the right. Previous and Next are greyed out on the first and last page.
- Back on a later page of a paged screen (configuration list, search and module settings, clan members, trade items, screen previews, message delivery, Guard worlds) returns to the previous page; on the first page it leaves the screen.
- In vanilla dialogs, a screen without pages keeps Back as the last button of the list, with Home below it.
- A Zelly's Guard menu opened from Nexus remembers it: Back on its first screen returns to the Nexus menu or the Nexus admin hub.
- Switching to the vanilla menu re-opens the same screen instead of closing everything.
- Bulk actions (Apply Recommended Defaults, Enable All / Disable All (Enable All asks once, lists auth, chat, tab, join and MOTD with what each changes for players, then turns everything on; Enable safe set keeps those five off), per-module reset and toggle-all) come first and are set apart from the individual options. They always ask for confirmation, so a stray click never changes the whole configuration.
- Every option in Module Settings shows a readable, translated name (never the raw YAML key) with its current value; empty text values read `(empty)`. The tooltip gives the section and the unit when the option has one (seconds, ticks, blocks...), and Previous / Next sit in one fixed row with the page indicator in the header.
- Buttons use an icon by action type (toggle, number, text, module); empty text values show `(empty)`; the full text is in the tooltip.

## Layout

Screens with one page keep their buttons together in one or two columns, with Home at the bottom. Screens with pages use three columns and end with the Prev, Home, Next row.

## Settings changes

Every change made in a menu applies at once, without `/zn reload` or a restart. The screen you used redraws with the new value; with the client mod, an open settings screen also redraws when someone else changes a setting. Passwords, codes and confirmations ignore Escape: use Back or Cancel.

Example: `/zn config search timeout`.
