# Licences and credits

Licences of each product, the third-party parts they use, who made them, and the legal notices.

!!! info "Non-affiliation notice"
    Not an official Minecraft product. Not approved by or associated with Mojang or Microsoft.

## Licences of the products

| Product | Licence | Source code |
|---|---|---|
| Zelly's Nexus | GNU GPL v3 (GPL-3.0-or-later) | Private while in development |
| Zelly's Guard | GNU GPL v3 (GPL-3.0-or-later) | Private while in development |
| BlockProt Reloaded | [GNU General Public License 3.0](https://github.com/Zaynr-Ecosystem/BlockProt-Reloaded/blob/main/LICENSE) | [Public](https://github.com/Zaynr-Ecosystem/BlockProt-Reloaded) |
| Client mod | PolyForm Noncommercial 1.0.0 with additional project terms | Private while in development |
| This documentation site | [PolyForm Noncommercial 1.0.0 with additional project terms](https://github.com/Zaynr-Ecosystem/Zaynr-Ecosystem.github.io/blob/main/LICENSE) | [Public](https://github.com/Zaynr-Ecosystem/Zaynr-Ecosystem.github.io) |

Nexus, Guard and BlockProt Reloaded are free software under the GPL: you may run, study, change and share them, and a copy you share keeps the source open under the same licence and keeps the copyright notices. The GPL does not let a project forbid selling or forking, so the author's wishes on forks and money, and the rules for the names and logos, are in the [project policy](policy.md); the wishes are requests and the names are reserved. The mod and this site keep PolyForm Noncommercial 1.0.0 with additional project terms: running them on a server that earns money is allowed; selling or charging for them or a modified version is not. The full text is in the `LICENSE` file of each project. These licences cover only what the author owns: every third-party part keeps its own licence.

All the software is free. There are no paid features or paid versions. Voluntary donations give nothing in return.

## Third-party components

"Included" means the code is inside the jar. "Compiled against" means the plugin is built with it and the server or another plugin provides it.

### Zelly's Nexus

| Component | Version | Licence | Use |
|---|---|---|---|
| [bStats](https://github.com/Bastian/bStats-Metrics) | 3.2.1 | MIT | Included |
| [bcrypt](https://github.com/patrickfav/bcrypt) and [bytes](https://github.com/patrickfav/bytes-java) | 0.10.2 and 1.5.0 | Apache-2.0 | Included |
| [SnakeYAML](https://bitbucket.org/snakeyaml/snakeyaml) | 2.7 | Apache-2.0 | Included |
| [Paper API](https://github.com/PaperMC/Paper/blob/main/LICENSE.md) | 26.3 | GPL-3.0, with parts under MIT | Compiled against |
| [Gson](https://github.com/google/gson), [Log4j](https://logging.apache.org/log4j/) | 2.11.0, 2.26.0 | Apache-2.0 | Compiled against |
| [PlaceholderAPI](https://github.com/PlaceholderAPI/PlaceholderAPI) | 2.11.6 | GPL-3.0 | Compiled against, optional |
| [VaultAPI](https://github.com/MilkBowl/VaultAPI) | 1.7.1 | LGPL-3.0 | Compiled against, optional |
| [Floodgate](https://github.com/GeyserMC/Floodgate), [Cumulus](https://github.com/GeyserMC/Cumulus) | 2.2.4-SNAPSHOT, 1.1.2 | MIT | Compiled against, optional |
| [PacketEvents](https://github.com/retrooper/packetevents), [DiscordSRV](https://github.com/DiscordSRV/DiscordSRV) | installed one | GPL-3.0 | Optional, used at run time |
| [LuckPerms](https://github.com/LuckPerms/LuckPerms) | installed one | MIT | Optional, used at run time |
| [ViaVersion](https://github.com/ViaVersion/ViaVersion) | installed one | GPL-3.0, API under MIT | Optional, used at run time |
| [Multiverse-Core](https://github.com/Multiverse/Multiverse-Core) | installed one | BSD-3-Clause | Optional, detected at run time |

Nexus also uses [Netty](https://netty.io/) (Apache-2.0) and Minecraft server classes of the running server. `/zn import essentials` reads EssentialsX data files; no EssentialsX code is used.

### Zelly's Guard

| Component | Version | Licence | Use |
|---|---|---|---|
| [bStats](https://github.com/Bastian/bStats-Metrics) | 3.2.1 | MIT | Included |
| [HikariCP](https://github.com/brettwooldridge/HikariCP) | 6.3.0 | Apache-2.0 | Downloaded at server start |
| [sqlite-jdbc](https://github.com/xerial/sqlite-jdbc) | 3.49.1.0 | Apache-2.0, with a BSD-style part | Downloaded at server start |
| [MariaDB Connector/J](https://github.com/mariadb-corporation/mariadb-connector-j) | 3.5.11 | LGPL-2.1-or-later | Downloaded at server start |
| [SLF4J API](https://github.com/qos-ch/slf4j) | declared by HikariCP | MIT | Downloaded at server start |
| [Paper API](https://github.com/PaperMC/Paper/blob/main/LICENSE.md) | 26.3 | GPL-3.0, with parts under MIT | Compiled against |
| [SnakeYAML](https://bitbucket.org/snakeyaml/snakeyaml) | 2.4 | Apache-2.0 | Compiled against |
| [WorldEdit](https://github.com/EngineHub/WorldEdit) | 7.3.0 | GPL-3.0 | Compiled against, optional |
| [WorldGuard](https://github.com/EngineHub/WorldGuard) | 7.0.12 | LGPL-3.0 | Compiled against, optional |
| [PlaceholderAPI](https://github.com/PlaceholderAPI/PlaceholderAPI) | 2.11.6 | GPL-3.0 | Compiled against, optional |
| [BlockProt Reloaded](https://github.com/Zaynr-Ecosystem/BlockProt-Reloaded) | 1.4.7, built from its source | GPL-3.0 | Compiled against, optional |
| [BlueMapAPI](https://github.com/BlueMap-Minecraft/BlueMapAPI), [squaremap](https://github.com/jpenilla/squaremap) | 2.7.2, 1.4.4 | MIT | Compiled against, optional |
| [Dynmap Core API](https://github.com/webbukkit/dynmap) | 3.8 | Apache-2.0 | Compiled against, optional |
| [Floodgate](https://github.com/GeyserMC/Floodgate), [Cumulus](https://github.com/GeyserMC/Cumulus) | 2.2.4-SNAPSHOT, 1.1.2 | MIT | Compiled against, optional |
| [LuckPerms](https://github.com/LuckPerms/LuckPerms) | installed one | MIT | Optional, used at run time |
| [ViaVersion](https://github.com/ViaVersion/ViaVersion) | installed one | GPL-3.0, API under MIT | Optional, used at run time |

`/zg import griefprevention` reads GriefPrevention claim files; no GriefPrevention code is used. A list of item and texture names generated from the Minecraft client is part of the plugin; it holds no images.

### BlockProt Reloaded

A fork of [BlockProt](https://github.com/spnda/BlockProt) by spnda, under the same GPL-3.0 licence, with the original copyright notices preserved.

| Component | Version | Licence | Use |
|---|---|---|---|
| [bStats](https://github.com/Bastian/bStats-Metrics) | 3.2.1 | MIT | Included |
| [FoliaLib](https://github.com/TechnicallyCoded/FoliaLib) | 0.5.1 | MIT | Included |
| [Item-NBT-API](https://github.com/tr7zw/Item-NBT-API) | 2.16.1 | MIT | Included |
| [HikariCP](https://github.com/brettwooldridge/HikariCP) | 7.1.0 | Apache-2.0 | Included |
| [Caffeine](https://github.com/ben-manes/caffeine) | 3.3.1 | Apache-2.0 | Included |
| [SquirrelID](https://github.com/EngineHub/SquirrelID) | 0.3.2 | LGPL-3.0 | Included |
| [Adventure and MiniMessage](https://github.com/KyoriPowered/adventure) | 4.17.0 | MIT | Included |
| [Examination](https://github.com/KyoriPowered/examination) | declared by Adventure | MIT | Included |
| [SLF4J API](https://github.com/qos-ch/slf4j) | 2.0.17 | MIT | Included |
| [JetBrains annotations](https://github.com/JetBrains/java-annotations) | 26.1.0 | Apache-2.0 | Included |
| [MySQL Connector/J](https://github.com/mysql/mysql-connector-j) | 26.10.0 | GPL-2.0 with the Universal FOSS Exception | Included |
| [Paper API](https://github.com/PaperMC/Paper/blob/main/LICENSE.md) | 1.21.7 by default | GPL-3.0, with parts under MIT | Compiled against |
| [Apache Commons Lang](https://github.com/apache/commons-lang) | 3.22.0 | Apache-2.0 | Compiled against |
| [PlaceholderAPI](https://github.com/PlaceholderAPI/PlaceholderAPI) | 2.12.3 | GPL-3.0 | Compiled against, optional |
| [WorldGuard](https://github.com/EngineHub/WorldGuard) | 7.0.17 | LGPL-3.0 | Compiled against, optional |
| [Towny](https://github.com/TownyAdvanced/Towny) | 0.103.2.7 | CC BY-NC-ND 3.0 | Compiled against, optional |
| [LandsAPI](https://github.com/IncrediblePlugins/LandsAPI) | 6.28.11 | No licence found | Compiled against, optional |
| [ClaimChunk](https://github.com/cjburkey01/ClaimChunk) | 0.0.25-FIX3 | MIT | Compiled against, optional |
| [Residence](https://github.com/Zrips/Residence) | 6.0.2.3 | GPL-3.0 file in the jar; none shown on the repository page | Compiled against, optional |
| [GriefPrevention](https://github.com/GriefPrevention/GriefPrevention) | 16.18.8 | GPL-3.0 | Compiled against, optional |
| [Floodgate](https://github.com/GeyserMC/Floodgate), [Cumulus](https://github.com/GeyserMC/Cumulus) | 2.2.5-SNAPSHOT, 1.1.2 | MIT | Compiled against, optional |
| [Geyser](https://github.com/GeyserMC/Geyser) | installed one | MIT | Optional, used at run time |
| [WorldEdit](https://github.com/EngineHub/WorldEdit), [FastAsyncWorldEdit](https://github.com/IntellectualSites/FastAsyncWorldEdit) | installed one | GPL-3.0 | Optional integration |
| [ViaVersion](https://github.com/ViaVersion/ViaVersion), [ViaBackwards](https://github.com/ViaVersion/ViaBackwards) | installed one | GPL-3.0 (ViaVersion API under MIT) | Optional |
| [SkinsRestorer](https://github.com/SkinsRestorer/SkinsRestorer) | installed one | GPL-3.0 | Optional, used at run time |

### Client mod

The jar holds no third-party library. It runs on [Minecraft Java Edition](https://www.minecraft.net/en-us/eula) 26.3 with [Fabric Loader](https://github.com/FabricMC/fabric-loader) 0.19.5 or newer and [Fabric API](https://github.com/FabricMC/fabric) 0.163.0+26.3 (Apache-2.0), and uses [Mixin](https://github.com/FabricMC/Mixin) (MIT). Its artwork and the credits of its artists are listed in the notices of its own repository.

### Build and test tools

| Tool | Licence | Used by |
|---|---|---|
| [Gradle](https://github.com/gradle/gradle) 9.7.1 (BlockProt Reloaded: 9.6.1) | Apache-2.0 | Plugins and mod |
| [Shadow](https://github.com/GradleUp/shadow) 9.6.1, [run-paper](https://github.com/jpenilla/run-task) 3.1.0 and 3.0.2 | Apache-2.0 | Plugins |
| [hangar-publish-plugin](https://github.com/HangarMC/hangar-publish-plugin) 0.1.4, [grgit](https://github.com/ajoberstar/grgit) 5.2.1 | Apache-2.0 | BlockProt Reloaded |
| [GitHub API for Java](https://github.com/hub4j/github-api) 1.318 | MIT | BlockProt Reloaded |
| [Fabric Loom](https://github.com/FabricMC/fabric-loom) 1.18 | MIT | Mod |
| [JUnit](https://github.com/junit-team/junit-framework) 6.1.3 (mod: 5.11.4) | EPL-2.0 | Tests |
| [MockBukkit](https://github.com/MockBukkit/MockBukkit) 4.116.3 | MIT | Tests of BlockProt Reloaded |

### This site

[MkDocs](https://github.com/mkdocs/mkdocs) (BSD-2-Clause), [Material for MkDocs](https://github.com/squidfunk/mkdocs-material) (MIT) and [mkdocs-static-i18n](https://github.com/ultrabug/mkdocs-static-i18n) (MIT). The theme bundles Material Design Icons (Apache-2.0 / Pictogrammers Free License), Font Awesome Free (CC BY 4.0), Octicons (MIT) and Twemoji graphics (CC BY 4.0). The site serves its own fonts from the same host: [Monocraft](https://github.com/IdreesInc/Monocraft) (Idrees Hassan) and [Atkinson Hyperlegible](https://github.com/googlefonts/atkinson-hyperlegible) (Braille Institute of America), both under the SIL Open Font License 1.1 (texts in `assets/fonts/`).

## Artwork and trademarks

The banners, icons and logos of this site and of the repositories are flat artwork drawn in code by Zar, with no Minecraft textures or lettering. The in-game screenshots show the projects running in Minecraft.

Minecraft and its textures, fonts and lettering belong to Mojang Studios. No licence of these projects covers them.

## Credits

- **Zar**, author of the projects and maintainer of the BlockProt Reloaded fork.
- **spnda**, creator of BlockProt, and the translators of BlockProt and BlockProt Reloaded, including GitLocalize contributors.
- **Gianfranco Casado (Gian)**, the Play, Options and Quit buttons of the client mod title screen and ideas for server features. Licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); used with his written permission.
- **Milo Pavone Pingaro (Zizlar)**, the client mod resource pack and the artwork of its main screen. Licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); used with his written permission.
- The developers of every component listed above.
