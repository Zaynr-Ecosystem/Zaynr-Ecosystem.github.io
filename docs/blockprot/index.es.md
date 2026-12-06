# BlockProt Reloaded { .zp-sr }

<div class="zp-banner" markdown="1">

![BlockProt Reloaded](../assets/images/bpr/banner.png)

</div>

Bloqueos para cofres, hornos, barriles, puertas, trampillas, marcos de objetos, vehículos y mesas de trabajo en servidores Paper. Los jugadores bloquean desde un menú (diálogo nativo de Paper o formulario de Bedrock) y no necesitan comandos. Es un fork GPL-3.0 de [spnda/BlockProt](https://github.com/spnda/BlockProt), mantenido por Zar. Versión actual: {{ bpr.main }}.

## Propósito y filosofía

Un solo plugin para cada bloqueo del servidor: cofres, puertas, marcos, vehículos y estaciones de trabajo comparten un menú en lugar de un plugin cada uno.

- **Menús, no comandos.** Los jugadores bloquean y comparten un bloque desde un diálogo nativo de Paper (un formulario en Bedrock); `/bp` ofrece las mismas acciones a quien prefiere escribir.
- **Amigos con niveles.** Da a un amigo permiso para abrir, depositar o gestionar, bloque a bloque o para todo lo tuyo.
- **Hecho para el Paper actual.** Paper, Purpur y Folia, con ediciones aparte para versiones de Minecraft más antiguas.
- **Traducido.** Inglés y español incluidos, cada texto editable.

## Por dónde empezar

<div class="zp-steps" markdown="1">

1. **Instala.** Pon el jar en `plugins/`, arranca el servidor una vez y deténlo. Mira [Primera configuración](../ftc.md) si usas también Nexus o Guard.
2. **Pruébalo.** Coloca un cofre y luego agáchate y haz clic derecho en él. Se abre el menú de bloqueo y el cofre ya es tuyo.
3. **Revisa comandos y permisos.** [Comandos y permisos](commands.md) cubre `/bp` y sus subcomandos.
4. **Ajústalo.** [Configuración](configuration.md) lista cada clave, incluidas `use_menus` y los interruptores de integración.

</div>

## Requisitos

| Elemento | Necesita |
|---|---|
| Servidor | Paper, Purpur o Folia, `1.21.7` - `26.3` (versiones anteriores: ver [Ediciones y plataforma](#ediciones-y-plataforma)) |
| Java | 21 o superior, 25 para `26.x` |
| Opcional | PlaceholderAPI, ViaVersion, Geyser y Floodgate, y los [plugins de protección](#integraciones) |

## Cómo funciona el bloqueo

- **Abrir el menú.** Agáchate y haz clic derecho en un bloque bloqueable. El menú tiene un interruptor de bloqueo, ajustes de redstone y tolvas, amigos, un nombre visible, transferencia de propiedad y, en las mesas de trabajo, un localizador del aldeano vinculado.
- **Bloqueo automático.** Los bloques se bloquean al colocarlos (por defecto). Los cofres dobles comparten un solo estado y la lista de amigos por defecto del dueño se copia a los bloqueos nuevos.
- **Amigos y niveles.** Añade amigos por bloque o como lista por defecto. Niveles: Básico (depositar y tomar), Operador (también ajustes del bloque), Gestor total (también amigos) y Personalizado.
- **Nivel personalizado.** Activa habilidades sueltas por amigo: abrir, depositar, retirar, gestionar amigos, abrir ajustes, cambiar ajustes, renombrar, inspeccionar contenido, ver el registro de auditoría, redstone.
- **Registro de auditoría.** Cada bloque anota cuándo un amigo lo abre, toma o coloca objetos, o es rechazado. Los dueños pueden recibir avisos.
- **Otras protecciones.** Los bloques bloqueados resisten explosiones, pistones y entradas no deseadas de tolvas y redstone. Las shulker box llevan su bloqueo dentro del objeto soltado. Los marcos, botes con cofre y vagonetas de almacenamiento o tolva usan el mismo agacharse y clic derecho. Los aldeanos cuyo puesto de trabajo es una mesa protegida heredan su protección.
- **Limpieza.** La expiración por mundo y la limpieza por inactividad eliminan bloqueos obsoletos, y los bloqueos de un mundo se pueden borrar con opción de deshacer.

Fuera de alcance: mods de Fabric, Forge y NeoForge, APIs inestables, sobrescribir tu configuración al actualizar y texto fijo para el jugador.

## Interfaces

Dos motores de presentación, elegidos automáticamente para cada jugador:

- **Diálogos nativos de Paper** en Paper 1.21.7 o posterior, con una paleta pastel. Sin la API de diálogos, los
  comandos de menú explican al jugador qué hacer y la consola avisa.
- **Formularios de Bedrock** para quienes entran por Geyser y Floodgate, que siguen a los diálogos.

BlockProt Reloaded (`main`) no usa menús de cofre.

## Ediciones y plataforma

| Edición | Rama | Versión | Minecraft | Java | Folia | Motores de UI | Subcomandos y auditoría |
|---|---|---|---|---|---|---|---|
| BlockProt Reloaded | `main` | {{ bpr.main }} | `1.21.7` - `26.3` | `21+` (`25` para `26.x`) | Sí | Diálogos de Paper + Formularios Bedrock | `20` subcomandos incluyendo `/bp logs` |
| BlockProt Reloaded Legacy | `BlockProt-Reloaded-Legacy` | {{ bpr.reloaded_legacy }} (`bprl-`) | `1.20.5` - `1.21.6` | `21+` | Sí | Cofre + Formularios Bedrock (sin Diálogos de Paper) | `19` subcomandos (sin `/bp logs`; auditoría por bloque con botón Reloj en cofre) |
| BlockProt Legacy | `BlockProt-Legacy` | {{ bpr.legacy }} (`bpl-`) | `1.18.2` - `1.20.4` | `17+` | `1.19.4+` | Cofre + Formularios Bedrock (sin Diálogos de Paper) | `19` subcomandos (sin `/bp logs`; auditoría por bloque con botón Reloj en cofre) |

Las ediciones Legacy solo reciben correcciones de errores y compatibilidad, nunca funciones nuevas; los diálogos nativos de Paper y `/bp logs` existen solo en BlockProt Reloaded (`main`), mientras que las ediciones Legacy usan menús de inventario de cofre y formularios de Bedrock (con auditoría por bloque desde el botón Reloj del menú de cofre). Las tres ediciones mantienen el nombre de plugin `BlockProtReloaded` (compartiendo carpeta de datos y permisos), establecen `notify_op_of_updates: true` por defecto, consultan actualizaciones en `Zaynr-Ecosystem/BlockProt-Reloaded`, y muestran un aviso rojo de versión no compatible antes de deshabilitar el plugin cuando se inician en una versión de Minecraft anterior o posterior al rango de esa edición. Las ediciones Legacy no se prueban en un servidor `1.18.2` - `1.21.6` en ejecución; las cubren los tests unitarios y las comprobaciones de integridad de cada edición. La lista de compilaciones publicadas está en [Versiones](../releases.md).

- Compatibles y probados: Paper, Purpur y Folia (`26.1.2` - `26.3`, `main` {{ bpr.main }}).
- Reconocidos pero no probados: Pufferfish, Leaf, Leaves y Gale.
- Spigot estándar arranca con una advertencia de no ser compatible; CraftBukkit estándar es rechazado.
- El software de servidor híbrido (Mohist, Magma, CatServer, Arclight) está fuera de alcance.

## Almacenamiento

El NBT basado en archivos en cada bloque protegido es la principal fuente de verdad. Las
preferencias del jugador y los datos de amigos viven en el contenedor de datos
persistentes del jugador. SQLite almacena el registro de auditoría por bloque y la caché
de jugadores desconectados, y un índice opcional de MySQL/MariaDB replica las ubicaciones
de los bloques y las listas de amigos predeterminados para consultas externas. Las actualizaciones
del plugin nunca sobrescriben los archivos de configuración existentes del
administrador.

## Integraciones

| Plugin | Comportamiento |
|---|---|
| WorldGuard | Evalúa las flags de región y la flag personalizada `allow-blockprot` |
| Towny | Respeta los límites de pueblos y parcelas; limpia los unclaims; bypass opcional en pueblos en ruinas |
| Lands | Respeta los permisos de claim y las opciones de protección de tierras salvajes |
| ClaimChunk | Restringe el bloqueo y el acceso a contenedores a los propietarios del chunk |
| GriefPrevention | Respeta la propiedad del claim |
| Residence | Restringe el bloqueo y la interacción con contenedores a los propietarios de residencias |
| WorldEdit | Bloqueo automático opcional para estructuras recién pegadas |
| PlaceholderAPI | Expone recuentos de bloques y placeholders de amigos por defecto |
| ViaVersion | Detección de la versión de protocolo del cliente |
| Geyser / Floodgate | Resolución de nombres de Bedrock y formularios nativos de Bedrock |

Las integraciones se configuran de forma centralizada en `integrations.yml`, y cada una
tiene un interruptor `enabled`. Se publica una API para desarrolladores a través de
JitPack, con métodos de consulta documentados (`BlockProtAPI`) y cinco eventos
cancelables para otros plugins.

### API de área para otros plugins

Añadida a `BlockProtAPI` en la 1.4.7, para plugins de parcelas y regiones:

| Método | Comportamiento |
|---|---|
| `locksInArea(String world, BoundingBox box)` | Futuro con los bloqueos registrados (`owner`, `location`) en `min <= bloque < max`. Trabaja fuera del hilo principal y no carga chunks, así que un registro puede apuntar a un bloque sin bloqueo |
| `lockedBlocks(UUID owner)` | Posiciones registradas de un jugador en mundos cargados; no carga chunks |
| `countLocks(UUID owner, Predicate<Location> inside)` | Cuántos de esos registros cumplen la condición; no carga chunks |
| `unlock(Block block)` | Quita un bloqueo sin jugador y no lanza ningún evento; usa `unlockBlock(Block, Player)` si los listeners deben enterarse. Llámalo en el hilo de la región del bloque y con el chunk cargado. `false` si no hay bloqueo |
| `moveLock(Block block, UUID from, UUID to)` | Igual que `transferLock`, devolviendo `true` o `false`. El dueño anterior queda como amigo; carga el chunk, no lanza eventos e ignora el límite del nuevo dueño |
| `openLockDialog(Player player, Block block)` | Abre el menú de bloqueo desde cualquier lugar; `false` si el bloque no es bloqueable o el jugador no puede abrirlo |

### Integración en el ecosistema (Zelly's Nexus, Zelly's Guard)

Cuando se ejecuta junto a [Zelly's Nexus](../nexus/index.md) y [Zelly's Guard](../guard/index.md):

- **Rol:** BlockProt Reloaded gestiona el bloqueo individual de bloques, contenedores, mesas de trabajo y entidades, mientras Zelly's Guard cubre claims de terreno, regiones, piedras de protección, tumbas y reglas de mundos, y Zelly's Nexus aporta autenticación, chat, utilidades y hubs de jugador.
- **Orden de carga:** `BlockProtReloaded` carga antes que `ZellysNexus`, y ambos cargan antes que `ZellysGuard` (`load: BEFORE` en `paper-plugin.yml`).
- **Puente de menús (`use_menus: true`):** Tener `use_menus: true` en el `config.yml` de BlockProt Reloaded es necesario para que `/zg blockprot` y el botón `BlockProt` en `K` -> Protección del mod abran `/bp user` o `/bp admin`.
- **Cascada recomendada:** Ejecutar `/zn recommended [all|config|modules|<module>] [force] [exclude <plugin> ...]` aplica la cascada a los plugins del ecosistema instalados (`guard`, `bpr`) y ejecuta `/bp recommended` (que activa `use_menus: true`). El parámetro `exclude` existe solo en `/zn recommended`; `/zg recommended` aplica la cascada sin `exclude` y lo rechaza.

## Licencia

Con licencia GNU General Public License v3.0, basada en BlockProt de spnda, con los
avisos de copyright originales conservados según lo exige la GPL v3.

## Referencia

- [Comandos y permisos](commands.md)
- [Configuración](configuration.md)
