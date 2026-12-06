---
title: Economía
zp_module: economy
zp_plugin: nexus
zp_group: "Viajes y economía"
zp_enabled: "true"
zp_file: modules/travel/economy/config.yml
zp_where: "/zn config economy"
---

# Economía

Saldos de jugadores con pagos, mayores saldos, ajustes del staff y proveedor de economía de Vault, para que tiendas y otros plugins que usan Vault lean y cambien saldos.

## Resumen

- **Plugin:** `ZellysNexus`
- **Archivo de configuración:** `modules/travel/economy/config.yml`
- **Estado `enabled` por defecto:** `false` (actívalo en el archivo o con `/zn config`)
- **Comandos:** `/zn economy` (abre el menú), `/zn economy balance [jugador]`, `/zn economy pay <jugador> <cantidad>`, `/zn economy paytoggle [on|off]`, `/zn economy baltop [página]`, `/zn economy eco <give|take|set> <jugador> <cantidad>`, `/zn economy help`. Con `use-menus` activo, también funcionan las formas cortas de la raíz (`/zn pay`, `/zn balance`...).
- **Permisos:** `zn.economy.balance`, `zn.economy.pay`, `zn.economy.baltop` (todos); `zn.economy.balance.others`, `zn.economy.admin` (operadores)
- **Interfaces (Menús / Diálogos / Bedrock Forms):** diálogo de Economía (`/zn economy` o el botón Economía del menú principal): muestra el saldo, un formulario Pagar con desplegable de jugadores conectados y campo de cantidad, y un botón de Mayores saldos.
- **Almacenamiento:** `data/travel/economy/balances.yml` (se escribe primero en un archivo temporal y luego se mueve, así un cierre inesperado nunca deja un archivo a medias)
- **Placeholders:** `%znexus_balance%` (con el nombre de la moneda), `%znexus_balance_raw%` (número sin formato)

## Comportamiento

- Cada jugador recibe una cuenta con `starting-balance` la primera vez que entra con el módulo activo.
- `/zn pay` rechaza cantidades menores que `min-pay`, pagos a uno mismo, pagos mayores que el saldo y pagos que dejarían al receptor por encima de `max-balance` y pagos a jugadores que los desactivaron con `/zn paytoggle` (se guarda como `accepts-pay: false` en `balances.yml`). El receptor recibe aviso si está conectado.
- `/zn eco give` y `take` necesitan una cantidad positiva; `set` acepta cero.
- Las cantidades aceptan punto o coma como separador decimal.
- Con Vault instalado y `vault-provider: true`, Nexus se registra como proveedor de economía de Vault con prioridad normal; no admite bancos.
- La pantalla Integraciones lista los plugins de economía y tiendas que detecta (Vault, EssentialsX, CMI, ShopGUIPlus, ChestShop y similares), para ver qué puede leer o cambiar saldos.
- bStats informa si el módulo está activo mediante el gráfico `economy`.

## Claves de configuración (`modules/travel/economy/config.yml`)

| Clave | Tipo | Defecto | Descripción |
|---|---|---|---|
| `enabled` | `boolean` | `false` | Interruptor del módulo |
| `starting-balance` | `decimal` | `0` | Saldo inicial la primera vez que un jugador entra con el módulo activo |
| `decimal-places` | `integer` | `2` | Decimales que se guardan (0 a 8); los dígitos sobrantes se recortan, nunca se redondean hacia arriba |
| `max-balance` | `decimal` | `1000000000000` | Saldo máximo de una cuenta |
| `min-pay` | `decimal` | `0.01` | Cantidad mínima aceptada por `/zn pay` |
| `baltop-size` | `integer` | `10` | Entradas por página de `/zn baltop` (1 a 100) |
| `vault-provider` | `boolean` | `false` | Registra Nexus como proveedor de economía de Vault cuando Vault está instalado |
| `symbol` | `string` | vacío | Símbolo corto del marcador `{symbol}` de `format` (por ejemplo `$`) |
| `format` | `string` | `{amount} {currency}` | Cómo se escribe una cantidad. Marcadores: `{amount}`, `{symbol}`, `{currency}` |
| `currency.singular.<lang>` | `string` | `en: Coin`, `es: Moneda` | Nombre de la moneda para exactamente 1, por código de idioma |
| `currency.plural.<lang>` | `string` | `en: Coins`, `es: Monedas` | Nombre de la moneda para cualquier otra cantidad |
