package com.hudart.cps;

import net.minecraft.util.ResourceLocation;

public enum Theme {
    SIMPLE("Simple", 0xFFFFFFFF, 0xC9000000, 0xC9FFFFFF, Lighting.RGB, false);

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
