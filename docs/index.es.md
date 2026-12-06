---
title: Zaynr-Ecosystem
hide:
  - navigation
  - toc
---

# Zaynr-Ecosystem { .zp-sr }

<div class="zp-banner" markdown="1">

![Zaynr Ecosystem](assets/images/ecosystem/banner.png)

<p class="zp-lead">Dos plugins de Paper y un plugin de bloqueo de contenedores. Se usan juntos o por separado.</p>

</div>

## Propósito y filosofía

Un plugin en lugar de muchos. Un servidor suele apilar una docena de plugins sueltos para el acceso, los hogares, las parcelas, los bloqueos y el chat, cada uno con sus comandos, archivos y menús. Zaynr Ecosystem cambia esa pila por unos pocos plugins que trabajan igual:

- **Modular.** Cada función es un módulo que activas o apagas por separado, con su propio archivo de ajustes.
- **Una sola ruta de comandos.** `/zn`, `/zg` y `/bp` lo reúnen todo, así vanilla y los demás plugins conservan sus comandos.
- **Diálogos modernos.** Diálogos nativos de Paper en Java y formularios de Floodgate en Bedrock, nunca menús de casillas de cofre.
- **Hecho para el Paper actual.** Java 25, Paper, Purpur y Folia 26.x.
- **Traducido.** Inglés y español incluidos, cada texto editable.

<div class="zp-cards" markdown="1">

<div class="zp-card zp-nexus" markdown="1">

![](assets/images/nexus/icon.png)

## Zelly's Nexus

Servicios diarios del servidor bajo `/zn`: acceso, hogares, warps, clanes, chat, sanciones, lista de jugadores y más. Los menús son diálogos nativos en Java y formularios de Floodgate en Bedrock.

[Documentación de Nexus](nexus/index.md)

</div>

<div class="zp-card zp-guard" markdown="1">

![](assets/images/guard/icon.png)

## Zelly's Guard

Protección bajo `/zg`: parcelas, regiones, piedras de protección, registro de bloques con reversión, tumbas, reglas de PvP y perfiles por mundo.

[Documentación de Guard](guard/index.md)

</div>

<div class="zp-card zp-bpr" markdown="1">

![](assets/images/bpr/icon.png)

## BlockProt Reloaded

Bloqueos para cofres, puertas, estaciones de trabajo y vehículos. Un fork GPL-3.0 de BlockProt, público en GitHub.

[Documentación de BlockProt Reloaded](blockprot/index.md)

</div>

</div>

## Míralo

Diálogos de Guard, como los ven los jugadores en el juego.

<div class="zp-gallery" markdown="1">

<figure class="zp-shot" markdown="1">

![Diálogo principal de Guard con las secciones](assets/images/shots/es/g-hub.png)

<figcaption>Diálogo principal de Guard con las secciones</figcaption>

</figure>

<figure class="zp-shot" markdown="1">

![Diálogo de ajustes de parcela en dos columnas](assets/images/shots/es/g-claim-settings.png)

<figcaption>Diálogo de ajustes de parcela en dos columnas</figcaption>

</figure>

<figure class="zp-shot" markdown="1">

![Diálogo de ajustes de combate y PvP](assets/images/shots/es/g-combat.png)

<figcaption>Diálogo de ajustes de combate y PvP</figcaption>

</figure>

</div>

## Jugadores y administradores

<div class="zp-paths" markdown="1">

<div class="zp-path" markdown="1">

### Soy jugador

Aprende los comandos y menús que puedes usar.

[Nexus para jugadores](nexus/players.md) · [Guard para jugadores](guard/players.md)

</div>

<div class="zp-path" markdown="1">

### Soy administrador

Instala, activa módulos y cambia cada opción.

[Primera configuración](ftc.md) · [Nexus para admins](nexus/admins.md) · [Guard para admins](guard/admins.md)

</div>

</div>

## Módulos por grupo

