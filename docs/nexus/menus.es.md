# Menús y diálogos

Cada función de Zelly's Nexus es un comando `/zn` con argumentos, autocompletado y permiso.
Los menús son atajos opcionales sobre esos comandos: un botón ejecuta el mismo comando que
podrías escribir, con la misma comprobación de permiso, así que nada existe solo en un menú.

## Jugadores

`/zn players` (o el botón **Jugadores** del menú de usuario y del panel de administración) lista a los demás jugadores conectados que puedes ver. Al pulsar uno aparecen solo las acciones para las que tienes permiso; `/zn players <nombre>` abre ese menú directamente. Cada botón ejecuta el comando que muestra al pasar el cursor.

| Botón | Comando | Permiso |
|---|---|---|
| Enviar mensaje | `/zn toolkit msg <jugador> <texto>` | `zn.player.msg` |
| Pedir teletransporte | `/zn toolkit tpa <jugador>` | `zn.teleport.tpa` |
| Información | `/zn toolkit whois <jugador>` (staff) o `/zn toolkit seen <jugador>` | `zn.moderation.whois` / `zn.player.seen` |
| Invitar al clan | `/zn clans invite <jugador>` | líder de un clan; el otro no tiene clan |
| Ir hasta el jugador | `/zn toolkit tp <jugador>` | `zn.teleport.tp` |
| Ver inventario | `/zn inventory see <jugador>` | `zn.inventory.see` |
| Silenciar / Quitar silencio | `/zn toolkit mute <jugador>` / `unmute` | `zn.moderation.mute` |
| Expulsar | `/zn toolkit kick <jugador> [motivo]` | `zn.moderation.kick` |
| Banear | `/zn ban <jugador> [duración] [motivo]` | `zn.moderation.ban` |

Expulsar y Banear van al final, en color de peligro, y piden confirmación.

## Cómo llega un menú a cada jugador

| Jugador | Lo que ve |
| --- | --- |
| Java Edition | Un diálogo nativo de Paper. |
| Bedrock Edition (con Geyser y Floodgate) | Un formulario de Floodgate con los mismos botones y campos: una lista de botones para los menús, un formulario con listas, deslizadores, interruptores y campos de texto, y una pantalla de sí o no para las confirmaciones. |
| Java con un mod de cliente opcional | El diálogo de Paper. |

Si no se puede mostrar un menú (diálogos desactivados en `config.yml`, o ningún renderizador
para ese cliente), el jugador recibe un aviso traducido que le indica qué comando `/zn` usar.

Si el propio servidor no tiene la API de diálogos (una versión antigua de Paper), el aviso dice
cómo arreglarlo: actualizar Paper a la última versión, o poner `use-menus: false` en
`config.yml` y usar los comandos `/zn`. `/zn about` muestra si el servidor tiene menús de
diálogo disponibles.

Cada botón solo aparece si tienes el permiso del comando que ejecuta, y las acciones
destructivas (vaciar un inventario, salir de un clan, borrar el lore) siempre piden
confirmación antes.

El menú principal y las pantallas Teletransporte, Hogares, Warps y Clanes empiezan con una línea
de ruta (por ejemplo `Inicio > Teletransporte > Gestor de hogares`) y un icono con una
descripción corta; todas menos el menú principal terminan con un botón Inicio que vuelve al
menú principal junto al botón Volver.

Cada menú de módulo empieza con una línea de ubicación (por ejemplo `Inicio > Tab`) y el
icono del módulo, y termina con un botón Inicio que vuelve al menú principal. Cada botón
tiene descripción emergente, las acciones que no se pueden deshacer piden confirmación y
los botones solo aparecen a quien tiene el permiso del comando que ejecutan. Quien tiene
`zn.admin` ve además un botón Ajustes del módulo que abre todas las opciones de ese módulo
en el editor de configuración.

## Pantallas del hub y de módulos

`/zn` abre el hub con lo que puedes usar. `/zn modules` lista todos los módulos y si están activos. **Activar todos los módulos** enciende cada módulo apagado; si Auth está apagado pide confirmación primero, porque Auth cambia cómo entran los jugadores.

<figure class="zp-shot" markdown>
![Hub del jugador con las funciones que puede usar (Vanilla)](../assets/images/shots/es/hub-player.png)
<figcaption>Hub del jugador · Vanilla</figcaption>
</figure>

<figure class="zp-shot" markdown>
![Hub del jugador con las funciones que puede usar (Mod)](../assets/images/shots/es/hub-player.mod.png)
<figcaption>Hub del jugador · Mod</figcaption>
</figure>

