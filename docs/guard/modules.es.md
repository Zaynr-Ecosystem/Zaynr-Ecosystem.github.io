# Módulos

Zelly's Guard es modular: cada función es un módulo que se activa o desactiva por separado. Una instalación nueva escribe un `config.yml` por módulo en el primer arranque.

- **Dónde viven los ajustes.** Los ajustes globales están en `config.yml`; cada módulo tiene `modules/<grupo>/<módulo>/config.yml` en la carpeta de datos del plugin. Los archivos de datos de un solo módulo están en `data/<grupo>/<módulo>/`.
- **Los interruptores se aplican al momento.** Cambia `enabled` en `/zg config`; si editas un archivo a mano, ejecuta `/zg reload`. Algunos interruptores de módulo piden reinicio, el editor lo indica.
- **Ver qué está activo.** `/zg modules` lista cada módulo, su grupo y su estado; la lista de arranque en consola muestra los mismos grupos en el mismo orden.

## Módulos por grupo

<!-- zp-groups:start -->

### Terreno y protección

Carpeta: `modules/land/` (configuración), `data/land/` (datos).

| Módulo | Qué hace |
|---|---|
| [`regions`](modules/regions.md) | Define áreas con sus propias reglas (construir, interactuar, PvP, bloqueo) y prioridades entre áreas superpuestas. |
| [`claims`](modules/claims.md) | Permite que los jugadores reclamen y protejan terreno con una pala dorada o comandos, y lo compartan con jugadores de confianza. |
| [`stones`](modules/stones.md) | Permite que los jugadores protejan un área con solo colocar una piedra especial, con un límite por jugador. |
| [`graves`](modules/graves.md) | Guarda los objetos de un jugador muerto en una tumba que puede recuperar, con una brújula opcional que la señala. |

### Combate y PvP

Carpeta: `modules/combat-pvp/` (configuración), `data/combat-pvp/` (datos).

| Módulo | Qué hace |
|---|---|
| [`combat`](modules/combat.md) | Evita que los jugadores escapen de una pelea: márcalos en PvP, muestra un temporizador y castiga desconectarse en combate. |
| [`pvp`](modules/pvp.md) | Permite que cada jugador active o desactive su propia protección PvP, con enfriamiento entre cambios. |

### Mundo y seguridad

Carpeta: `modules/world/` (configuración), `data/world/` (datos).

| Módulo | Qué hace |
|---|---|
| [`worlds`](modules/worlds.md) | Define las reglas de cada mundo: dificultad, PvP, conservar inventario, reaparición, borde y límites. |
| [`antixray`](modules/antixray.md) | Detecta jugadores que minan minerales con una rapidez sospechosa y avisa a tu staff. |
| [`blacklist`](modules/blacklist.md) | Prohíbe bloques y objetos concretos para que los jugadores sin el permiso de excepción no puedan colocarlos ni usarlos. |

### Administración y herramientas

Carpeta: `modules/admin/` (configuración), `data/admin/` (datos).

| Módulo | Qué hace |
|---|---|
| [`logging`](modules/logging.md) | Registra quién hizo qué en el mundo, consúltalo y deshaz los daños. |
| [`integrations`](modules/integrations.md) | Mira qué plugins compañeros encontró Guard y recibe un aviso cuando los menús de Block Protection no están activos. |
| [`updater`](modules/updater.md) | Entérate de cuándo sale una versión nueva de Guard; solo te avisa y nunca descarga nada. |
| [`debug`](modules/debug.md) | Comprueba que Guard funciona: ejecuta sus comprobaciones de salud incluidas. |
| [`database`](modules/database.md) | Elige dónde guarda Guard sus datos: el archivo SQLite incluido o un servidor MySQL/MariaDB externo. |

<!-- zp-groups:end -->
