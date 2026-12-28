package com.hudart.cps;

import net.minecraft.util.ResourceLocation;

public enum Theme {
    SIMPLE("Simple", 0xFFFFFFFF, 0xC9000000, 0xC9FFFFFF, Lighting.RGB, false),
    ANIME("Anime", 0xFFFFA6DA, 0xD0301640, 0xE0FFC4E6, Lighting.THEME, true),
    HALLOWEEN("Halloween", 0xFFFF8A1E, 0xD81A0A24, 0xE0FF9A3C, Lighting.THEME, true),
    NEW_YEAR("New Year", 0xFFE8F6FF, 0xD0123054, 0xE0D8343F, Lighting.THEME, true),
    MINECRAFT("Minecraft", 0xFFFFFF7A, 0xE86B4A2F, 0xE8A9D86E, Lighting.THEME, true),
    STAR_WARS("Star Wars", 0xFFFFE81F, 0xD805070F, 0xE05BC8FF, Lighting.THEME, true);

    public final String label;
    public final int text;
    public final int background;
    public final int pressed;
    public final Lighting defaultLighting;
    /** Sprite sheet with the fill, art and light layers, or null for plain rectangles. */
    public final ResourceLocation texture;

    Theme(String label, int text, int background, int pressed, Lighting lighting, boolean textured) {
        this.label = label;
        this.text = text;
        this.background = background;
        this.pressed = pressed;
        this.defaultLighting = lighting;
        this.texture = textured
                ? new ResourceLocation(HudArtCps.MODID, "textures/themes/" + name().toLowerCase(java.util.Locale.ROOT) + ".png")
                : null;
    }

    public Theme next(int step) {
        int count = values().length;
        return values()[(ordinal() + step + count) % count];
    }
}
