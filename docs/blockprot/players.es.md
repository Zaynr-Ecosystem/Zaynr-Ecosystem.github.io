# Para jugadores

Lo que necesitas para bloquear tus bloques con BlockProt Reloaded.

- [Cómo funciona el bloqueo](index.md): coloca un cofre, puerta u horno y será tuyo.
- [Comandos de jugador](commands.md): `/bp user` abre tu menú; `/bp help` lista el resto.

Ejemplos: `/bp friends addall Alex` deja a un amigo abrir todos tus bloques, `/bp stats` lista tus bloques protegidos.

Tus datos: `/bp mydata` (o **Mis datos** en el menú) muestra lo que se guarda de ti y te deja exportarlo o borrarlo; consulta [Datos de jugadores y privacidad](privacy.md).

Dueños del servidor: mirad la [sección de administradores](admins.md).

## Bloqueos dentro de parcelas

Con un plugin de parcelas compatible con BlockProt, el menú de bloqueo y la información del bloque
muestran una línea como `Parcela: Base · bloqueos en esta parcela: 3`. Mientras está dentro de esa
parcela, la lista de sus bloques en estadísticas tiene un botón para alternar entre "En esta parcela"
y "Todos".

Con Zelly's Guard, la confianza de la parcela abre los candados del dueño y el menú de la parcela
(`/zg claim locks`) lista los bloques y abre este mismo menú de bloqueo. En parcelas ajenas, sin
confianza de Construir, no se pueden colocar ni bloquear bloques protegidos. Ver
[Candados dentro de parcelas](../integrations.md#candados-dentro-de-parcelas).

## Distribución de los menús

En los menús de diálogo, las acciones que afectan a toda la lista (añadir un amigo, hacer público,
buscar) están en la primera fila. La última fila siempre es `Anterior | Inicio | Siguiente`; el botón
de una página que no existe aparece en gris. Quitar a un amigo pide confirmación, en Java y en
Bedrock. En la lista de amigos de una entidad protegida, el nombre cambia el rol de gestor y el botón
rojo quita a ese amigo.

## Imágenes en los menús

Las listas de bloques y los ajustes de un bloque o entidad muestran una imagen junto al nombre, y las
listas de amigos muestran la cabeza de cada jugador. Un bloque sin imagen muestra solo su nombre. Hace
falta un cliente Java 1.21.9 o superior; los clientes anteriores ven los mismos menús solo con texto.
Los formularios de Bedrock muestran imágenes de contenedores y mesas de trabajo en las listas de bloques
bloqueables. Las pantallas de confirmación no se cierran con Escape: elige Confirmar o Cancelar. Los
menús están pensados para la escala de interfaz 3.

Un menú sin páginas muestra sus botones juntos en una o dos columnas y termina con `Inicio`. Los menús
con páginas usan tres columnas con la fila `Anterior`, `Inicio`, `Siguiente`.

## Mensajes del chat

Las líneas de chat de BlockProt Reloaded empiezan por `[BPR]`; en los listados va en la primera línea. Los
mensajes cortos, como "sin permiso", salen en la barra de acción salvo que el servidor cambie el canal, ver
[Entrega de mensajes](configuration.md#entrega-de-mensajes).

## Añadir un amigo por nombre

En Java, el botón de búsqueda cierra el diálogo; escribe el nombre en el chat antes de 15 segundos, o la palabra
de cancelación que muestra el aviso de la barra de acción. En Bedrock, un formulario pide el nombre. Basta con
que se parezca.

## Bedrock

Quien entra por Geyser y Floodgate recibe formularios en lugar de diálogos. Incluyen hacer público un bloque y
los permisos personalizados de cada amigo.
