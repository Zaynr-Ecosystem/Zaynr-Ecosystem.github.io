---
title: Debug (Diagnósticos)
zp_module: debug
zp_plugin: guard
zp_group: "Administración y herramientas"
zp_enabled: "true"
zp_file: modules/admin/debug/config.yml
zp_where: "/zg config debug"
---

# Debug (Diagnósticos)

## Qué hace

<div class="zp-quick" markdown="1">

Comprueba que Guard funciona: ejecuta sus comprobaciones de salud incluidas.

Suite de autodiagnósticos desactivada por defecto que comprueba núcleo y subsistemas de Guard.

</div>

## Permisos

`zguard.admin.t3` (or `zguard.admin` when `admin_tiers.enabled: false`)

## Comandos

`/zg debug [run] [group]`

## Menús y diálogos

Ejecución interactiva por `/zg debug` o sin interfaz desde consola.

## Opciones

Todas las opciones se cambian en el juego con `/zg config debug` (diálogo de configuración del módulo) o editando `modules/admin/debug/config.yml` y ejecutando `/zg reload`. `/zg config search <texto>` encuentra una opción por nombre.

| Clave | Tipo | Por defecto | Descripción |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del modulo de diagnosticos; requiere reinicio del servidor |

## Dónde se guardan los datos

`modules/admin/debug/config.yml`

## Límites y verificación

Inicia desactivado (`enabled: false`); actívalo en `modules/admin/debug/config.yml` y reinicia. Las pruebas smoke automatizadas ejecutan `zg debug run` e interpretan el resumen de diagnósticos de forma independiente de `language_file` (`en`, `es` o traducciones personalizadas).

## Ver también

- Grupo: **Administración y herramientas** ([logging](logging.md), [integrations](integrations.md), [updater](updater.md), [database](database.md))
- [Referencia de configuración](../../reference/guard.md)
