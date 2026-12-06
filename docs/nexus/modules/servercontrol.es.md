---
title: ServerControl (Control del Servidor)
zp_module: servercontrol
zp_plugin: nexus
zp_group: "Administración y herramientas"
zp_enabled: "true"
zp_file: modules/admin/servercontrol/config.yml
zp_where: "/zn config servercontrol"
---

# ServerControl (Control del Servidor)

## Qué hace

<div class="zp-quick" markdown="1">

Apaga o reinicia el servidor con cuenta atrás, anuncios y un mensaje de expulsión propio.

Apagado y reinicio ordenado del servidor con cuenta regresiva, difusión en múltiples canales (chat, título, barra de acción y bossbar), mensaje de expulsión personalizado y script de reinicio.

</div>

## Permisos

`zn.admin.owner` / `zn.servercontrol.admin` (operators)

## Comandos

`/zn servercontrol [menu|stop [seconds] [reason]|restart [seconds] [reason]|cancel|status]`

## Menús y diálogos

Panel de control del servidor en Paper Dialog (`/zn servercontrol`).

<figure class="zp-shot" markdown="1">

![Diálogo de control del servidor](../../assets/images/shots/es/servercontrol.png)

<figcaption>Diálogo de control del servidor</figcaption>

</figure>

## Opciones

Todas las opciones se cambian en el juego con `/zn config servercontrol` (diálogo de configuración del módulo) o editando `modules/admin/servercontrol/config.yml` y ejecutando `/zn reload`. `/zn config search <texto>` encuentra una opción por nombre.

| Clave | Tipo | Por defecto | Descripción |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del módulo; se aplica al momento |
| `default-delay-seconds` | `integer` | `30` | Tiempo de cuenta regresiva por defecto antes de detener o reiniciar |
| `broadcast.chat` | `boolean` | `true` | Transmite los avisos de cuenta regresiva al chat público |
| `broadcast.title` | `boolean` | `true` | Muestra alertas de título y subtítulo en pantalla |
| `broadcast.actionbar` | `boolean` | `true` | Envía alertas en la barra de acción |
| `broadcast.bossbar` | `boolean` | `true` | Renderiza el progreso de cuenta regresiva en una barra de jefe |
| `broadcast.bossbar-color` | `string` | `red` | Color de la barra de jefe: pink, blue, red, green, yellow, purple o white |
| `restart_eta_seconds` | `integer` | `60` | Segundos que se muestran como `<eta>` en la pantalla de reinicio |
| `restart-script` | `string` | `""` | Script que se lanza cuando el servidor se apaga con `/zn servercontrol restart` (vacío = `start.bat` en Windows, `start.sh` en el resto; si falta, el script de `spigot.yml`; si no hay ninguno, el servidor solo se detiene) |

## Dónde se guardan los datos

`modules/admin/servercontrol/config.yml`

## Límites y verificación

Inicia desactivado (`enabled: false`). Si no existe `restart-script` (`start.sh`), `/zn servercontrol restart` realiza un apagado limpio.

## Ver también

- Grupo: **Administración y herramientas** ([inventory](inventory.md), [integrations](integrations.md), [updater](updater.md), [debug](debug.md))
- [Referencia de configuración](../../reference/nexus.md)
