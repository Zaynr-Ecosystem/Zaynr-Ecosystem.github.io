# Primera configuración

Esta página es para quien acaba de poner los jars en un servidor. Lleva unos diez minutos.
Los jugadores no necesitan leer nada de aquí.

## Qué hace cada plugin

| Plugin | En corto |
|---|---|
| **Zelly's Nexus** (`/zn`) | Servicios del día a día: login, casas, warps, peticiones de teletransporte, clanes, chat, economía, lista de jugadores, baneos y cárcel, herramientas de inventario, editor de ítems. |
| **Zelly's Guard** (`/zg`) | Protección: claims, regiones, piedras de protección, registro de bloques, reglas de PvP, tumbas, anti-xray. |
| **BlockProt Reloaded** | Cerraduras para cofres, puertas y otros bloques. Guard habla con él si ambos están instalados. |

Funcionan solos, pero comparten menús y ajustes cuando van juntos.
Nexus y Guard necesitan Java 25 y Paper (o Purpur, Folia) 26.x.

## Dónde está cada cosa

Cada plugin guarda todo en su propia carpeta dentro de `plugins/`:

```
plugins/
  ZellysNexus/
    config.yml              ajustes globales: idioma, tema, guía, actualizador
    modules/<grupo>/<módulo>/       una carpeta por módulo
      config.yml            ajustes del módulo, empezando por enabled: true/false
      (archivos de datos)   casas, warps, baneos, etc., junto a su config
  ZellysGuard/
    config.yml
    modules/<grupo>/<módulo>/       misma estructura; worlds tiene los perfiles por mundo
  BlockProtReloaded/
    config.yml
```

Edita los archivos solo si entiendes la clave; cada clave lleva comentario y todas están también
en el editor del juego (`/zn config`, `/zg config`). Las listas completas están en
[Configuración de Nexus](nexus/configuration.md) y [Configuración de Guard](guard/configuration.md).
Los interruptores de módulo necesitan reinicio; casi todo lo demás se aplica con `/zn reload` o `/zg reload`.

## La configuración recomendada

En una instalación nueva todos los módulos ya están activos. La configuración recomendada queda para
servidores que apagaron módulos y fija valores globales razonables:

- `/zn recommended` (igual que `/zn recommended modules`) activa auth, antibot, ban, inventory,
  clans, itemedit, toolkit, homes, warps e integrations. **No** toca los demás módulos; activa o
  desactiva uno solo con su interruptor en `/zn config`.
- `/zn recommended config` pone `bedrock_forms` y `setup_notice` en `true`, y
  `admin_tiers.enabled` y `apply_recommended_on_start` en `false`.
- `/zn recommended all` hace las dos cosas y además aplica los valores de Guard y de BlockProt
  Reloaded si están instalados. `/zg recommended all` hace lo mismo para Guard.
- Ejecutarlo dos veces no hace nada salvo que añadas `force`. `undo` devuelve los valores anteriores.

Nada se aplica solo. El aviso de la consola solo te dice que está pendiente.

## La guía de primer inicio

Todos los módulos están activos por defecto en una instalación nueva, así que no hay nada que activar.
La guía de primer inicio se muestra una sola vez: en la consola en el primer arranque y en el chat a
cada admin la primera vez que entra. Apunta a `/zn modules`, la lista de todos los módulos por grupo con
su estado y un propósito en una línea. Activar o apagar módulos, recargar o reiniciar nunca la vuelve a
mostrar. Un admin que aún no ha mirado recibe una breve línea de recordatorio cada `setup_reminder_days`
días (por defecto 7, `0` = nunca). La guía termina cuando un admin abre `/zn modules` o usa Activar todo.

**Activar todo** (en el editor de configuración y en la pantalla de Módulos) activa cada módulo apagado.
Pide una confirmación solo cuando auth está apagado, porque auth cambia cómo entran los jugadores: todos
deben registrarse e iniciar sesión. El admin que pulsó sigue con la sesión iniciada si tiene cuenta. El
resultado siempre se escribe en el chat.

