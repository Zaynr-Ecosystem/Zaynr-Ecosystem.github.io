# Player data and privacy

What Nexus keeps about a player, how long IP addresses stay and how to delete one person's data.
Open it in game with `/zn admin` > **Player Data**, or `/zn data`. Permission: `zn.data.admin` (operators). Players have their own command, see [My data](#my-data-for-players).

**Privacy settings** in that menu opens one form with the `privacy.` settings only.

## Delete one player's data

1. Create the admin access code once: `/zn data setcode 482913` (the same code as `/zn authdata`).
2. Run `/zn data delete <player> <code>`, or use **Delete a player's data** in the menu and confirm.

It works for online and offline players; an online player is disconnected first. A UUID works in place of
the name. Example: `/zn data delete Steve 482913`.

| Removed | Kept |
|---|---|
| Account, password, two-factor secret and login history | An access log line with the date, the staff member and the UUID, as proof of the deletion |
| Balance, homes, mail (also messages that name the player), nickname, last seen, kit cooldowns | Warps, items and other server content that is not about one person |
| Clan membership, statistics and bulletin messages that name the player; an owned clan passes to another member or is disbanded | The record of a ban still in force (`privacy.keep-active-bans`) |
| Jail record, inventory snapshots, join statistics, ban history | The server's own files (`usercache.json`, `playerdata/`, `whitelist.json`, `banned-players.json`, server logs) and other plugins' data |
| The player's name, UUID and IP addresses in Nexus logs; in data backups, the files and entries stored under the player's UUID | The AntiBot address blocklist, and ban records, names and IP addresses written elsewhere inside data backups |

Names are matched as whole words, so a player named like a common word also blanks that word in old Nexus logs.
Check the vanilla files and your other plugins by hand when a person asks for deletion.

## How long data is kept

One clean-up runs one minute after start and then every 24 hours. Every limit is in days, and `0` keeps that kind of data forever. Change them in **Privacy settings**.

| What | Key in `config.yml` | Default | Notes |
|---|---|---|---|
| IP addresses (accounts, login history, IP ban history, Nexus logs) | `privacy.ip-retention-days` | `90` | The address of an IP ban still in force stays until the ban ends |
| Login-history lines of auth accounts | `privacy.login-history-days` | `90` | Signed-in sessions live in memory only; a remembered sign-in lasts as long as `session-hours` of the auth module |
| Ban history (kicks, lifts, ended bans) | `privacy.ban-history-days` | `0` (keep) | A ban without an end, or still in force, is never removed |
| Audit logs (`logs/audit`, `logs/pii-audit-*`) | `privacy.audit-days` | `365` | The access log is the proof of every admin deletion: keep it as long as you need that proof |
| Nexus log files (`logs/nexus-*.log`) | `logs.retention-days` | `14` | |

Run the whole clean-up now with `/zn data purge` or **Purge old data now**; the answer shows how many entries of each kind were removed. The console prints the same line after a daily run that removed something. Data backups and the server's own logs are not purged. `/zn data purgeips` removes only the IP addresses.

## Outgoing network calls

Nexus makes exactly three outgoing network calls. Each one has a switch, is printed in the console at every start and is listed in game with `/zn data network` (menu: **Network calls**, which also opens the switches). A test fails the build if the code opens any other connection. Nothing in these calls carries player data except the name in the Mojang lookup.

| Call | Host | What is sent | When | Switch (default) |
|---|---|---|---|---|
| Update check | `api.github.com` | One anonymous request for the public tag list of the plugin repository | At start (`updater.check-on-boot`) and on `/zn updater check` | `network.update-checks` (on) |
| Premium name lookup | `api.mojang.com` | The name of a player who is joining, for auth name protection. Off: no name is sent and name protection cannot tell premium names apart | When a player joins, if the auth module is on | `network.mojang-lookup` (on) |
| Usage statistics (bStats) | `bstats.org` | Anonymous server statistics and these charts: language, interface mode, Bedrock support, build channel, economy, enabled modules, detected plugins | Every 30 minutes after start | `network.metrics-enabled` (on; applies after a restart). The server-wide `plugins/bStats/config.yml` can also turn it off |

The Discord relay (`integrations.discordsrv.enabled`) hands text to the separate DiscordSRV plugin and opens no connection of its own. The full list is also in `legal/PRIVACY.md`.

<figure class="zp-shot" markdown>
![Network dialog listing every outgoing call with its switch (Vanilla)](../assets/images/shots/en/data-network.png)
<figcaption>Network settings · Vanilla</figcaption>
</figure>

<figure class="zp-shot" markdown>
![Network dialog listing every outgoing call with its switch (Mod)](../assets/images/shots/en/data-network.mod.png)
<figcaption>Network settings · Mod</figcaption>
</figure>

## My data (for players)

Every player can see, export and delete their own data: `/zn mydata`, or **My data** in the main menu. No permission is needed (`zn.mydata`, on for everyone). It only ever works on the player who types it.

| Command | What it does |
|---|---|
| `/zn mydata` | Opens the menu (or the summary in chat) |
| `/zn mydata view` | Prints the name, whether there is an account, the last address (shortened to `192.168.x.x`), the login-history lines and every store that holds records about the player |
| `/zn mydata export` | Writes `data/exports/<uuid>-<date>.yml` with the player's own records. Passwords, codes, PINs and keys are never included. Off with `mydata.export-enabled`; wait between exports with `mydata.export-cooldown-seconds` (60) |
| `/zn mydata delete [password]` | Deletes everything stored about the player and disconnects them. A player with an account types the password; a player without one types `/zn mydata delete confirm` |

Deleting uses the same code as the admin delete above: the record of a ban in force is kept and an audit line with the UUID is written. Deleting only the sign-in account is `/zn auth unregister <password>` or **Delete my account** in the auth menu.

<figure class="zp-shot" markdown>
![My data dialog with view, export and delete (Vanilla)](../assets/images/shots/en/mydata.png)
<figcaption>My data · Vanilla</figcaption>
</figure>

<figure class="zp-shot" markdown>
![My data dialog with view, export and delete (Mod)](../assets/images/shots/en/mydata.mod.png)
<figcaption>My data · Mod</figcaption>
</figure>

## Personal data filter

Players sometimes type a phone number, an e-mail or an address into a clan description, a home name or the chat. The filter looks for four kinds of personal data in the text players type and acts on it. It reduces accidents; it does not guarantee privacy, and it cannot read what is written in images or in a language it does not know.

| Kind | Catches | Does not catch |
|---|---|---|
| E-mail | `bob@site.com`, `bob (at) site (dot) com`, `bob at site dot com`, full-width and look-alike characters | Words such as "look at the dot com bubble" |
| Phone | 7 to 15 digits with spaces, dashes, dots or brackets, also with look-alike digits | Coordinates (`120 64 -300`, `120 64 300`), dates, versions, item counts |
| Card | 13 to 19 digits that pass the card check | Long numbers that fail the check |
| Address | `12 Main Street`, `221b Baker Street`, `calle Mayor 12`, `Avenida de la Paz nº 5` | A number next to a word that is not a street word |

It runs on every Nexus text box in the vanilla dialogs, the Bedrock forms and the client mod, on public chat (also when the number is split over two messages sent within 30 seconds) and on the commands that store text (`/zn clans create`, `rename`, `description`, `/zn homes set`). Passwords, codes, PINs, player names, search boxes and the texts staff set in the admin menus are not screened. Staff with `zn.privacy.bypass` (operators by default) skip the filter.

Modes (`privacy.pii.text-mode` for dialogs, forms and commands, `privacy.pii.chat-mode` for chat):

- `warn`: the text is kept and the player is told.
- `mask`: the personal data becomes `***` and the player is told (default for dialogs and commands).
- `block`: the text is not saved or sent and the player is told what to do (the dialog opens again empty).

The default for chat is `warn`, so a normal conversation is never cut. A **Do not type your real name…** line is shown on text inputs (`privacy.pii.warn`).

What is logged: one line per hit in `logs/pii-audit-<date>.log` with the player, where (`text` or `chat`), the kinds and how many. The text that matched is never written to any file or log.

| Key | Default | Where to change it |
|---|---|---|
| `privacy.pii.enabled` | `true` | Admin hub > Player Data > Privacy settings |
| `privacy.pii.warn` | `true` | same |
| `privacy.pii.text-mode` | `mask` | same |
| `privacy.pii.chat-mode` | `warn` | same |
| `privacy.pii.screen-commands` | `true` | same |
| `privacy.pii.detect-email`, `detect-phone`, `detect-card`, `detect-address` | `true` | same |
| `privacy.pii.min-phone-digits` | `7` | same (6 to 12) |

<figure class="zp-shot" markdown>
![Clan description dialog with the personal data warning (Vanilla)](../assets/images/shots/en/pii-warning.png)
<figcaption>Personal data warning · Vanilla</figcaption>
</figure>

<figure class="zp-shot" markdown>
![Clan description dialog with the personal data warning (Mod)](../assets/images/shots/en/pii-warning.mod.png)
<figcaption>Personal data warning · Mod</figcaption>
</figure>

## Age and contact data

Nexus never asks for or stores email addresses or phone numbers.
The minimum age is 13 (or the higher age your country sets, up to 16).
