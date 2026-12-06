# Server settings for the client mod

!!! warning "Community information, not part of the plugins"
    This section is for members of the community server. Nothing here is part of Zelly's Nexus, Zelly's Guard or BlockProt Reloaded, and none of them needs it.

## config.yml: client profile and feature switches

Settings under `clientmod` are sent to connected clients during the `zelly:clientmod` `ui/v1` handshake (`welcome`) and pushed live through `profile_update` when the profile changes, without rejoining. Clients without the mod are skipped without error. Unknown feature IDs are ignored by the client, and server permissions are never inferred from client messages.


| Key | Default | Notes |
|---|---|---|
| `clientmod.profile` | `consumer` | Profile advertised to connected clients when no plugin has activated one through the API (`consumer` by default) |
| `clientmod.features.ui_menus` | `true` | Allow server-driven mod menu replacement over `ui/v1` |
| `clientmod.features.hub` | `true` | Allow the in-game `K` control hub over `ui/v1` |
| `clientmod.features.auth_gate` | `true` | Allow client `ZaynrAuthScreen` auth gate integration |
| `clientmod.features.animations` | `true` | Allow client UI animations when connected to this server |
| `clientmod.features.custom_title` | `true` | Allow custom title screen and splash branding when connected |

Servers that still have these settings under an older section name are moved to `clientmod` automatically on start, with the previous `config.yml` saved in `backups/`. Nothing needs to be edited by hand.
