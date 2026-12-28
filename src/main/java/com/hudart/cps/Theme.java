package com.hudart.cps;

import net.minecraft.util.ResourceLocation;

import java.util.Locale;

public enum Theme {
    SIMPLE("Simple", 0xFFFFFFFF, 0xC9000000, 0xC9FFFFFF, Lighting.RGB, Kind.PLAIN),
    ANIME("Anime", 0xFFFFA6DA, 0xD0301640, 0xFFFFF0F6, 0xF46B3A6E, 0xE0FFC4E6),
    HALLOWEEN("Halloween", 0xFFFF8A1E, 0xD81A0A24, 0xFFFFC45A, 0xF43E2350, 0xE0FF9A3C),
    NEW_YEAR("New Year", 0xFFE8F6FF, 0xD0123054, 0xFFFFFFFF, 0xF42E5C8C, 0xE0D8343F),
    MINECRAFT("Minecraft", 0xFFE6BEFF, 0xE8140E22, 0xFFF0D0FF, 0xF42A1C40, 0xE0FF9A3C),
    STAR_WARS("Star Wars", 0xFFFFE81F, 0xD805070F, 0xFFFFE24A, 0xF416203C, 0xE05BC8FF),
    NEON_CITY("Neon City", 0xFF5AF0FF, 0xE0140C2C, 0xFF8CF6FF, 0xF42A1650, 0xE0FF4FB4),
    INK("Ink", 0xFF2A2428, 0xF0EFE6D2, 0xFF4A241C, 0xF4EAD8B0, 0xE8CC3028),
    SYNTHWAVE("Synthwave", 0xFF7CF2FF, 0xE01A0838, 0xFFFFE070, 0xF43A1464, 0xE0FF5AC8),
    FOREST("Forest", 0xFFC8F08A, 0xE00E2A22, 0xFFE8F0A0, 0xF424503C, 0xE0A8E060),
    DRAGON("Dragon", 0xFFFFB347, 0xE82A060C, 0xFFFFDC78, 0xF45A1A22, 0xE0FF7A1E),
    HEAVEN("Heaven", 0xFF8A5A14, 0xF0DCEBFF, 0xFF7A4A14, 0xF49CCBF0, 0xE8FFD978),
    HELL("Hell", 0xFFFF6A48, 0xE81E060A, 0xFFFFB44A, 0xF44A101A, 0xE0FFB030),
    SPIDER_MAN("Spider-Man", 0xFFFFFFFF, 0xF0C81E2C, 0xFFFFFFFF, 0xF4B4242E, 0xE82A5BD8),
    PROFESSIONAL("Professional", 0xFFF2F4F7, 0xF01E2228, 0xF03B82F6, Lighting.THEME, Kind.PAINTED),
    TRANSPARENT("Transparent", 0xFFFFFFFF, 0x00000000, 0xFFFFD84A, Lighting.THEME, Kind.TEXT_ONLY);

    public enum Kind {
        /** Plain rectangles. */
        PLAIN,
        /** Smooth textures. */
        PAINTED,
        /** Drawn twice: smooth for HD and as pixel art keys that sink when pressed for 2D. */
        TWO_LOOKS,
        /** Nothing but the letters and numbers. */
        TEXT_ONLY
    }

    public final String label;
    public final int text;
    public final int background;
    /** Colours for the 2D look, the same as above when there is only one. */
    public final int pixelText;
    public final int pixelBackground;
    public final int pressed;
    public final Lighting defaultLighting;
    public final Kind kind;
    /** Sprite sheet with the fill, art and light layers, or null when the style needs none. */
    public final ResourceLocation texture;
    public final ResourceLocation pixelTexture;
    /** Animation frames of the companion, or null when the style has none. */
    public final ResourceLocation pet;

    /** A style with a pet that has both looks. */
    Theme(String label, int text, int background, int pixelText, int pixelBackground, int pressed) {
        this(label, text, background, pixelText, pixelBackground, pressed, Lighting.THEME, Kind.TWO_LOOKS);
    }

    Theme(String label, int text, int background, int pressed, Lighting lighting, Kind kind) {
        this(label, text, background, text, background, pressed, lighting, kind);
    }

    Theme(String label, int text, int background, int pixelText, int pixelBackground, int pressed,
          Lighting lighting, Kind kind) {
        this.label = label;
        this.text = text;
        this.background = background;
        this.pixelText = pixelText;
        this.pixelBackground = pixelBackground;
        this.pressed = pressed;
        this.defaultLighting = lighting;
        this.kind = kind;
        boolean twoLooks = kind == Kind.TWO_LOOKS;
        this.texture = twoLooks || kind == Kind.PAINTED ? texture("themes") : null;
        this.pixelTexture = twoLooks ? texture("pixel") : null;
        this.pet = twoLooks ? texture("pets") : null;
    }

    private ResourceLocation texture(String folder) {
        return new ResourceLocation(HudArtCps.MODID,
                "textures/" + folder + "/" + name().toLowerCase(Locale.ROOT) + ".png");
    }
}
