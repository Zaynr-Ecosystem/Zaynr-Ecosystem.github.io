# Zelly's Nexus { .zp-sr }

<div class="zp-banner" markdown="1">

![Zelly's Nexus](../assets/images/nexus/banner.png)

</div>

Un solo plugin para los servicios diarios de un servidor Paper: acceso, hogares, warps, clanes, chat, sanciones, lista de jugadores, herramientas de inventario y un editor de ítems. Todo se ejecuta bajo `/zn <módulo> <acción>`.

## Propósito y filosofía

Zelly's Nexus reúne en un único plugin optimizado los servicios que un servidor tendría que montar con muchos plugins separados: acceso, hogares y warps, clanes, chat, sanciones, lista de jugadores, herramientas de inventario, kits y un editor de ítems. Muchos plugins separados generan un mar de configuraciones, más coste de rendimiento y problemas de compatibilidad; un solo plugin da una sola ruta de comandos, una sola estructura de configuración, una interfaz coherente y menos piezas móviles.

- **Modular por construcción.** Cada función es un módulo que activas o desactivas por su cuenta, con su propio archivo de ajustes. Nada es todo o nada.
- **Una sola ruta.** Todo funciona bajo `/zn <módulo> <acción>`, así vanilla y los demás plugins conservan sus comandos.
- **Interfaces modernas primero.** Diálogos nativos de Paper en Java, formularios de Floodgate en Bedrock y el mod de cliente opcional; nunca menús de cofre.
- **Hecho para el Paper actual.** Java 25, Paper, Purpur y Folia 26.x.
- **Traducido desde el principio.** Inglés y español dentro del jar, y cada texto se puede editar.

Algunos nombres de módulos se parecen a los de otros plugins. No son copias: son los nombres más claros para lo que hace cada módulo, pensados para un servidor de comunidad y para uso público.

Nexus está en desarrollo activo: los módulos, comandos y pantallas siguen creciendo de una versión a otra.

## Por dónde empezar

<div class="zp-steps" markdown="1">

1. **Instala y arranca.** Sigue [Primera configuración](../ftc.md) y ejecuta `/zn recommended` para aplicar los ajustes sugeridos.
2. **Aprende la estructura de comandos.** [Comandos](commands.md) lista cada comando con su sintaxis, permiso y comportamiento en consola. `/zn` abre el menú de módulos y `/zn help` muestra lo que el emisor puede usar.
3. **Activa o desactiva módulos.** [Módulos](modules.md) describe los comandos, permisos y almacenamiento de cada uno. Cada módulo tiene su propia carpeta, `modules/<grupo>/<módulo>/config.yml`.
4. **Busca un ajuste.** [Configuración](configuration.md) explica la estructura; la [referencia de configuración](../reference/nexus.md) lista cada clave con su valor por defecto.

</div>

## Requisitos

| Elemento | Necesita |
|---|---|
| Servidor | Paper, Purpur o Folia 26.x (sin Spigot ni versiones antiguas de Minecraft) |
| Java | 25 |
| Opcional | PlaceholderAPI, LuckPerms, Vault, DiscordSRV, ViaVersion, Geyser y Floodgate, BlockProt Reloaded |

En Folia las tareas pasan por el planificador de regiones. El inglés y el español vienen dentro del jar y una clave que falte recurre al inglés.

## Cómo está construido

- **Módulos.** Cada función es un módulo con su propio archivo de ajustes. Un módulo desactivado se omite al arrancar y aparece como desactivado en el informe de arranque.
- **Una sola ruta de comandos.** Todo pasa por `/zn`, con atajos registrados como `/zn spawn`. Nexus no añade alias de nivel superior, así que no choca con vanilla ni con otros plugins.
- **Menús.** Los jugadores de Java reciben diálogos nativos de Paper y los de Bedrock formularios de Floodgate con desplegables, deslizadores e interruptores. Si un diálogo no está disponible, el jugador recibe un aviso traducido para usar el comando `/zn`. Las vistas de contenedor existen solo para `/zn inventory see` y `/zn inventory endersee`. El diseño de los diálogos sigue a [BlockProt Reloaded](../blockprot/index.md).
- **Barrera de acceso.** Mientras el módulo auth está cargado, un jugador sin sesión iniciada no puede moverse, construir, interactuar, escribir en el chat, soltar ni recoger objetos, recibir daño, hacer clic en inventarios ni ejecutar comandos que no sean los de auth.
- **Mod de cliente.** Con un mod de cliente compatible, Nexus envía los datos del hub y el estado de autenticación por su canal de plugin (`ui/v1`). Sin el mod no cambia nada.

## Integraciones

Al arrancar, Nexus informa de cuáles de estos ha encontrado: PlaceholderAPI, LuckPerms, Geyser, Floodgate, BlockProt o BlockProt Reloaded.

El banner de la consola muestra solo Zelly's Nexus, también con BlockProt Reloaded instalado. Con Zelly's Guard instalado muestra en su lugar el banner de Zaynr Ecosystem, con Guard, Nexus y BlockProt Reloaded.

| Plugin | Qué hace Nexus con él |
|---|---|
| PlaceholderAPI | Registra `%znexus_clan%`, `%znexus_clan_rank%`, `%znexus_clan_members%`, `%znexus_clan_owner%`, `%znexus_homes%`, `%znexus_homes_max%`, `%znexus_balance%`, `%znexus_balance_raw%`, `%znexus_afk%` |
| Vault | Con el módulo de economía activo, Nexus es el proveedor de economía |
| DiscordSRV | Reenvía sanciones, expulsiones, entradas y eventos de clan |
| ViaVersion | Los clientes anteriores a 1.21.6 usan la ruta de comandos en lugar de diálogos |
| EssentialsX | `/zn import essentials` trae hogares y warps |
| Floodgate | El módulo integrations informa de si un jugador entró por Floodgate |

Otros plugins pueden añadir entradas de menú y subcomandos con el servicio `NexusApi`, que también expone la versión del plugin, el idioma activo y el estado de los diálogos. Nexus envía estadísticas de uso anónimas a bStats; se desactivan en `plugins/bStats/config.yml`.

Algunos nombres de módulos coinciden con los de otros plugins porque cubren la misma tarea. El código es original.

## Licencia

Software libre bajo la licencia GNU GPL v3 (GPL-3.0-or-later). Los nombres y logos están reservados; las peticiones sobre forks y dinero están en la [política del proyecto](../policy.md). Más en [Acerca de](../about.md).

## Referencia

- [Comandos](commands.md)
- [Módulos](modules.md)
- [Configuración](configuration.md)
- [Referencia de configuración](../reference/nexus.md)
