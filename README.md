# HudArt cps mod

Keystrokes, CPS and FPS HUD for Minecraft 1.8.9 (Forge, works with OptiFine).

![Styles](docs/styles.png)

## Features

- 6 styles: Simple, Anime, Halloween, New Year, Minecraft and Star Wars
- WASD, LMB / RMB and space bar with a smooth press animation
- CPS counter (left clicks during the last second) and FPS counter
- Lighting modes: theme colors, your own color or RGB with adjustable speed, remembered separately for every style
- Text, background and pressed colors with opacity
- Every block can be moved, scaled or turned off
- Settings are saved automatically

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

The jar appears in `build/libs`. Style textures are drawn by `tools/make_themes.py` (Python with Pillow).

## License

[MIT](LICENSE)

This is a fan project. It is not affiliated with Mojang, Microsoft, Lucasfilm or Disney.
