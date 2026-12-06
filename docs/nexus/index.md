# Zelly's Nexus { .zp-sr }

<div class="zp-banner" markdown="1">

![Zelly's Nexus](../assets/images/nexus/banner.png)

</div>

One plugin for the everyday services of a Paper server: login, homes, warps, clans, chat, bans, tab list, inventory tools and an item editor. Everything runs under `/zn <module> <action>`.

## Purpose and philosophy

Zelly's Nexus gathers in one optimized plugin the services a server would otherwise assemble from many separate plugins: login, homes and warps, clans, chat, punishments, the player list, inventory tools, kits and an item editor. Many separate plugins bring a sea of disconnected configurations, extra performance cost and compatibility problems; one plugin gives one command route, one configuration layout, one consistent interface and fewer moving parts.

- **Modular by construction.** Every feature is a module you turn on or off on its own, with its own settings file. Nothing is all-or-nothing.
- **One single route.** Everything runs under `/zn <module> <action>`, so vanilla and other plugins keep their commands.
- **Modern interfaces first.** Native Paper dialogs on Java, Floodgate forms on Bedrock, and the optional client mod; never chest-slot menus.
- **Built for current Paper.** Java 25, Paper, Purpur and Folia 26.x.
- **Localized from the start.** English and Spanish inside the jar, every text editable.

Some module names look like those of other plugins. They are not copies: they are the plainest names for what each module does, chosen for a community server and for public use.

Nexus is under active development: modules, commands and screens keep growing from release to release.

## Start here

<div class="zp-steps" markdown="1">

1. **Install and first boot.** Follow [First-time configuration](../ftc.md), then run `/zn recommended` to apply the suggested settings.
2. **Learn the command layout.** [Commands](commands.md) lists every command with its syntax, permission and console behavior. `/zn` opens the module menu and `/zn help` lists what the sender can use.
3. **Turn modules on or off.** [Modules](modules.md) describes each module's commands, permissions and storage. Each module has its own folder, `modules/<group>/<module>/config.yml`.
4. **Look up a setting.** [Configuration](configuration.md) explains the layout; the [config reference](../reference/nexus.md) lists every key with its default.

</div>

## Requirements

| Item | Needs |
|---|---|
| Server | Paper, Purpur or Folia 26.x (no Spigot, no older Minecraft versions) |
| Java | 25 |
| Optional | PlaceholderAPI, LuckPerms, Vault, DiscordSRV, ViaVersion, Geyser and Floodgate, BlockProt Reloaded |

On Folia, tasks run through the region scheduler. English and Spanish are built into the jar, and a missing key falls back to English.

## How it is built

- **Modules.** Each feature is a module with its own settings file. A disabled module is skipped at boot and shows as disabled in the boot report.
- **One command route.** Everything goes through `/zn`, with registered shortcuts such as `/zn spawn`. Nexus adds no top-level aliases, so it does not collide with vanilla or other plugins.
- **Menus.** Java players get native Paper dialogs and Bedrock players get Floodgate forms with dropdowns, sliders and toggles. If a dialog is unavailable, the player gets a translated notice to use the `/zn` command instead. Container views exist only for `/zn inventory see` and `/zn inventory endersee`. The dialog design follows [BlockProt Reloaded](../blockprot/index.md).
- **Login gate.** While the auth module is loaded, a player who has not logged in cannot move, build, interact, chat, drop or pick up items, take damage, click inventories or run any command except the auth commands.
- **Client mod.** With a compatible client mod, Nexus sends hub data and auth state over its plugin channel (`ui/v1`). Without the mod nothing changes.

## Integrations

At boot Nexus reports which of these it found: PlaceholderAPI, LuckPerms, Geyser, Floodgate, BlockProt or BlockProt Reloaded.

The console banner shows Zelly's Nexus alone, also with BlockProt Reloaded installed. With Zelly's Guard installed it shows the Zaynr Ecosystem banner instead, listing Guard, Nexus and BlockProt Reloaded.

| Plugin | What Nexus does with it |
|---|---|
| PlaceholderAPI | Registers `%znexus_clan%`, `%znexus_clan_rank%`, `%znexus_clan_members%`, `%znexus_clan_owner%`, `%znexus_homes%`, `%znexus_homes_max%`, `%znexus_balance%`, `%znexus_balance_raw%`, `%znexus_afk%` |
| Vault | With the economy module on, Nexus is the economy provider |
| DiscordSRV | Relays bans, kicks, joins and clan events |
| ViaVersion | Clients older than 1.21.6 get the command path instead of dialogs |
| EssentialsX | `/zn import essentials` brings over homes and warps |
| Floodgate | The integrations module reports whether a player joined through Floodgate |

Other plugins can add menu entries and subcommands through the `NexusApi` service, which also exposes the plugin version, active language and dialog state. Nexus sends anonymous usage statistics to bStats; turn them off in `plugins/bStats/config.yml`.

Some module names match those of other plugins because they cover the same job. The code is original.

## License

Free software under the GNU GPL v3 (GPL-3.0-or-later). The names and logos are reserved; the requests on forks and money are in the [project policy](../policy.md). More on [About](../about.md).

## Reference

- [Commands](commands.md)
- [Modules](modules.md)
- [Configuration](configuration.md)
- [Config reference](../reference/nexus.md)