Los grupos siguen el mismo orden que la consola, el chat y los menús del juego.

### Zelly's Nexus

<div class="zp-groups zp-nexus" markdown="1">

<div class="zp-group" markdown="1">

**Cuentas y seguridad**

- [auth](nexus/modules/auth.md)
- [antibot](nexus/modules/antibot.md)
- [ban](nexus/modules/ban.md)
- [jail](nexus/modules/jail.md)

</div>

<div class="zp-group" markdown="1">

**Comunidad y chat**

- [chat](nexus/modules/chat.md)
- [join](nexus/modules/join.md)
- [clans](nexus/modules/clans.md)
- [tab](nexus/modules/tab.md)
- [motd](nexus/modules/motd.md)

</div>

<div class="zp-group" markdown="1">

**Viajes y economía**

- [homes](nexus/modules/homes.md)
- [warps](nexus/modules/warps.md)
- [toolkit](nexus/modules/toolkit.md)
- [economy](nexus/modules/economy.md)
- [trades](nexus/modules/trades.md)

</div>

<div class="zp-group" markdown="1">

**Objetos y kits**

- [kits](nexus/modules/kits.md)
- [itemedit](nexus/modules/itemedit.md)

</div>

<div class="zp-group" markdown="1">

**Administración y herramientas**

- [inventory](nexus/modules/inventory.md)
- [servercontrol](nexus/modules/servercontrol.md)
- [integrations](nexus/modules/integrations.md)
- [updater](nexus/modules/updater.md)
- [debug](nexus/modules/debug.md)

</div>

</div>

### Zelly's Guard

<div class="zp-groups zp-guard" markdown="1">

<div class="zp-group" markdown="1">

**Terreno y protección**

- [regions](guard/modules/regions.md)
- [claims](guard/modules/claims.md)
- [stones](guard/modules/stones.md)
- [graves](guard/modules/graves.md)

</div>

<div class="zp-group" markdown="1">

**Combate y PvP**

- [combat](guard/modules/combat.md)
- [pvp](guard/modules/pvp.md)

</div>

<div class="zp-group" markdown="1">

**Mundo y seguridad**

- [worlds](guard/modules/worlds.md)
- [antixray](guard/modules/antixray.md)
- [blacklist](guard/modules/blacklist.md)

</div>

<div class="zp-group" markdown="1">

**Administración y herramientas**

- [logging](guard/modules/logging.md)
- [integrations](guard/modules/integrations.md)
- [updater](guard/modules/updater.md)
- [debug](guard/modules/debug.md)
- [database](guard/modules/database.md)

</div>

</div>

## Por dónde empezar

<div class="zp-steps" markdown="1">

1. **Instala los jars.** Lee [Primera configuración](ftc.md): dónde viven los archivos, qué hace `recommended` y los primeros pasos en orden.
2. **Aprende los comandos que vas a usar.** Cada plugin tiene una página de Comandos con la sintaxis, el permiso y el comportamiento en consola de cada uno.
3. **Cambia los ajustes.** Cada plugin tiene una página de Configuración y una [referencia de configuración](reference/nexus.md) con cada clave y su valor por defecto.
4. **Combínalos.** [Integraciones](integrations.md) explica qué cambia cuando hay dos o tres plugins instalados a la vez.

</div>

## Requisitos

| Elemento | Necesita |
|---|---|
| Servidor | Paper, Purpur o Folia 26.x |
| Java | 25 (BlockProt Reloaded: 21 o superior, 25 para 26.x) |
| Código | Guard y Nexus son privados mientras están en desarrollo; BlockProt Reloaded y este sitio son públicos |

Cada plugin funciona por sí solo. Las versiones y notas de descarga están en [Versiones](releases.md).

## Aviso legal

[Licencias y créditos](licences.md): licencias, componentes de terceros, y créditos.

Este no es un producto oficial de Minecraft. No está aprobado por Mojang ni por Microsoft ni asociado con ellos.
