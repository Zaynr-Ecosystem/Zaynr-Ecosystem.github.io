# Guía del jugador

`/zn guide` enseña a los jugadores cómo funciona el servidor, un tema cada vez. Forma parte del
plugin base, no es un módulo: solo hay que mirar `guide.enabled` en `config.yml`.

Temas: bienvenida, menú, cuenta, teletransporte, casas, warps, clanes, chat, dinero, intercambios, lista de jugadores, cárcel, baneos, protecciones (solo con Zelly's Guard instalado), tus datos y wiki. Un tema solo aparece si el módulo que describe
está activo. El texto sale de los archivos de idioma (`guide.topic_<id>_title` y
`guide.topic_<id>_text`, en inglés y español).

## Instalación nueva

Solo empiezan activos `ban`, `inventory` e `itemedit`: herramientas de staff que los jugadores no
notan. Cuentas, casas, warps, clanes y lo demás siguen apagados hasta que los actives en
`/zn config` o ejecutes `/zn recommended modules`. Los temas de módulos apagados no aparecen.

## Comando

| Comando | Hace | Permiso | Por defecto |
|---|---|---|---|
| `/zn guide` | Abre la guía según `guide.mode`. | `zn.guide` | Todos |
| `/zn guide <tema o número>` | Abre un tema (modos chat y diálogo). | `zn.guide` | Todos |
| `/zn guide done` | Quita el libro de la guía al jugador (el enlace de su última página). | `zn.guide` | Todos |

El menú principal muestra un botón **Guía del servidor** a quien tenga `zn.guide`.

<figure class="zp-shot" markdown>
![Diálogo de la guía con el índice de temas (Vanilla)](../assets/images/shots/es/guide-index.png)
<figcaption>Índice de la guía · Vanilla</figcaption>
</figure>

<figure class="zp-shot" markdown>
![Diálogo de la guía con el índice de temas (Mod)](../assets/images/shots/es/guide-index.mod.png)
<figcaption>Índice de la guía · Mod</figcaption>
</figure>

<figure class="zp-shot" markdown>
![Diálogo de la guía con un tema y los botones de wiki y probar (Vanilla)](../assets/images/shots/es/guide-topic.png)
<figcaption>Tema de la guía · Vanilla</figcaption>
</figure>

<figure class="zp-shot" markdown>
![Diálogo de la guía con un tema y los botones de wiki y probar (Mod)](../assets/images/shots/es/guide-topic.mod.png)
<figcaption>Tema de la guía · Mod</figcaption>
</figure>

## Entrega

`guide.mode` en `config.yml`:

- `dialog` (por defecto): una pantalla de índice y una pantalla corta por tema (Bedrock recibe formularios). Cada tema tiene un botón **Probar ahora** que ejecuta el comando correspondiente (si lo hay), un botón **Leer más en la wiki** que abre la página de la wiki en el idioma del servidor (`/es/` en español) y botones Anterior, Siguiente e Índice.
- `chat`: un índice de temas con clic; cada tema tiene enlaces anterior, índice y siguiente.
- `book`: un libro firmado con una página de índice y una por tema. El jugador lo conserva hasta
  que lo quita.

## Ajustes

| Clave | Por defecto | Notas |
|---|---|---|
| `guide.enabled` | `true` | Apaga la guía por completo. |
| `guide.mode` | `dialog` | `dialog`, `chat` o `book`. |
| `guide.wiki_buttons` | `true` | Muestra el botón **Leer más en la wiki**. |
| `links.wiki-base` | `https://zaynr-ecosystem.github.io/` | Dirección de la wiki con la que los botones forman sus enlaces. |
| `guide.offer_on_first_join` | `true` | Muestra la guía una vez al jugador que entra por primera vez (un diálogo; una línea con clic en modo chat). Se recuerda en `data/setup-state.yml`, así que ni los reinicios, ni los cambios de módulos, ni volver a entrar la muestran de nuevo. |
| `guide.offer_delay_ticks` | `100` | Espera antes de la oferta (20 ticks = 1 segundo). |
| `guide.book.lock` | `true` | El libro no se puede tirar, meter en contenedores ni en marcos, y no se conserva al morir. |
| `guide.book.remove_when_finished` | `true` | La última página añade un enlace que quita el libro. |
| `guide.book.max_requests` | `3` | Libros que se le pueden dar a un jugador. `0` es ilimitado. |
| `guide.book.cooldown_seconds` | `300` | Espera entre dos libros. |

Quien ya tiene el libro lo reabre sin gastar una petición. El contador de libros se guarda en el jugador, así que sobrevive a los reinicios.

Todo esto está también en el editor de config (`/zn config`, Ajustes globales).
