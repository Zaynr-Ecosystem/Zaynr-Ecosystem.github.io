# Integraciones del ecosistema

Zaynr-Ecosystem conecta **BlockProt Reloaded**, **Zelly's Nexus**, **Zelly's Guard** y un mod de cliente opcional, manteniendo una degradación segura cuando falta alguno de los componentes.

## Pila de plugins y orden de carga

Declarado en `paper-plugin.yml`:

1. **`BlockProtReloaded`** carga **antes** que `ZellysNexus` (`load: BEFORE`, `required: false`).
2. **`Floodgate`** (si está instalado) carga **antes** que `ZellysGuard`.
3. **`ZellysNexus`** carga **antes** que `ZellysGuard` (`load: BEFORE`, `required: false`).
4. **`ZellysGuard`** arranca al final y se enlaza con `BlockProtReloaded`, `ZellysNexus` y los ganchos opcionales.

## Puente con BlockProt Reloaded (`use_menus: true`)

- **Requisito de menú directo (`use_menus: true`):** El comando `/zg blockprot [admin]` de Guard y el botón `BlockProt` del panel `K` -> Protección del mod de cliente abren los menús `/bp user` y `/bp admin`, que requieren `use_menus: true` en `plugins/BlockProtReloaded/config.yml`.
- **Aviso al arranque y `/zn recommended`:**
  - Si `use_menus` está en `false`, `IntegrationsModule` de Zelly's Guard registra una advertencia en consola al iniciar: `[ZellysGuard] Los menús de BlockProt están desactivados. Pon use_menus: true en plugins/BlockProtReloaded/config.yml.` (verificado en los registros locales de Paper 26.3).
  - Ejecutar `/zn recommended all` o `/zn recommended modules` (o `/zg recommended`) aplica los ajustes recomendados en cascada y ejecuta `/bp recommended`, activando `use_menus: true`.
  - Solo `/zn recommended` admite `exclude <plugin ...>` (por ejemplo `/zn recommended all exclude bpr`); `/zg recommended` propaga a Nexus y BlockProt Reloaded sin `exclude` y lo rechaza.

## Comportamiento cuando falta un plugin

| Escenario | Comportamiento verificado |
|---|---|
| **Zelly's Guard sin BlockProt Reloaded** | Claims, piedras de protección, regiones, combate, PvP y tumbas funcionan con normalidad. la consola muestra la recomendación si `blockprot_recommendation: true`; `/zg blockprot` indica que BlockProt Reloaded no está disponible. |
| **Zelly's Guard sin Zelly's Nexus** | Guard renderiza sus menús con Paper Dialogs y formularios de Floodgate; no se sincroniza idioma desde Nexus (`nexus.follow_language`), no se registra entrada en `/zn` (`nexus.integrate_command_and_menu`) ni se usa el puente `ui/v1` con el mod de cliente. |
| **Zelly's Nexus sin Zelly's Guard** | Auth, AntiBot, Chat, Clans, Inventory, ItemEdit, Homes, Warps, Ban, Join, Tab y Toolkit funcionan con normalidad; el acceso directo de Guard no se registra en `/zn`. |
| **Sin Floodgate / Geyser** | Los jugadores Java usan Paper Dialogs (o `ui/v1` en el mod de cliente); los formularios Bedrock y `auto-login-bedrock` nunca se activan. |
| **Sin el mod de cliente (Java)** | Los jugadores usan Paper Dialogs nativos y comandos del servidor (`/zn`, `/zg`, `/bp`) con paridad funcional. |

## Candados dentro de parcelas

| Instalado | Qué obtienes |
|---|---|
| Guard y BlockProt Reloaded | Los candados siguen a la parcela, botón Candados en su menú, traspaso con la parcela y bandera `protected-blocks` |
| Guard sin BlockProt Reloaded | Sin botón Candados; `protected-blocks` cubre los materiales y grupos configurados |
| BlockProt Reloaded sin Guard | BlockProt no muestra línea de parcela; sus otras integraciones no cambian |
| Guard con un BlockProt Reloaded antiguo | Solo el enlace de menús y un aviso en consola |

Ajustes de las parcelas: [Claims](guard/modules/claims.md).

## Estado de Multiverse-Core

`ZellysNexus` (`WorldProfileService`) e `IntegrationsDialog` incluyen consulta por reflexión de alias de mundos de `Multiverse-Core` (firmas v2-4 y v5) con pruebas unitarias simuladas (`WorldProfileServiceTest`, `IntegrationsDialogTest`). Como no existe un jar local de `Multiverse-Core` en el entorno de pruebas, la compatibilidad con Multiverse-Core está **implementada en código con pruebas simuladas, sin verificar frente a un jar real de Multiverse-Core**.

## Prerrequisitos de Geyser y Floodgate

Cuando `auto-login-bedrock: true` está activo en `ZellysNexus` (`modules/accounts/auth/config.yml`), verifica estos ajustes de Geyser y Floodgate:

- Configura `auth-type: floodgate` en `config.yml` de Geyser (nunca `offline`).
- Copia exactamente la misma clave `key.pem` de Floodgate en Geyser (y entre proxy y servidores backend).
- En proxies Velocity o BungeeCord, activa `send-floodgate-data: true` en la configuración de Floodgate del proxy para que el backend reciba sesiones verificadas de `FloodgateApi`.
- Mantén un `username-prefix` consistente en Floodgate (por defecto `.`) para evitar colisiones con cuentas Java offline.
