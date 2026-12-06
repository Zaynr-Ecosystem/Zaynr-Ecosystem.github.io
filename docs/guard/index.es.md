# Zelly's Guard { .zp-sr }

<div class="zp-banner" markdown="1">

![Zelly's Guard](../assets/images/guard/banner.png)

</div>

Zelly's Guard es una suite de protección para servidores modernos de Paper y Folia
(Minecraft 26.x). Cubre protección regional, claims con pala dorada, piedras de protección,
registro de bloques, control de PvP, tumbas de muerte, heurísticas anti-xray e integración
de bloqueo de contenedores mediante BlockProt Reloaded.

## Propósito y filosofía

Zelly's Guard reúne la protección en un único motor optimizado en lugar de repartir claims, piedras de protección, regiones, tumbas, control de PvP, registro con rollback y anti-xray entre muchos plugins separados. Un solo plugin da una sola ruta de comandos, una sola estructura de configuración, una interfaz coherente y menos piezas móviles.

- **Una sola ruta.** Todo se alcanza bajo `/zg <subcomando>`.
- **Modular.** Cada función es un módulo con su propio `modules/<módulo>/config.yml`, que se activa o desactiva por su cuenta.
- **Interfaces modernas.** Diálogos nativos de Paper en Java, formularios de Floodgate en Bedrock y el mod de cliente opcional; nunca menús de cofre.
- **Integrar, no duplicar.** Los bloqueos de contenedores son de BlockProt Reloaded; Guard se enlaza con él y con Zelly's Nexus cuando funcionan juntos.
- **Hecho para el Paper actual.** Java 25, Paper, Purpur y Folia 26.x, con inglés y español dentro del jar.

Guard está en desarrollo activo (0.1.0-alpha). El registro con rollback, la lista negra de bloques y el anti-xray vienen activados; desactiva cualquier módulo en su archivo o con `/zg config disable <módulo>`.

## Por dónde empezar

**Reclama tu primer terreno (jugadores)**

<div class="zp-steps" markdown="1">

1. Usa `/zg claim wand` y toma la pala dorada.
2. Haz clic derecho en una esquina, luego en la esquina opuesta, y usa `/zg claim confirm`.
3. Abre `/zg` > Ubicaciones para ver tu parcela, sus coordenadas y su dimensión; añade a un amigo con `/zg claim trust Steve`.

</div>

**Configura el servidor (administradores)**

<div class="zp-steps" markdown="1">

1. Usa `/zg recommended all` para aplicar la configuración recomendada y luego `/zg reload`.
2. Abre `/zg admin` y cambia cualquier opción desde su menú de ajustes; cada valor de `config.yml` tiene su entrada allí.
3. Revisa la carpeta de datos (`config.yml`, `modules/`, `lang/`, `data/`, `logs/`, `backups/`) descrita en [Configuración](configuration.md#carpeta-de-datos).

</div>

Cada comando muestra sus argumentos y un ejemplo: `/zg help <comando>` (por ejemplo `/zg help claim`).

## Requisitos

| Elemento | Necesita |
|---|---|
| Servidor | Paper, Purpur o Folia 26.x |
| Java | 25 |
| Opcional | Zelly's Nexus, BlockProt Reloaded, PlaceholderAPI, LuckPerms, Floodgate, WorldEdit, WorldGuard, BlueMap o squaremap |

## Cómo está construido

Zelly's Guard reúne parcelas, piedras de protección, tumbas, control de PvP, registro de bloques y anti-xray
en un solo plugin, con un único espacio de comandos, una única estructura de configuración y una única
interfaz. El bloqueo de contenedores queda a cargo de BlockProt Reloaded.

- **Espacio de nombres unificado.** Todo es accesible estrictamente bajo `/zg <subcommand>`.
- **Subsistemas modulares.** 13 módulos funcionales operan como subsistemas independientes con
  sus propias configuraciones en `modules/<grupo>/<módulo>/config.yml` (antixray, blacklist, claims,
  combat, database, debug, graves, integrations, logging, pvp, regions, stones,
  updater), complementados por `modules/world/worlds/config.yml` para perfiles multi-mundo.
- **Enrutamiento de interfaz unificado.** Los menús se renderizan como diálogos nativos de Paper en Java (o mediante la interfaz de un mod de cliente al enlazarse con Zelly's Nexus) y formularios nativos de Bedrock con Floodgate (formularios personalizados con desplegables, controles deslizantes e interruptores donde una pantalla los tiene). Cuando los diálogos no están disponibles, Guard envía un aviso traducido indicando usar los comandos `/zg`, sin menús de inventario de cofre. El centro de usuario y las pantallas Regiones y claims, Bloqueos y protecciones, Piedras de protección, Tumbas y Recuperación, y Combate y PvP empiezan con una línea de ruta (por ejemplo `Inicio > Regiones y claims`) y un icono con una descripción corta; cada pantalla termina con Volver (si se abrió desde otra pantalla) o Cerrar; no hay botón Inicio.
- **Integrar, no duplicar.** El bloqueo de contenedores se delega a BlockProt Reloaded;
  donde ese plugin está presente, Guard detecta el enlace al arrancar y sincroniza las
  comprobaciones de construcción de regiones con sus eventos de bloqueo. Guard también se
  registra dentro de los menús de Zelly's Nexus cuando ambos plugins funcionan juntos.
- **Paper, Folia y localización EN/ES.** Orientado a Java 25 y Paper, Purpur y Folia 26.x,
  con traducciones incluidas en inglés y español.

## Crear claims con la pala dorada

1. Haz clic derecho en un bloque mientras sostienes una pala dorada para iniciar una
   selección. La interacción en sí se cancela mientras la pala está en uso.
2. El primer clic guarda la primera esquina y la muestra; el segundo clic completa el claim.
   Un clic adicional reinicia la sesión y comienza una nueva selección.

Reglas de creación:

- Ambas esquinas deben estar en el mismo mundo.
- El claim se expande automáticamente desde la altura mínima hasta la máxima del mundo.
- Cada lado debe medir al menos `min_size` bloques (4 por defecto, `modules/land/regions/config.yml`).
- La parcela debe caber en tus bloques de parcela (consulta [Claims](modules/claims.md)).
- Se rechaza superponerse a una región existente en el mismo mundo.

Los claims nuevos se guardan con un nombre generado (`claim|<player>|<x>_<z>`) y prioridad 5.
La respuesta visual de las esquinas es un resaltado de bloque dorado, que se borra cuando
sales del juego o dejas de sostener una pala dorada.

Los claims se gestionan con `/zg claim` o con su diálogo de ajustes (`/zg claim menu`): los
miembros reciben confianza `access`, `container`, `build` o `manage`, y las banderas se fijan por
parcela. La gestión actúa sobre la parcela en la que estás.

## Piedras de protección

Una piedra de protección es un objeto etiquetado que se entrega con `/zg stone give` (o se compra,
si tiene precio). Al colocarlo se crea una zona protegida a su alrededor con prioridad 10; un bloque
minado del mundo nunca lo hace. Se rechaza superponerse al cuboide protegido de otro jugador, y cada
jugador puede mantener hasta el número configurado de piedras (5 por defecto). El propietario de la
piedra, o un jugador con `zguard.bypass`, puede romperla para liberar el área y recuperar el objeto;
cualquier otra persona queda bloqueada. Ver [Piedras de protección](modules/stones.md).

## Flags de región

- `build` - colocación y rotura de bloques
- `interact` - interacciones con bloques
- `pvp` - daño entre jugadores
- `mob-spawning` - aparición natural de monstruos
- `fire` - propagación del fuego y quemado de bloques
- `explosions` - daño de explosiones a los bloques
- `entry` - entrada de jugadores sin confianza de acceso

Los propietarios y miembros de una región actúan según su nivel de confianza; a todos los
demás se les deniega con un mensaje traducido.

## Integraciones

- **Zelly's Nexus.** Cuando ambos plugins funcionan juntos, Guard registra una entrada de
  menú "Zelly's Guard" en el menú principal de Nexus que abre el centro de usuario de Guard (`nexus.integrate_command_and_menu`, activado por defecto).
- **BlockProt Reloaded.** Se detecta al arrancar, con el enlace activo notificado; `/zg blockprot` abre sus
  menús y la consola recomienda instalarlo cuando falta.
- **Informe de arranque.** La secuencia de arranque detecta Zelly's Nexus, Floodgate,
  PlaceholderAPI, LuckPerms y BlockProt Reloaded, e informa de cada uno como encontrado o no
  encontrado.
- **Placeholders.** Con PlaceholderAPI instalado, Guard registra `%zguard_claims%`,
  `%zguard_region%`, `%zguard_pvp%` y `%zguard_combat%`.
- **WorldGuard.** No se pueden crear claims ni piedras de protección sobre una región de
  WorldGuard que no sea del jugador.
- **Citizens.** Los NPC no cuentan para la protección PvP ni para el marcado en combate.
- **Importar GriefPrevention y WorldGuard.** `/zg import griefprevention` convierte los claims de
  jugadores en parcelas de Guard y `/zg import worldguard` convierte las regiones de WorldGuard en
  regiones de Guard.
- **BlueMap y squaremap.** Las parcelas se dibujan en el mapa web cuando uno de ellos está instalado.
- **WorldEdit.** `/zg region create <name>` sin radio usa tu selección de WorldEdit.
- **ViaVersion.** Los jugadores con clientes anteriores a la 1.21.6 no pueden mostrar diálogos;
  Guard les indica que usen los comandos.
- **LuckPerms.** `/zg` y sus subcomandos solo se muestran y sugieren a quien tiene permiso para
  usarlos, así que la visibilidad sigue el grupo de cada jugador.
- **bStats.** Estadísticas de uso anónimas; se desactivan en `plugins/bStats/config.yml`.
- **API para desarrolladores.** Un pequeño servicio de API expone la versión del plugin, si
  un módulo está habilitado, la apertura del centro de usuario y las comprobaciones de
  construcción/interacción para otros plugins.

Algunos nombres de módulos y funciones se parecen a los de otros plugins porque cubren la misma tarea. Son
implementaciones originales, escritas para un servidor comunitario y para uso público.

## Licencia

Software libre bajo la licencia GNU GPL v3 (GPL-3.0-or-later). Los nombres y logos están reservados; las peticiones sobre forks y dinero están en la [política del proyecto](../policy.md). Más en [Acerca de](../about.md).

## Referencia

- [Comandos](commands.md)
- [Configuración](configuration.md)
- [Referencia de configuración](../reference/guard.md)