## Grupos de módulos

Nexus muestra sus módulos en un único orden fijo en todas partes: la lista de arranque de la consola,
`/zn modules`, el editor de configuración y las carpetas de `modules/` y `data/`. Los grupos son Cuentas y
seguridad (auth, antibot, ban, jail), Comunidad y chat (chat, join, clans, tab, motd), Viajes y economía
(homes, warps, toolkit, economy, trades) y Objetos y kits (kits, itemedit) y Administración y herramientas (inventory,
servercontrol, integrations, updater, debug). Guard usa la misma idea con sus propios grupos.

Cuando el servidor termina de cargar, la consola imprime un solo bloque ordenado de Zaynr Ecosystem: el logo y las versiones de Nexus, las integraciones encontradas, los módulos de Nexus, Guard y BlockProt Reloaded cada uno bajo su propio encabezado, una sola lista de conexiones salientes para todos los plugins de Zaynr y después esta guía de primer arranque. Con solo Guard o solo BlockProt Reloaded instalado, el bloque es el de ese plugin. En el mismo momento cada plugin escribe `[reflection-check] OK ...`; una línea con `FAILED` nombra la clase del servidor o de otro plugin que no encontró.

## Primeros pasos, en orden

1. Arranca el servidor una vez con los jars en `plugins/`, y páralo o déjalo encendido.
2. Lee la Guía de primer inicio en la consola. Enlaza a esta página.
3. Pon `language` en `plugins/ZellysNexus/config.yml` (`en` o `es`). Guard tiene su propio `language_file`.
4. Ejecuta `/zn recommended all` (y `/zg recommended all` si no usaste `all` desde Nexus).
5. Reinicia el servidor para que los interruptores de módulo surtan efecto.
6. Activa además los módulos que quieras (economy, jail, motd...) en `/zn config`.
7. Entra, ejecuta `/zn menu` y `/zg user`, y comprueba que están los botones esperados.
8. Elige cómo se entrega la guía del jugador (abajo) y da permisos a tus grupos.
9. Ejecuta `/zn debug all` una vez. No debe haber fallos.

## Permisos

Los operadores reciben los nodos de administración por defecto. Los jugadores reciben los básicos
(`zguard.user`, `zn.guide`). Los nodos de cada módulo, como `zn.homes.use`, están en la página del módulo.

Los importantes:

| Nodo | Qué permite |
|---|---|
| `zn.admin` | Menú de administración de Nexus, editor de config, recarga. |
| `zn.admin.t1` a `zn.admin.owner` | Niveles de admin; solo se usan con `admin_tiers.enabled: true`. |
| `zguard.admin` | Menú y comandos de administración de Guard. |
| `zguard.bypass` | Ignorar la protección de claims y regiones. |
| `zn.guide` | Leer la guía del jugador (por defecto: todos). |

Ejemplos con LuckPerms (en la consola):

```
lp group default permission set zn.homes.use true
lp group default permission set zn.warps.use true
lp group default permission set zn.economy.pay true
lp group moderator permission set zn.admin.t1 true
lp group admin permission set zn.admin true
lp group admin permission set zguard.admin true
lp user UnNombre permission set zn.guide false
```

Si a un jugador le falta un botón o un comando, mira primero el permiso: los menús solo muestran
lo que el jugador puede usar.

## Avisar a los jugadores

- Diles que usen `/zn menu` para Nexus y `/zg user` para Guard. Son menús normales.
- Activa la [guía del jugador en el juego](nexus/guide.md): `guide.mode` en `config.yml` elige
  páginas de chat, un diálogo o un libro, y `guide.offer_on_first_join: true` se la ofrece a los nuevos.
- `/zn help` y `/zg help` muestran solo lo que el jugador puede usar.
- Los jugadores de Bedrock (con Floodgate) ven formularios en vez de diálogos; no hay nada que configurar.
