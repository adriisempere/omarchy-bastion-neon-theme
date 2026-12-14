# Bastión Neón

Un tema oscuro para [Omarchy](https://omarchy.org) pensado para pasar muchas
horas delante del código: una fortaleza en lo alto de una montaña nevada, de
noche, con una sola línea de neón cruzando el lago.

Piedra oscura, oro heráldico y luz cian. Mucho espacio negativo y el color justo
donde hace falta: el neón es un detalle, no un foco.

![Escritorio con Bastión Neón](screenshots/escritorio.png)

## Instalación

```bash
omarchy theme install https://github.com/adriisempere/omarchy-bastion-neon-theme
```

Después elígelo en el selector de temas o con:

```bash
omarchy theme set "Bastion Neon"
```

Probado en Omarchy 4.6.

## La idea

Quería un tema que juntara las cosas que me gustan: la historia medieval y los
mapas de los juegos de estrategia, el aire de *ciberseguridad* de las interfaces
de intrusión, el arte biomecánico y las montañas con nieve. Todo eso, sin que la
pantalla se convierta en un árbol de Navidad.

- **El fondo es obsidiana** (`#0b0e14`), casi negro pero con un punto azul que
  cansa menos que el negro puro.
- **El texto es pergamino** (`#c9c5b8`), cálido, con un contraste de 11:1.
- **El oro marca lo importante**: el espacio de trabajo activo, la selección en
  el lanzador, los resaltados de btop.
- **El cian es el neón**: aparece en el borde de la ventana activa (degradado
  oro → cian), en el arranque y en poco más.

## Paleta

![Paleta](screenshots/paleta.png)

El texto supera con margen el mínimo de WCAG AA (11:1 sobre el fondo), los
comentarios quedan discretos pero legibles (4,3:1) y el color más ajustado, el
carmesí de los errores, está en 4,9:1. Los 16 colores ANSI salen de esta misma
paleta, así que la terminal, Neovim y VS Code hablan el mismo idioma.

| Nombre | Rol | Color |
|---|---|---|
| Obsidiana | fondo | `#0b0e14` |
| Pergamino | texto | `#c9c5b8` |
| Niebla | comentarios | `#6e7789` |
| Oro heráldico | acento | `#e6c14a` |
| Hielo | neón, `cyan` | `#35d0de` |
| Carmesí | errores, `red` | `#e5435c` |
| Bosque | `green` | `#63b995` |
| Lago | `blue` | `#5e8fe0` |
| Biomecánico | `magenta` | `#b57bd6` |
| Antorcha | `orange` | `#e08a45` |

## Fondos

Cuatro fondos originales a 1920×1080, sin arte de terceros. Están generados
con código (Python → SVG), así que son nítidos y se pueden retocar o
regenerar a cualquier resolución.

![Fondos](screenshots/fondos.jpg)

| | |
|---|---|
| **[Fortaleza](backgrounds/01-fortaleza.jpg)**: el castillo sobre el lago helado y la línea de neón en el reflejo. | **[Imperio](backgrounds/02-imperio.jpg)**: un mapa inventado de gran estrategia, con provincias, reinos y una ruta comercial. |
| **[Brecha](backgrounds/03-brecha.jpg)**: una matriz hexadecimal con la ruta de intrusión marcada en cian. | **[Biomecánica](backgrounds/04-biomecanica.jpg)**: una guitarra eléctrica hecha de trazas de circuito y vértebras. |

Para regenerarlos hacen falta `python3`, `rsvg-convert` (librsvg) e
ImageMagick:

```bash
src/render.sh        # todos
src/render.sh 02     # solo el mapa
```

El mapa tiene su propio Voronoi sin dependencias externas: las fronteras se
deforman de forma determinista para que parezcan dibujadas a mano y cada borde
compartido salga igual en las dos provincias.

## Qué incluye

| Archivo | |
|---|---|
| `colors.toml` | La paleta. Omarchy genera a partir de ella la terminal, Hyprland, la barra, el lanzador, las notificaciones, la pantalla de bloqueo, btop, Neovim, VS Code y el resto. |
| `btop.theme` | Recuadros en gris pizarra para que el color quede en las gráficas. |
| `backgrounds/` | Los cuatro fondos. |
| `src/` | El generador de los fondos y `paleta.py`, que muestra la paleta y su contraste en la terminal. |

## Personalizar

Cambia cualquier color en `colors.toml` y vuelve a aplicar el tema:

```bash
omarchy theme set "Bastion Neon"
```

Si prefieres un borde sin degradado, borra la línea `hyprland_active_border` y
se usará el color de acento.

## Licencia

[MIT](LICENSE)
