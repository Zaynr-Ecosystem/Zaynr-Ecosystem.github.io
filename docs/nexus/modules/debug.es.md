---
title: Debug (Diagnósticos)
zp_module: debug
zp_plugin: nexus
zp_group: "Administración y herramientas"
zp_enabled: "true"
zp_file: modules/admin/debug/config.yml
zp_where: "/zn config debug"
---

# Debug (Diagnósticos)

## Qué hace

<div class="zp-quick" markdown="1">

Comprueba que el plugin funciona: ejecuta los diagnósticos incluidos y lee los informes con fecha.

Suite de autodiagnóstico desactivada por defecto que ejecuta comprobaciones en 16 áreas del plugin y guarda informes con fecha en `debug/`.

</div>

## Permisos

`zn.debug` (operators)

## Comandos

`/zn debug [area|menu]`

## Menús y diálogos

Selector interactivo en Paper Dialog (`/zn debug menu`) para jugadores; en consola se ejecutan pruebas sin interfaz.

<figure class="zp-shot" markdown="1">

![Diálogo de diagnósticos](../../assets/images/shots/es/debug.png)

<figcaption>Diálogo de diagnósticos</figcaption>

</figure>

## Opciones

Todas las opciones se cambian en el juego con `/zn config debug` (diálogo de configuración del módulo) o editando `modules/admin/debug/config.yml` y ejecutando `/zn reload`. `/zn config search <texto>` encuentra una opción por nombre.

| Clave | Tipo | Por defecto | Descripción |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del módulo; se aplica al momento |

## Dónde se guardan los datos

`modules/admin/debug/config.yml`, `logs/debug/debug-<date>.log`

## Límites y verificación

Inicia desactivado (`enabled: false`). Actívalo en `modules/admin/debug/config.yml` y reinicia antes de ejecutar diagnósticos en servidor.

## Ver también

- Grupo: **Administración y herramientas** ([inventory](inventory.md), [servercontrol](servercontrol.md), [integrations](integrations.md), [updater](updater.md))
- [Referencia de configuración](../../reference/nexus.md)
