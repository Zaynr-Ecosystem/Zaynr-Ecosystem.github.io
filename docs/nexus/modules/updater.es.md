---
title: Updater (Actualizaciones)
zp_module: updater
zp_plugin: nexus
zp_group: "Administración y herramientas"
zp_enabled: "true"
zp_file: modules/admin/updater/config.yml
zp_where: "/zn config updater"
---

# Updater (Actualizaciones)

## Qué hace

<div class="zp-quick" markdown="1">

Averigua si existe una versión más nueva del plugin, al arrancar o cuando lo pidas.

Comprueba de forma asíncrona etiquetas nuevas en el repositorio de GitHub al arrancar (`check-on-boot`) o bajo demanda.

</div>

## Permisos

`zn.admin` (operators)

## Comandos

`/zn updater [check|menu]`

## Menús y diálogos

Resultado en consola/chat y conmutador en el editor de configuración del hub de administración.

<figure class="zp-shot" markdown="1">

![Diálogo de actualizaciones con la comprobación](../../assets/images/shots/es/updater.png)

<figcaption>Diálogo de actualizaciones con la comprobación</figcaption>

</figure>

## Opciones

Todas las opciones se cambian en el juego con `/zn config updater` (diálogo de configuración del módulo) o editando `modules/admin/updater/config.yml` y ejecutando `/zn reload`. `/zn config search <texto>` encuentra una opción por nombre.

| Clave | Tipo | Por defecto | Descripción |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del módulo; se aplica al momento; la comprobación la controla `check-on-boot` |
| `check-on-boot` | `boolean` | `true` | Comprueba etiquetas nuevas en GitHub al arrancar cuando el módulo está activado |
| `repository` | `string` | `Zaynr-Ecosystem/Zelly-s-Nexus` | Repositorio de GitHub donde se buscan las versiones publicadas |

## Dónde se guardan los datos

`modules/admin/updater/config.yml`

## Límites y verificación

Inicia desactivado (`enabled: false`). Dado que el repositorio de Zelly's Nexus es privado durante el desarrollo, la consulta remota depende de la visibilidad del repositorio y acceso de red.

## Ver también

- Grupo: **Administración y herramientas** ([inventory](inventory.md), [servercontrol](servercontrol.md), [integrations](integrations.md), [debug](debug.md))
- [Referencia de configuración](../../reference/nexus.md)
