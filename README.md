<div align="center">

<!-- BANNER: 640px wide. Replace the src below with the project banner; keep the image in this place. -->
<img src="docs/assets/images/ecosystem/banner.png" alt="Zaynr Ecosystem banner" width="640" />

# Zaynr Ecosystem

![MkDocs Material](https://img.shields.io/badge/docs-MkDocs%20Material-blue?style=flat-square) ![English and Spanish](https://img.shields.io/badge/languages-EN%20%7C%20ES-green?style=flat-square) ![Minecraft 26.x](https://img.shields.io/badge/Minecraft-26.x-informational?style=flat-square) ![License](https://img.shields.io/badge/license-GPL--3.0--or--later%20%7C%20PolyForm--NC--1.0.0-lightgrey?style=flat-square)

**Plugins for Paper servers and an optional client mod, built around the same menus for players and staff.**

</div>

## Features

| Project | What it does | License | Source |
|---|---|---|---|
| [Zelly's Nexus](https://zaynr-ecosystem.github.io/nexus/) | Everyday server services: login, homes, warps, clans, chat, bans, economy | GPL-3.0-or-later | not public yet |
| [Zelly's Guard](https://zaynr-ecosystem.github.io/guard/) | Claims, regions, protection stones, logging, PvP, graves | GPL-3.0-or-later | not public yet |
| [BlockProt Reloaded](https://zaynr-ecosystem.github.io/blockprot/) | Block, container and entity locks | GPL-3.0 | [repository](https://github.com/Zaynr-Ecosystem/BlockProt-Reloaded) |
| [Client mod](https://zaynr-ecosystem.github.io/community/mod/) (community) | Optional Fabric client mod for richer menus | PolyForm NC | not public yet |

This repository holds the public documentation site for all of them.

## Install

Each project is installed on its own and the plugins work alone or together. BlockProt Reloaded has [public releases](https://github.com/Zaynr-Ecosystem/BlockProt-Reloaded/releases). Nexus, Guard and the mod have no public release yet; their repositories are not public.

## Quick start

Follow [First-time configuration](https://zaynr-ecosystem.github.io/ftc/): put the jars in `plugins/`, start the server, apply the recommended setup, restart.

## Commands and permissions

[Nexus](https://zaynr-ecosystem.github.io/nexus/commands/) · [Guard](https://zaynr-ecosystem.github.io/guard/commands/) · [BlockProt Reloaded](https://zaynr-ecosystem.github.io/blockprot/commands/)

## Configuration

[Nexus](https://zaynr-ecosystem.github.io/nexus/configuration/) · [Guard](https://zaynr-ecosystem.github.io/guard/configuration/) · [BlockProt Reloaded](https://zaynr-ecosystem.github.io/blockprot/configuration/) · [Mod](https://zaynr-ecosystem.github.io/community/mod/)

## Integrations

BlockProt Reloaded loads first, then Nexus, then Guard. Guard adds itself to the Nexus menu, keeps BlockProt Reloaded locks consistent with claims, and the mod connects through Nexus. Details: [ecosystem integrations](https://zaynr-ecosystem.github.io/integrations/).

## Compatibility

| Project | Minecraft | Server or loader | Java |
|---|---|---|---|
| Zelly's Nexus | 26.1.2 to 26.3 | Paper, Purpur, Folia | 25 |
| Zelly's Guard | 26.1.2 to 26.3 | Paper, Purpur, Folia | 25 |
| BlockProt Reloaded | 1.21.7 to 26.3 | Paper, Purpur, Folia | 21+ (25 for 26.x) |
| Client mod | 26.3 | Fabric client | 25 |

## Wiki

[English](https://zaynr-ecosystem.github.io/) · [Español](https://zaynr-ecosystem.github.io/es/)

## Support

Open an issue in the repository of the project concerned. Mistakes in the documentation belong in this repository. You can support development through [GitHub Sponsors](https://github.com/sponsors/Zaynr-Ecosystem). Donations give nothing in return.

Publisher: Zar. Contact: vgomez89@outlook.com.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md) and [SCOPE.md](SCOPE.md).

Pages live in `docs/` as English (`.md`) and Spanish (`.es.md`) pairs; change both. Document only behavior verified in code or tests. Build locally with Python 3:

```bash
pip install -r requirements.txt
mkdocs build --strict
mkdocs serve
```

The strict build must pass; pushes to `main` publish the site (`.github/workflows/pages.yml`).

## Security

Report vulnerabilities privately as described in [SECURITY.md](SECURITY.md). What is stored and sent: [PRIVACY.md](legal/PRIVACY.md).

## License

The documentation is licensed under the PolyForm Noncommercial License 1.0.0 with additional project terms; see [LICENSE](LICENSE). Each project has its own licence, listed above. Names, logos and the author's requests on forks and money are in the [project policy](docs/policy.md). The licence covers only what the author owns: it grants no right to Minecraft material or to third-party components. See the [third-party notices](legal/THIRD_PARTY_NOTICES.md) and the [licences and credits page](docs/licences.md).

## Credits

Made by Zar, the author.

- Site: [MkDocs](https://www.mkdocs.org/), [Material for MkDocs](https://squidfunk.github.io/mkdocs-material/) by Martin Donath, [mkdocs-static-i18n](https://github.com/ultrabug/mkdocs-static-i18n).
- Banners and icons: flat artwork drawn in code by Zar, with no Minecraft textures or lettering.
- BlockProt Reloaded is based on [BlockProt](https://github.com/spnda/BlockProt) by spnda.

Not an official Minecraft product. Not approved by or associated with Mojang or Microsoft.
