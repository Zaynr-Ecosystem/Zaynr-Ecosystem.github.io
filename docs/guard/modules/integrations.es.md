---
title: Integrations (Integraciones)
zp_module: integrations
zp_plugin: guard
zp_group: "Administración y herramientas"
zp_enabled: "true"
zp_file: modules/admin/integrations/config.yml
zp_where: "/zg config integrations"
---

# Integrations (Integraciones)

## Qué hace

<div class="zp-quick" markdown="1">

Mira qué plugins compañeros encontró Guard y recibe un aviso cuando los menús de Block Protection no están activos.

Detecta plugins hermanos (`BlockProtReloaded`, `ZellysNexus`, `Floodgate`, `PlaceholderAPI`, `LuckPerms`), advierte al iniciar si `use_menus` está en `false` en BPR y muestra el resumen de integraciones.

</div>

## Permisos

`zguard.admin.t1` (or `zguard.admin` when `admin_tiers.enabled: false`)

## Comandos

`/zg integrations`

## Menús y diálogos

Diálogo Paper de estado para jugadores; imprime la lista de plugins en consola.

## Opciones

Todas las opciones se cambian en el juego con `/zg config integrations` (diálogo de configuración del módulo) o editando `modules/admin/integrations/config.yml` y ejecutando `/zg reload`. `/zg config search <texto>` encuentra una opción por nombre.

| Clave | Tipo | Por defecto | Descripción |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del modulo de integraciones; requiere reinicio del servidor |

## Dónde se guardan los datos

`modules/admin/integrations/config.yml`

## Límites y verificación

Inicia con `enabled: false` en `modules/admin/integrations/config.yml`, aunque `BlockProtLink` y `NexusLink` siguen operando los enlaces centrales al detectarse.

## Ver también

- Grupo: **Administración y herramientas** ([logging](logging.md), [updater](updater.md), [debug](debug.md), [database](database.md))
- [Referencia de configuración](../../reference/guard.md)
