# Licencias y créditos

Licencias de cada producto, componentes de terceros que usan, quién los hizo y los avisos legales.

!!! info "Aviso de no afiliación"
    Este no es un producto oficial de Minecraft. No está aprobado por Mojang ni por Microsoft ni asociado con ellos.

## Licencias de los productos

| Producto | Licencia | Código fuente |
|---|---|---|
| Zelly's Nexus | GNU GPL v3 (GPL-3.0-or-later) | Privado mientras está en desarrollo |
| Zelly's Guard | GNU GPL v3 (GPL-3.0-or-later) | Privado mientras está en desarrollo |
| BlockProt Reloaded | [GNU General Public License 3.0](https://github.com/Zaynr-Ecosystem/BlockProt-Reloaded/blob/main/LICENSE) | [Público](https://github.com/Zaynr-Ecosystem/BlockProt-Reloaded) |
| Mod de cliente | PolyForm Noncommercial 1.0.0 con términos adicionales del proyecto | Privado mientras está en desarrollo |
| Este sitio de documentación | [PolyForm Noncommercial 1.0.0 con términos adicionales del proyecto](https://github.com/Zaynr-Ecosystem/Zaynr-Ecosystem.github.io/blob/main/LICENSE) | [Público](https://github.com/Zaynr-Ecosystem/Zaynr-Ecosystem.github.io) |

Nexus, Guard y BlockProt Reloaded son software libre bajo la GPL: puedes ejecutarlos, estudiarlos, modificarlos y compartirlos, y una copia que compartas mantiene el código abierto bajo la misma licencia y conserva los avisos de copyright. La GPL no permite que un proyecto prohíba vender o hacer forks, así que los deseos del autor sobre forks y dinero, y las reglas de nombres y logos, están en la [política del proyecto](policy.md); los deseos son peticiones y los nombres están reservados. El mod y este sitio mantienen PolyForm Noncommercial 1.0.0 con términos adicionales del proyecto: se permite usarlos en un servidor que genere ingresos; no se permite venderlos ni cobrar por ellos o por una versión modificada. El texto completo está en el archivo `LICENSE` de cada proyecto. Estas licencias solo cubren lo que es del autor: cada componente de terceros conserva su propia licencia.

Todo el software es gratuito. No hay funciones de pago ni versiones de pago. Las donaciones voluntarias no dan nada a cambio.

## Componentes de terceros

"Incluido" significa que el código está dentro del jar. "Compilado contra" significa que el plugin se construye con él y lo aporta el servidor u otro plugin.

### Zelly's Nexus

| Componente | Versión | Licencia | Uso |
|---|---|---|---|
| [bStats](https://github.com/Bastian/bStats-Metrics) | 3.2.1 | MIT | Incluido |
| [bcrypt](https://github.com/patrickfav/bcrypt) y [bytes](https://github.com/patrickfav/bytes-java) | 0.10.2 y 1.5.0 | Apache-2.0 | Incluido |
| [SnakeYAML](https://bitbucket.org/snakeyaml/snakeyaml) | 2.7 | Apache-2.0 | Incluido |
| [Paper API](https://github.com/PaperMC/Paper/blob/main/LICENSE.md) | 26.3 | GPL-3.0, con partes bajo MIT | Compilado contra |
| [Gson](https://github.com/google/gson), [Log4j](https://logging.apache.org/log4j/) | 2.11.0, 2.26.0 | Apache-2.0 | Compilado contra |
| [PlaceholderAPI](https://github.com/PlaceholderAPI/PlaceholderAPI) | 2.11.6 | GPL-3.0 | Compilado contra, opcional |
| [VaultAPI](https://github.com/MilkBowl/VaultAPI) | 1.7.1 | LGPL-3.0 | Compilado contra, opcional |
| [Floodgate](https://github.com/GeyserMC/Floodgate), [Cumulus](https://github.com/GeyserMC/Cumulus) | 2.2.4-SNAPSHOT, 1.1.2 | MIT | Compilado contra, opcional |
| [PacketEvents](https://github.com/retrooper/packetevents), [DiscordSRV](https://github.com/DiscordSRV/DiscordSRV) | la instalada | GPL-3.0 | Opcional, usado en ejecución |
| [LuckPerms](https://github.com/LuckPerms/LuckPerms) | la instalada | MIT | Opcional, usado en ejecución |
| [ViaVersion](https://github.com/ViaVersion/ViaVersion) | la instalada | GPL-3.0, API bajo MIT | Opcional, usado en ejecución |
| [Multiverse-Core](https://github.com/Multiverse/Multiverse-Core) | la instalada | BSD-3-Clause | Opcional, detectado en ejecución |

Nexus también usa [Netty](https://netty.io/) (Apache-2.0) y clases del servidor de Minecraft en ejecución. `/zn import essentials` lee los archivos de datos de EssentialsX; no se usa código de EssentialsX.

### Zelly's Guard

| Componente | Versión | Licencia | Uso |
|---|---|---|---|
| [bStats](https://github.com/Bastian/bStats-Metrics) | 3.2.1 | MIT | Incluido |
| [HikariCP](https://github.com/brettwooldridge/HikariCP) | 6.3.0 | Apache-2.0 | Se descarga al arrancar el servidor |
| [sqlite-jdbc](https://github.com/xerial/sqlite-jdbc) | 3.49.1.0 | Apache-2.0, con una parte de estilo BSD | Se descarga al arrancar el servidor |
| [MariaDB Connector/J](https://github.com/mariadb-corporation/mariadb-connector-j) | 3.5.11 | LGPL-2.1-or-later | Se descarga al arrancar el servidor |
| [SLF4J API](https://github.com/qos-ch/slf4j) | la que declara HikariCP | MIT | Se descarga al arrancar el servidor |
| [Paper API](https://github.com/PaperMC/Paper/blob/main/LICENSE.md) | 26.3 | GPL-3.0, con partes bajo MIT | Compilado contra |
| [SnakeYAML](https://bitbucket.org/snakeyaml/snakeyaml) | 2.4 | Apache-2.0 | Compilado contra |
| [WorldEdit](https://github.com/EngineHub/WorldEdit) | 7.3.0 | GPL-3.0 | Compilado contra, opcional |
| [WorldGuard](https://github.com/EngineHub/WorldGuard) | 7.0.12 | LGPL-3.0 | Compilado contra, opcional |
| [PlaceholderAPI](https://github.com/PlaceholderAPI/PlaceholderAPI) | 2.11.6 | GPL-3.0 | Compilado contra, opcional |
| [BlockProt Reloaded](https://github.com/Zaynr-Ecosystem/BlockProt-Reloaded) | 1.4.7, compilado desde su código | GPL-3.0 | Compilado contra, opcional |
| [BlueMapAPI](https://github.com/BlueMap-Minecraft/BlueMapAPI), [squaremap](https://github.com/jpenilla/squaremap) | 2.7.2, 1.4.4 | MIT | Compilado contra, opcional |
| [Dynmap Core API](https://github.com/webbukkit/dynmap) | 3.8 | Apache-2.0 | Compilado contra, opcional |
| [Floodgate](https://github.com/GeyserMC/Floodgate), [Cumulus](https://github.com/GeyserMC/Cumulus) | 2.2.4-SNAPSHOT, 1.1.2 | MIT | Compilado contra, opcional |
| [LuckPerms](https://github.com/LuckPerms/LuckPerms) | la instalada | MIT | Opcional, usado en ejecución |
| [ViaVersion](https://github.com/ViaVersion/ViaVersion) | la instalada | GPL-3.0, API bajo MIT | Opcional, usado en ejecución |

`/zg import griefprevention` lee los archivos de parcelas de GriefPrevention; no se usa código de GriefPrevention. El plugin incluye una lista de nombres de objetos y texturas generada a partir del cliente de Minecraft; no contiene imágenes.

### BlockProt Reloaded

Un fork de [BlockProt](https://github.com/spnda/BlockProt), de spnda, bajo la misma licencia GPL-3.0 y con los avisos de copyright originales conservados.

| Componente | Versión | Licencia | Uso |
|---|---|---|---|
| [bStats](https://github.com/Bastian/bStats-Metrics) | 3.2.1 | MIT | Incluido |
| [FoliaLib](https://github.com/TechnicallyCoded/FoliaLib) | 0.5.1 | MIT | Incluido |
| [Item-NBT-API](https://github.com/tr7zw/Item-NBT-API) | 2.16.1 | MIT | Incluido |
| [HikariCP](https://github.com/brettwooldridge/HikariCP) | 7.1.0 | Apache-2.0 | Incluido |
| [Caffeine](https://github.com/ben-manes/caffeine) | 3.3.1 | Apache-2.0 | Incluido |
| [SquirrelID](https://github.com/EngineHub/SquirrelID) | 0.3.2 | LGPL-3.0 | Incluido |
| [Adventure y MiniMessage](https://github.com/KyoriPowered/adventure) | 4.17.0 | MIT | Incluido |
| [Examination](https://github.com/KyoriPowered/examination) | la que declara Adventure | MIT | Incluido |
| [SLF4J API](https://github.com/qos-ch/slf4j) | 2.0.17 | MIT | Incluido |
| [JetBrains annotations](https://github.com/JetBrains/java-annotations) | 26.1.0 | Apache-2.0 | Incluido |
| [MySQL Connector/J](https://github.com/mysql/mysql-connector-j) | 26.10.0 | GPL-2.0 con la Universal FOSS Exception | Incluido |
| [Paper API](https://github.com/PaperMC/Paper/blob/main/LICENSE.md) | 1.21.7 por defecto | GPL-3.0, con partes bajo MIT | Compilado contra |
| [Apache Commons Lang](https://github.com/apache/commons-lang) | 3.22.0 | Apache-2.0 | Compilado contra |
| [PlaceholderAPI](https://github.com/PlaceholderAPI/PlaceholderAPI) | 2.12.3 | GPL-3.0 | Compilado contra, opcional |
| [WorldGuard](https://github.com/EngineHub/WorldGuard) | 7.0.17 | LGPL-3.0 | Compilado contra, opcional |
| [Towny](https://github.com/TownyAdvanced/Towny) | 0.103.2.7 | CC BY-NC-ND 3.0 | Compilado contra, opcional |
| [LandsAPI](https://github.com/IncrediblePlugins/LandsAPI) | 6.28.11 | No se encontró licencia | Compilado contra, opcional |
| [ClaimChunk](https://github.com/cjburkey01/ClaimChunk) | 0.0.25-FIX3 | MIT | Compilado contra, opcional |
| [Residence](https://github.com/Zrips/Residence) | 6.0.2.3 | Archivo GPL-3.0 en el jar; la página del repositorio no muestra ninguna | Compilado contra, opcional |
| [GriefPrevention](https://github.com/GriefPrevention/GriefPrevention) | 16.18.8 | GPL-3.0 | Compilado contra, opcional |
| [Floodgate](https://github.com/GeyserMC/Floodgate), [Cumulus](https://github.com/GeyserMC/Cumulus) | 2.2.5-SNAPSHOT, 1.1.2 | MIT | Compilado contra, opcional |
| [Geyser](https://github.com/GeyserMC/Geyser) | la instalada | MIT | Opcional, usado en ejecución |
| [WorldEdit](https://github.com/EngineHub/WorldEdit), [FastAsyncWorldEdit](https://github.com/IntellectualSites/FastAsyncWorldEdit) | la instalada | GPL-3.0 | Integración opcional |
| [ViaVersion](https://github.com/ViaVersion/ViaVersion), [ViaBackwards](https://github.com/ViaVersion/ViaBackwards) | la instalada | GPL-3.0 (API de ViaVersion bajo MIT) | Opcional |
| [SkinsRestorer](https://github.com/SkinsRestorer/SkinsRestorer) | la instalada | GPL-3.0 | Opcional, usado en ejecución |

### Mod de cliente

El jar no contiene ninguna librería de terceros. Funciona sobre [Minecraft Java Edition](https://www.minecraft.net/en-us/eula) 26.3 con [Fabric Loader](https://github.com/FabricMC/fabric-loader) 0.19.5 o superior y [Fabric API](https://github.com/FabricMC/fabric) 0.163.0+26.3 (Apache-2.0), y usa [Mixin](https://github.com/FabricMC/Mixin) (MIT). Su arte y los créditos de sus artistas figuran en los avisos de su propio repositorio.

### Herramientas de compilación y pruebas

| Herramienta | Licencia | La usan |
|---|---|---|
| [Gradle](https://github.com/gradle/gradle) 9.7.1 (BlockProt Reloaded: 9.6.1) | Apache-2.0 | Plugins y mod |
| [Shadow](https://github.com/GradleUp/shadow) 9.6.1, [run-paper](https://github.com/jpenilla/run-task) 3.1.0 y 3.0.2 | Apache-2.0 | Plugins |
| [hangar-publish-plugin](https://github.com/HangarMC/hangar-publish-plugin) 0.1.4, [grgit](https://github.com/ajoberstar/grgit) 5.2.1 | Apache-2.0 | BlockProt Reloaded |
| [GitHub API for Java](https://github.com/hub4j/github-api) 1.318 | MIT | BlockProt Reloaded |
| [Fabric Loom](https://github.com/FabricMC/fabric-loom) 1.18 | MIT | Mod |
| [JUnit](https://github.com/junit-team/junit-framework) 6.1.3 (mod: 5.11.4) | EPL-2.0 | Pruebas |
| [MockBukkit](https://github.com/MockBukkit/MockBukkit) 4.116.3 | MIT | Pruebas de BlockProt Reloaded |

### Este sitio

[MkDocs](https://github.com/mkdocs/mkdocs) (BSD-2-Clause), [Material for MkDocs](https://github.com/squidfunk/mkdocs-material) (MIT) y [mkdocs-static-i18n](https://github.com/ultrabug/mkdocs-static-i18n) (MIT). El tema incluye Material Design Icons (Apache-2.0 / Pictogrammers Free License), Font Awesome Free (CC BY 4.0), Octicons (MIT) y gráficos de Twemoji (CC BY 4.0). El sitio sirve sus propias fuentes desde el mismo servidor: [Monocraft](https://github.com/IdreesInc/Monocraft) (Idrees Hassan) y [Atkinson Hyperlegible](https://github.com/googlefonts/atkinson-hyperlegible) (Braille Institute of America), ambas con la licencia SIL Open Font 1.1 (textos en `assets/fonts/`).

## Arte y marcas

Los banners, iconos y logos de este sitio y de los repositorios son arte plano dibujado en código por Zar, sin texturas ni letras de Minecraft. Las capturas del juego muestran los proyectos funcionando en Minecraft.

Minecraft y sus texturas, fuentes y letras pertenecen a Mojang Studios. Ninguna licencia de estos proyectos las cubre.

## Créditos

- **Zar**, autor de los proyectos y mantenedor del fork BlockProt Reloaded.
- **spnda**, que creó BlockProt, y quienes tradujeron BlockProt y BlockProt Reloaded, incluidas las contribuciones en GitLocalize.
- **Gianfranco Casado (Gian)**, los botones Jugar, Opciones y Salir de la pantalla de título del mod de cliente y ideas para funciones de servidor. Licencia [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); usado con su permiso escrito.
- **Milo Pavone Pingaro (Zizlar)**, el pack de recursos del mod de cliente y el arte de su pantalla principal. Licencia [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); usado con su permiso escrito.
- Quienes desarrollan cada componente listado arriba.
