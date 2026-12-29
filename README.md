# connorpeace.com

The source for [connorpeace.com](https://connorpeace.com), the personal website of Connor Peace, a software engineer who
makes interactive art with [p5.js](https://p5js.org). It's plain HTML, JavaScript and Sass, hosted on GitHub Pages.

[Browse the gallery](https://connorpeace.com/art/) or open a sketch:

| Sketch | What it does |
| --- | --- |
| [Balls that chase your cursor](https://connorpeace.com/art/attraction) | Balls speed toward the cursor and bounce off the walls, with optional trails |
| [Cursor trail with Perlin noise](https://connorpeace.com/art/cursor-v1) | A trail with colors from Perlin noise and dot sizes from `randomGaussian()` |
| [Growing concentric circles](https://connorpeace.com/art/rapid-bubbles) | Press and hold to grow a circle like a blown bubble |
| [John Whitney-inspired animation](https://connorpeace.com/art/whitney) | Click to launch shapes that grow or shrink along a diagonal |
| [Spray words from your mouse](https://connorpeace.com/art/word-vomit) | Click to fling words from the cursor, designed for a pen plotter |
| [Turn your name into particles](https://connorpeace.com/art/text-particles) | Type any text and it becomes particles that scatter from the cursor |
| [Perlin noise gradient tiles](https://connorpeace.com/art/tiles) | A 10 by 10 grid fills with drifting colors, then empties |
| [Building a photo from color layers](https://connorpeace.com/art/primary-layers) | Paints a photo row by row in red, then blue, then green |
| [Snake game](https://connorpeace.com/art/easiest-snake-game) | Snake for the keyboard or a phone |
| [Hand detection with TensorFlow.js](https://connorpeace.com/art/hand-attraction) | Dots chase your hand on your webcam |
| [Face detection with TensorFlow.js](https://connorpeace.com/art/face-attraction) | Dots chase your face on your webcam |
| [What one million dots look like](https://connorpeace.com/art/random-number-visualizer) | Pan and zoom around one million dots |
| [Depth-first search maze](https://connorpeace.com/art/dfs) | Step through depth-first search one click at a time |
| [Dots that swarm your cursor](https://connorpeace.com/art/cursor-v2) | Ten dots chase the cursor, each at its own speed |
| [Seattle temperatures since 1948](https://connorpeace.com/art/seattle-temp-viz) | NOAA daily highs and lows, one year at a time |
| [Rubik's Cube](https://connorpeace.com/art/rubiks-cube) | A simulated cube in Three.js |
| [Genetic algorithm Rubik's Cube solver](https://connorpeace.com/art/rubiks-cube-ai) | Natural selection tries, and mostly fails, to solve a cube |

There are more in [`dailies/`](dailies) and on the [p5.js editor](https://editor.p5js.org/Connorp123/sketches).

## Where things are

| Folder | Contents |
| --- | --- |
| `art/` | Gallery pages, with their sketches in `art/js/` |
| `dailies/` | Daily sketches, one folder each |
| `classes/`, `helpers/` | Code the sketches share |
| `sass/` | Styles, compiled into `css/` |
| `static/` | Fonts, images, data and libraries |

## Webstorm Config

### SCSS File Watcher

Arguments

`$ProjectFileDir$/sass/$FileName$:$ProjectFileDir$/css/$FileNameWithoutExtension$.css`

Output path to refresh

`$ProjectFileDir$/css/$FileNameWithoutExtension$.css`

Working directory

`$ProjectFileDir$`
