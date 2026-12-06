# Para administradores

Todo lo necesario para instalar, configurar y mantener Zelly's Guard.

- **Léelo antes de necesitarlo:** [Control desde la consola](configuration.md#control-desde-la-consola): activa o desactiva módulos y cambia ajustes cuando nadie puede entrar.
- [Configuración inicial](../ftc.md): instalación, primer arranque y `/zg recommended`.
- [Configuración](configuration.md) y la [referencia de config](../reference/guard.md): cada clave con su valor por defecto. Todas se editan en el juego desde `/zg config`.
- [Comandos](commands.md): sintaxis, permisos, niveles de admin y uso desde consola.
- Módulos: [Regiones](modules/regions.md), [Piedras de protección](modules/stones.md), [Registro](modules/logging.md), [AntiXray](modules/antixray.md), [Lista negra](modules/blacklist.md), [Mundos](modules/worlds.md) y el resto en el menú de la izquierda.
- Hub de admin: `/zg admin` reúne config, registro, antixray, lista negra, idiomas, integraciones, recarga y Acerca de, con los plugins conectados al final.

- Módulos por grupo: `/zg modules` (también en el menú principal y en el hub de admin) lista cada módulo con activado o desactivado en palabras y qué hace. La consola imprime los mismos grupos, en el mismo orden, al arrancar el servidor:

```text
Terreno y protección
  • regions............. cargado en 14ms
  • claims.............. cargado en 4ms
  • stones.............. cargado en 12ms
  • graves.............. cargado en 2ms
Combate y PvP
  • combat.............. cargado en 0ms
  • pvp................. cargado en 0ms
Mundo y seguridad
  • worlds.............. cargado en 0ms
  • antixray............ cargado en 0ms
  • blacklist........... cargado en 0ms
Administración y herramientas
  • logging, integrations, updater, debug, database
14/14 módulos cargados en 39ms (0 desactivados, 0 fallidos)
```

  Un módulo apagado se muestra como `o nombre... desactivado`. Las carpetas de configuración y datos usan los mismos grupos: `modules/<grupo>/<módulo>/`, mira [Configuración](configuration.md#carpeta-de-datos).

Ejemplo: `/zg debug` ejecuta todas las comprobaciones e indica los fallos y qué hacer después.

Jugadores: mirad la [sección de jugadores](players.md).
