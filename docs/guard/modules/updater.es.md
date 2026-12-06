---
title: Updater (Actualizaciones)
zp_module: updater
zp_plugin: guard
zp_group: "Administración y herramientas"
zp_enabled: "true"
zp_file: modules/admin/updater/config.yml
zp_where: "/zg config updater"
---

# Updater (Actualizaciones)

## Qué hace

<div class="zp-quick" markdown="1">

Entérate de cuándo sale una versión nueva de Guard; solo te avisa y nunca descarga nada.

Compara la versión instalada con las etiquetas de versión de GitHub, poco después de arrancar y cada `check_interval_hours` horas, y avisa a la consola y a los administradores al entrar. Nunca descarga nada.

</div>

## Permisos

`zguard.admin` (operators)

## Comandos

`/zg config updater`

## Menús y diálogos

Editor de ajustes (`/zg config updater`).

## Opciones

Todas las opciones se cambian en el juego con `/zg config updater` (diálogo de configuración del módulo) o editando `modules/admin/updater/config.yml` y ejecutando `/zg reload`. `/zg config search <texto>` encuentra una opción por nombre.

| Clave | Tipo | Por defecto | Descripción |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del comprobador de actualizaciones; requiere reinicio del servidor |
| `check_on_start` | `boolean` | `true` | Busca una versión nueva poco después de arrancar el servidor |
| `check_interval_hours` | `integer` | `24` | Horas entre comprobaciones posteriores; 0 solo comprueba al arrancar |
| `repository` | `string` | `Zaynr-Ecosystem/Zelly-s-Guard` | Repositorio de GitHub (dueño/nombre) cuyas etiquetas de versión se comparan |
| `notify_admins` | `boolean` | `true` | Avisa al entrar a quien tenga zguard.admin si hay una versión nueva |

## Dónde se guardan los datos

`modules/admin/updater/config.yml`

## Límites y verificación

Empieza desactivado (`enabled: false`); cambiarlo requiere un reinicio completo del servidor. Necesita acceso a Internet y un repositorio legible públicamente; si no, la consola indica que la comprobación no se pudo hacer.

## Ver también

- Grupo: **Administración y herramientas** ([logging](logging.md), [integrations](integrations.md), [debug](debug.md), [database](database.md))
- [Referencia de configuración](../../reference/guard.md)
