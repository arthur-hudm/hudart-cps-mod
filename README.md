# HudArt cps mod

Keystrokes, CPS and FPS HUD for Minecraft 1.8.9 (Forge, works with OptiFine).

![Styles in 2D](docs/styles.png)

<details>
<summary>The same styles in HD</summary>

![Styles in HD](docs/styles-hd.png)

</details>

## Features

- 16 styles: Simple, Anime, Halloween, New Year, Minecraft, Star Wars, Neon City, Ink, Synthwave, Forest, Dragon, Heaven, Hell, Spider-Man, Professional and Transparent (only the letters and numbers)
- Two looks for the 13 picture styles: **2D** pixel art keys that sink when pressed and smooth **HD**, switched with the Graphics button
- In HD every style has smooth letters and numbers of its own
- Every style except Transparent has a small animation of its own on the keys: petals, snow, rain, embers, fireflies and more. It can be turned off
- Pixel pets: every style except Simple, Professional and Transparent has a tiny companion that lives on the D key, walks along it, blinks and hops when you press the key
- WASD, LMB / RMB and space bar with a smooth press animation
- Every left and right click lights up its key, which also shows its own CPS while you click
- CPS counter (left clicks during the last second) that lights up with every click, and FPS counter
- Lighting modes: theme colors, your own color or RGB with adjustable speed, remembered separately for every style
- Text, background and pressed colors with opacity
- Every block can be moved, scaled or turned off, the pet too
- Settings are saved automatically

Six of the styles in 2D (top) and HD (bottom):

![Animation](docs/animation.gif)

Pressed keys and clicks up close:

![Pressed keys](docs/clicks.png)

![Pets](docs/pets.gif)

## Installation

1. Install [Forge for Minecraft 1.8.9](https://files.minecraftforge.net/net/minecraftforge/forge/index_1.8.9.html). OptiFine is optional.
2. Download the `.jar` from [Releases](https://github.com/arthur-hudm/hudart-cps-mod/releases/latest).
3. Put it into the `.minecraft/mods` folder and start the game.

If you use another keystrokes mod, remove it first so the two do not overlap.

## Settings

Press **Right Shift** in game or type `/hudart`. The key can be changed in Controls.

![Settings](docs/menu.png)

The config file is `.minecraft/config/hudartcps.cfg`.

## Building

You need JDK 8.

```
gradlew setupDevWorkspace
gradlew build
```

The jar appears in `build/libs`. Style and pet textures are drawn by `tools/make_themes.py`, the HD letters by `tools/fonts.py` (Python with Pillow).

## License

[MIT](LICENSE)

This is a fan project. It is not affiliated with Mojang, Microsoft, Lucasfilm, Marvel, Sony or Disney.