<figure class="zp-shot" markdown>
![Hub de admin con las secciones del staff (Vanilla)](../assets/images/shots/es/hub-admin.png)
<figcaption>Hub de admin · Vanilla</figcaption>
</figure>

<figure class="zp-shot" markdown>
![Hub de admin con las secciones del staff (Mod)](../assets/images/shots/es/hub-admin.mod.png)
<figcaption>Hub de admin · Mod</figcaption>
</figure>

<figure class="zp-shot" markdown>
![Pantalla de módulos agrupada por área con cada módulo activo o apagado (Vanilla)](../assets/images/shots/es/modules-screen.png)
<figcaption>Pantalla de módulos · Vanilla</figcaption>
</figure>

<figure class="zp-shot" markdown>
![Pantalla de módulos agrupada por área con cada módulo activo o apagado (Mod)](../assets/images/shots/es/modules-screen.mod.png)
<figcaption>Pantalla de módulos · Mod</figcaption>
</figure>

<figure class="zp-shot" markdown>
![Confirmación que aparece antes de que Activar todos encienda Auth (Vanilla)](../assets/images/shots/es/enable-all-confirm.png)
<figcaption>Confirmación de Activar todos · Vanilla</figcaption>
</figure>

<figure class="zp-shot" markdown>
![Confirmación que aparece antes de que Activar todos encienda Auth (Mod)](../assets/images/shots/es/enable-all-confirm.mod.png)
<figcaption>Confirmación de Activar todos · Mod</figcaption>
</figure>

## Mapa de comandos y menús

### Menús de jugador

El hub (`/zn`) muestra todo lo que el jugador puede usar, en este orden: Teletransporte, Casas, Warps, Clanes, Jugadores, Chat, Toolkit, Cuenta, las entradas que añaden otros módulos (Economía, Intercambio, Guía del servidor) y Acerca de. Un módulo aparece solo cuando está activo **y** el jugador tiene su permiso (`zn.homes.use`, `zn.warps.use`). Si no hay nada activo, el hub lo dice: a los jugadores les indica pedir a un admin o leer la guía; los admins ven un botón **Configurar módulos** que abre el editor de configuración. Los admins también ven **Administración**.

