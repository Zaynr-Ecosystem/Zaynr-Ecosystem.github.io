# Ajustes del servidor para el mod de cliente

!!! warning "Información de la comunidad, no forma parte de los plugins"
    Esta sección es para los miembros del servidor de la comunidad. Nada de lo que aparece aquí forma parte de Zelly's Nexus, Zelly's Guard ni BlockProt Reloaded, y ninguno lo necesita.

## config.yml: perfil e interruptores del cliente

Los ajustes bajo `clientmod` se envían a los clientes conectados con Zaynr Client durante el saludo `zelly:clientmod` `ui/v1` (`welcome`) y se reenvían en vivo mediante `profile_update` cuando cambia el perfil, sin reconectar. Los clientes sin el mod se omiten sin errores. El cliente ignora identificadores desconocidos y el servidor nunca infiere permisos a partir de mensajes del cliente.


| Clave | Por defecto | Notas |
|---|---|---|
| `clientmod.profile` | `consumer` | Perfil anunciado a los clientes conectados cuando ningún plugin ha activado otro mediante la API (`consumer` por defecto) |
| `clientmod.features.ui_menus` | `true` | Permite el reemplazo de menús del servidor sobre `ui/v1` |
| `clientmod.features.hub` | `true` | Permite el panel hub de juego (`K`) sobre `ui/v1` |
| `clientmod.features.auth_gate` | `true` | Permite la integración de barrera auth `ZaynrAuthScreen` |
| `clientmod.features.animations` | `true` | Permite las animaciones de interfaz del cliente mientras está conectado a este servidor |
| `clientmod.features.custom_title` | `true` | Permite la pantalla de título y apertura personalizada al estar conectado |

Los servidores que aún tienen estos ajustes bajo un nombre de sección anterior se pasan solos a `clientmod` al arrancar, y el `config.yml` previo queda en `backups/`. No hay que editar nada a mano.
