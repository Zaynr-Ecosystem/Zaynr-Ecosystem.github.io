# HollowKraft

!!! warning "Información de la comunidad, no forma parte de los plugins"
    Esta sección es para los miembros del servidor de la comunidad. Nada de lo que aparece aquí forma parte de Zelly's Nexus, Zelly's Guard ni BlockProt Reloaded, y ninguno lo necesita.

**HollowKraft** es un servidor de supervivencia comunitario construido con las herramientas documentadas en este sitio. Nexus, Guard y el mod de cliente opcional son herramientas generales de supervivencia: cualquier servidor puede usarlas sin HollowKraft. Esta página explica cómo las usa el servidor y los pocos puntos donde el código se comporta de forma distinta por él.

## Qué usa el servidor

| Área | Aportado por |
|---|---|
| Acceso, cuentas e inicio de sesión automático de Bedrock | Módulo Auth de [Zelly's Nexus](../nexus/index.md) |
| Clanes, chat, hogares, warps y el hub del jugador | Módulos de [Zelly's Nexus](../nexus/index.md) |
| Parcelas, regiones, tumbas, PvP y perfiles de mundo | [Zelly's Guard](../guard/index.md) |
| Bloqueos de bloques y contenedores | [BlockProt Reloaded](../blockprot/index.md) |
| Interfaz de cliente opcional | [Zaynr Client](mod.md) |

## Plataformas

- **Java Edition:** los clientes vanilla funcionan con los diálogos nativos de Paper. El [Zaynr Client](mod.md) opcional añade una pantalla de título personalizada, un hub de control en `K` y animaciones de cliente.
- **Bedrock Edition:** los jugadores entran mediante Geyser y Floodgate y reciben formularios de Floodgate (incluidos formularios personalizados con desplegables, controles deslizantes e interruptores). Los mods de Fabric no pueden ejecutarse en Bedrock, así que las pantallas personalizadas de Java no se aplican ahí.

Nunca hace falta modificar el cliente para jugar.

## Mundos

[Zelly's Guard](../guard/modules/worlds.md) define perfiles por mundo. Por defecto trae un perfil `pvp` en el mundo `world_pvp` y un perfil `peaceful` en `world_peaceful`, cada uno con su propia dificultad, PvP, conservación de inventario, reaparición, borde del mundo y reglas de parcelas. Nexus lee esos perfiles.

## Créditos

- **Gianfranco Casado (Gian)**: los botones Jugar, Opciones y Salir de la pantalla de título e ideas para funciones del servidor. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- **Milo Pavone Pingaro (Zizlar)**: el pack de recursos y el arte de la pantalla principal. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

Ambos dieron su permiso por escrito. La lista completa de licencias y créditos está en la página [Licencias y créditos](../licences.md).

## Relacionado

- [Integraciones](../integrations.md) explica cómo trabajan juntos Nexus, Guard y BlockProt Reloaded, incluido `/zn recommended`.
- [Configuración](../nexus/configuration.md) enumera los interruptores de perfil y funciones de `clientmod`.