| Comando | Menú | Qué contiene |
| --- | --- | --- |
| `/zn`, `/zn menu` | Menú principal | Toolkit, Teletransporte, Clanes, Chat, Cuenta (según permisos), entradas añadidas por otros plugins (por ejemplo Zelly's Guard), Administración (staff). Las herramientas de staff (Inventario, Editor de objetos) están solo en el panel de administración (`/zn admin`), junto con Diagnósticos, Depuración, Actualizaciones, Integraciones, Acerca de y la guía de primera configuración. |
| `/zn toolkit` | Toolkit | Curar, alimentar, vuelo, modo dios, invisibilidad, sombrero, mesa de crafteo, cofre de ender y basurero como botones; la pantalla de Kits (reclamar y, para administradores, crear y gestionar kits); Social; y después las entradas de staff: un formulario de Servidor con listas para la hora del mundo, el clima y tu modo de juego, y fijar aparición. |
| Menú principal > Teletransporte | Teletransporte | Aparición, teletransporte aleatorio, volver, tu hogar, tu lista de hogares, puntos de transporte y un formulario Solicitar teletransporte (eliges un jugador conectado; una opción para traerlo a ti). |
| `/zn homes menu` | Hogares | Tus hogares; en cada uno: ir, renombrar, mover aquí, borrar (con confirmación); fijar un hogar nuevo. |
| `/zn warps` | Puntos de transporte | Lista y teletransporte; crear un punto (staff). |
| `/zn clans` | Clanes | Sin clan: aceptar una invitación, crear un clan. En un clan: miembros (por páginas, con expulsar y silenciar/quitar silencio), invitar a un jugador conectado de una lista, descripción, fuego amigo, hogar del clan y fijarlo, reagrupar, estadísticas, salir (con confirmación). |
| `/zn chat` | Chat | Ocultar el chat, gritar, menciones, mensajes privados, espía social. |
| `/zn auth` | Cuenta | Antes de entrar: el formulario de inicio de sesión o registro. Después: cambiar o fijar contraseña, correo, PIN, doble factor (TOTP), código de recuperación (crear, estado), recordarme, cerrar sesión. Los admins además tienen Resumen de recuperación, Cancelar restablecimiento pendiente y Restablecer acceso. |
| `/zn itemedit` | Editor de objetos | Nombre, línea de lore, encantamiento, atributo, datos de modelo personalizados, banderas del ítem (elige una, añadir o quitar), propiedades del objeto (elige una, escribe un valor o `reset`), interruptor de irrompible, borrar el lore (con confirmación). |
| Toolkit > Social | Social | Activar o quitar ausente, leer correo, enviar correo (jugador y mensaje), vaciar correo, poner o quitar tu apodo, consultar la última conexión de un jugador. |
| `/zn tab` | Tab | Activar o quitar la lista personalizada, mostrar u ocultar tu barra lateral (cuando está disponible), información, recarga (staff). |
| `/zn economy` o Menú principal > Economía | Economía | Tu saldo, un formulario Pagar con desplegable de jugadores conectados y cantidad, un interruptor Aceptar pagos y Mayores saldos. Solo aparece con el módulo de economía activo y el permiso `zn.economy.balance`. |
| `/zn trade` o Menú principal > Intercambio | Intercambio | Aceptar o rechazar la solicitud pendiente, empezar un intercambio con un jugador cercano, aceptar o rechazar solicitudes, registro (staff). Durante el intercambio: las dos ofertas, Añadir objetos, Poner dinero (con el módulo de economía), Listo, Confirmar y Cancelar (con confirmación). Solo aparece con el módulo de intercambios activo. Ver [Intercambios](modules/trades.md). |
| `/zn guide` o Menú principal > Guía del servidor | Guía del jugador | Temas de la guía en el juego (chat, diálogo o libro, según `guide.mode`). Se muestra con `zn.guide`. Ver [Guía del jugador](guide.md). |
| `/zn guide` o Menú principal > Guía del servidor | Guía del jugador | Temas de la guía en el juego (chat, diálogo o libro, según `guide.mode`). Se muestra con `zn.guide`. Ver [Guía del jugador](guide.md). |

### Menús de staff

| Comando | Menú | Qué contiene |
| --- | --- | --- |
| `/zn admin` | Administración | Recargar, Guía de primera configuración (abre el navegador), Acerca de (mantenedor, versión, compilación, servidor, Integraciones), Configuración, Diagnósticos, Actualizaciones, Antibot, Integraciones, Entrada, Tab (cada uno solo si su módulo está activo). |
| `/zn config [módulo]` | Configuración | Cuadro de búsqueda arriba (nombre, clave o descripción, en español o inglés). Lista de módulos y ajustes por módulo, 12 por página; Editar esta página cambia interruptores, números pequeños y opciones en un solo formulario con un Guardar; Recientes muestra los últimos ajustes que cambiaste; aplicar los valores recomendados, restablecer los valores por defecto. |
| `/zn config search <texto>` | Resultados de búsqueda | Ajustes que coinciden, 12 por página; cada uno abre su editor. Con el mod de cliente la lista se filtra mientras escribes. |
| `/zn screens` o Administración > Pantallas de desconexión | Pantallas de desconexión | Enlaces, formato de fecha y vista previa de todas; por pantalla: editar (multilínea), vista previa y restablecer; interruptores de pantallas propias y mantenimiento. Visible con `zn.screens.admin`. |
| `/zn messages delivery` o Administración > Entrega de mensajes | Entrega de mensajes | Todo al chat, Recomendado, el canal de cada tipo (clic para cambiar), lista por mensaje (agrupada y paginada), límite de repetición, tiempos del título y restablecer mensajes. Visible con `zn.messages.admin`. |
| `/zn inventory` | Inventario | Vaciar tu inventario, abrir el navegador de copias, formulario Inventario de jugador (eliges un jugador y ver, ver el cofre de ender, clonar o vaciar con confirmación), recargar y depurar copias. |
| `/zn inventory snapshots` | Copias de inventario | Jugadores con copias (primero los conectados), las copias de cada jugador de la más reciente a la más antigua y una pantalla de detalle con vista del inventario y del cofre de ender, restauración del inventario, del cofre de ender o de todo con confirmación, teletransporte al lugar y Guardar copia ahora. |
| `/zn ban` | Sanciones | Baneo permanente, suspensión, desbaneo, lista de baneos. |
| `/zn jail` | Cárcel | Crear y borrar celdas, encarcelar y liberar jugadores, ver los encarcelados. |
| `/zn motd` | MOTD | Editar las dos líneas, plantillas, icono del servidor, vista previa. |
| `/zn servercontrol` | Control del servidor | Reiniciar, detener, detener al instante, cancelar una cuenta atrás. |
| `/zn tab` | Lista de tab | Activar o desactivar tu lista, información, recargar. |
| `/zn antibot` | Antibot | Estado, modo pánico, lista de bloqueados. |
| `/zn integrations` | Integraciones | Comprobar los permisos de un jugador, estado de Bedrock. |
| `/zn debug` | Diagnósticos | Ejecutar todas las pruebas, hilos, traducciones. |
| `/zn join` | Entrada | Mensajes de entrada: canales, enviar una prueba, número de jugadores únicos. |
| `/zn updater` | Actualizaciones | Buscar actualizaciones, enlace al repositorio. |

Con Zelly's Guard instalado, la pestaña Protección del hub del mod de cliente muestra cuántos terrenos protegidos tienes y cuántos bloqueos contienen. Cada pestaña y botón del hub tiene descripción emergente, y los botones de acción tienen un icono de objeto.

## Lo que no es un menú

Los comandos que solo tienen sentido con argumentos siguen siendo comandos: mensajes
(`/zn toolkit msg`), solicitudes de teletransporte por nombre, dar objetos, velocidad, apodo y
el resto de la lista del toolkit en [Comandos](commands.md). Un menú nunca reemplaza a un
comando; cuando necesitas un valor exacto o quieres automatizarlo, escribe el comando.

## Orden de pantalla y origen

Todas las pantallas siguen el mismo orden en los diálogos vanilla, los formularios de Bedrock y el mod: primero las acciones masivas en su propia fila, luego las opciones (los títulos de sección empiezan fila y nunca son botones), los ajustes del módulo, las acciones destructivas y el pie `◄ Anterior | Siguiente ►` con Inicio como botón inferior. Anterior y Siguiente se ven grises y sin acción cuando no hay página.

Un menú abierto desde la pantalla del mod de cliente (K) lo recuerda: Atrás en su primera pantalla vuelve a abrir la pantalla K en vez de cerrar.

## Navegación y seguridad (menús del mod y diálogos)

- Páginas: Anterior y Siguiente van siempre juntos en el mismo lugar final de cada página de una pantalla paginada, en gris cuando no hay página (una pantalla de una sola página no muestra ninguno). En los diálogos vanilla la última fila de la cuadrícula es Anterior | Siguiente e Inicio es el botón de debajo; si los elementos dejarían una fila a medias, un relleno vacío y desactivado la completa para que Anterior empiece fila. En el mod, Anterior y Siguiente están en la fila del pie, con Inicio en el centro entre ambos; Atrás va a la izquierda del pie y el cambio al menú vanilla a la derecha. Anterior y Siguiente se desactivan en la primera y la última página.
- Atrás en una página posterior de una pantalla con páginas (lista de configuración, búsqueda y ajustes de módulo, miembros del clan, objetos de intercambio, vistas previas de pantallas, entrega de mensajes, mundos de Guard) vuelve a la página anterior; en la primera página sale de la pantalla.
- En los diálogos vanilla, una pantalla sin páginas mantiene Atrás como último botón de la lista, con Inicio debajo.
- Un menú de Zelly's Guard abierto desde Nexus lo recuerda: Atrás en su primera pantalla vuelve al menú de Nexus o al centro de administración de Nexus.
- Cambiar al menú vanilla vuelve a abrir la misma pantalla en lugar de cerrarlo todo.
- Las acciones masivas (Aplicar valores recomendados, Activar todos / Desactivar todos (Activar todos pregunta una vez, lista auth, chat, tab, join y MOTD con lo que cambia cada uno para los jugadores y luego lo activa todo; Activar el conjunto seguro deja esos cinco apagados), restablecer y activar todo por módulo) van primero, separadas de las opciones individuales, y siempre piden confirmación, de modo que un clic accidental no cambia toda la configuración.
- Los botones usan un icono según el tipo de acción (interruptor, número, texto, módulo); los valores de texto vacíos muestran `(vacío)`; el texto completo está en la tooltip.
- Cada opción de Ajustes del módulo muestra un nombre legible y traducido (nunca la clave YAML) con su valor actual; los textos vacíos aparecen como `(vacío)`. El tooltip indica la sección y la unidad cuando la opción la tiene (segundos, ticks, bloques...), y Anterior / Siguiente van en una fila fija con el indicador de página en la cabecera.

## Disposición

Las pantallas de una sola página agrupan sus botones en una o dos columnas, con Inicio abajo. Las pantallas con páginas usan tres columnas y acaban en la fila Anterior, Inicio, Siguiente.

## Cambios de ajustes

Todo cambio hecho en un menú se aplica al momento, sin `/zn reload` ni reinicio. La pantalla que usaste se redibuja con el valor nuevo; con el mod de cliente, una pantalla de ajustes abierta también se redibuja cuando otra persona cambia un ajuste. Las contraseñas, los códigos y las confirmaciones ignoran Escape: usa Volver o Cancelar.

Ejemplo: `/zn config search timeout`.
