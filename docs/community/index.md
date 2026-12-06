# HollowKraft

!!! warning "Community information, not part of the plugins"
    This section is for members of the community server. Nothing here is part of Zelly's Nexus, Zelly's Guard or BlockProt Reloaded, and none of them needs it.

**HollowKraft** is a community survival server built on the tools documented on this site. Nexus, Guard and the optional client mod are general survival tools: any server can use them without HollowKraft. This page explains how the server uses them and the few places where code behaves differently for it.

## What the server uses

| Area | Provided by |
|---|---|
| Login, accounts and Bedrock auto-login | [Zelly's Nexus](../nexus/index.md) Auth module |
| Clans, chat, homes, warps and the player hub | [Zelly's Nexus](../nexus/index.md) modules |
| Land claims, regions, graves, PvP and world profiles | [Zelly's Guard](../guard/index.md) |
| Block and container locks | [BlockProt Reloaded](../blockprot/index.md) |
| Optional client interface | [Zaynr Client](mod.md) |

## Platforms

- **Java Edition:** vanilla clients work with the native Paper dialogs. The optional [Zaynr Client](mod.md) adds a custom title screen, a control hub on `K` and client animations.
- **Bedrock Edition:** players join through Geyser and Floodgate and get Floodgate forms (including custom forms with dropdowns, sliders and toggles). Fabric mods cannot run on Bedrock, so the custom Java screens do not apply there.

No client modification is ever required to play.

## Worlds

[Zelly's Guard](../guard/modules/worlds.md) defines per-world profiles. By default it ships a `pvp` profile on the world `world_pvp` and a `peaceful` profile on `world_peaceful`, each with its own difficulty, PvP, keep-inventory, respawn, world border and claim rules. Nexus reads these profiles.

## Credits

- **Gianfranco Casado (Gian)**: the Play, Options and Quit buttons of the title screen and ideas for server features. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- **Milo Pavone Pingaro (Zizlar)**: the resource pack and the artwork of the main screen. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

Both gave their written permission. The full list of licences and credits is on the [Licences and credits](../licences.md) page.

## Related

- [Integrations](../integrations.md) explains how Nexus, Guard and BlockProt Reloaded work together, including `/zn recommended`.
- [Configuration](../nexus/configuration.md) lists the `clientmod` profile and feature switches.
