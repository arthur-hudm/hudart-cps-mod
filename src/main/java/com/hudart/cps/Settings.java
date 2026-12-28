package com.hudart.cps;

import net.minecraftforge.common.config.Configuration;
import net.minecraftforge.common.config.Property;

import java.io.File;
import java.util.EnumMap;
import java.util.Locale;
import java.util.Map;

public class Settings {
    public static final float MIN_SCALE = 0.5F;
    public static final float MAX_SCALE = 4.0F;
    public static final int MAX_FADE = 1000;
    public static final float MIN_SPEED = 0.2F;
    public static final float MAX_SPEED = 10.0F;

    /** Lighting and colours, remembered separately for every theme. */
    public static class Look {
        public Lighting lighting;
        public int text;
        public int background;
        public int pressed;

        Look(Theme theme) {
            reset(theme);
        }

        void reset(Theme theme) {
            lighting = theme.defaultLighting;
            text = theme.text;
            background = theme.background;
            pressed = theme.pressed;
        }
    }

    private final Configuration file;
    private final Map<Theme, Look> looks = new EnumMap<Theme, Look>(Theme.class);

    public final Block keystrokes = new Block("keystrokes", false, 2.5F, 3);
    public final Block fps = new Block("fps", true, 64, 5.5F);
    public final Block cps = new Block("cps", true, 2.5F, 5.5F);

    public Theme theme;
    public boolean enabled;
    public boolean showKeys;
    public boolean showMouse;
    public boolean showSpace;
    public boolean showFps;
    public boolean showCps;
    public boolean showPet;
    public boolean animation;
    /** 2D pixel look instead of the smooth HD one. */
    public boolean pixelArt;
    public float scale;
    public int fadeMillis;
    public float rgbSpeed;

    public Settings(File path) {
        file = new Configuration(path);
        for (Theme value : Theme.values()) {
            looks.put(value, new Look(value));
        }
        reset();
        sync(true);
    }

    public Look look() {
        return looks.get(theme);
    }

    /** Whether the current style is drawn as pixel art right now. */
    public boolean isPixelLook() {
        return pixelArt && theme.kind == Theme.Kind.TWO_LOOKS;
    }

    public Block[] blocks() {
        return new Block[]{keystrokes, fps, cps};
    }

    public void reset() {
        theme = Theme.SIMPLE;
        enabled = showKeys = showMouse = showSpace = showFps = showCps = showPet = animation = pixelArt = true;
        scale = 2.0F;
        fadeMillis = 238;
        rgbSpeed = 2.0F;
        for (Block block : blocks()) {
            block.reset();
        }
        for (Map.Entry<Theme, Look> entry : looks.entrySet()) {
            entry.getValue().reset(entry.getKey());
        }
    }

    public void save() {
        sync(false);
    }

    private void sync(boolean load) {
        String hud = "hud";
        enabled = flag(load, hud, "enabled", enabled);
        showKeys = flag(load, hud, "showKeys", showKeys);
        showMouse = flag(load, hud, "showMouse", showMouse);
        showSpace = flag(load, hud, "showSpace", showSpace);
        showFps = flag(load, hud, "showFps", showFps);
        showCps = flag(load, hud, "showCps", showCps);
        showPet = flag(load, hud, "showPet", showPet);
        animation = flag(load, hud, "animation", animation);
        pixelArt = flag(load, hud, "pixelArt", pixelArt);
        scale = number(load, hud, "scale", scale, MIN_SCALE, MAX_SCALE);
        fadeMillis = (int) number(load, hud, "fadeMillis", fadeMillis, 0, MAX_FADE);
        rgbSpeed = number(load, hud, "rgbSpeed", rgbSpeed, MIN_SPEED, MAX_SPEED);
        theme = choice(load, hud, "theme", theme, Theme.values());

        for (Block block : blocks()) {
            String category = "position." + block.id;
            block.right = flag(load, category, "fromRight", block.right);
            block.bottom = flag(load, category, "fromBottom", block.bottom);
            block.x = number(load, category, "x", block.x, 0, 10000);
            block.y = number(load, category, "y", block.y, 0, 10000);
        }
        for (Map.Entry<Theme, Look> entry : looks.entrySet()) {
            String category = "theme." + entry.getKey().name().toLowerCase(Locale.ROOT);
            Look look = entry.getValue();
            look.lighting = choice(load, category, "lighting", look.lighting, Lighting.values());
            look.text = color(load, category, "text", look.text);
            look.background = color(load, category, "background", look.background);
            look.pressed = color(load, category, "pressed", look.pressed);
        }
        if (file.hasChanged()) {
            file.save();
        }
    }

    private boolean flag(boolean load, String category, String key, boolean value) {
        Property property = file.get(category, key, value);
        if (load) {
            return property.getBoolean(value);
        }
        property.set(value);
        return value;
    }

    private float number(boolean load, String category, String key, float value, float min, float max) {
        Property property = file.get(category, key, (double) value);
        if (load) {
            float loaded = (float) property.getDouble(value);
            return Float.isNaN(loaded) ? value : Math.max(min, Math.min(max, loaded));
        }
        property.set((double) value);
        return value;
    }

    private int color(boolean load, String category, String key, int value) {
        Property property = file.get(category, key, Colors.toHex(value));
        if (load) {
            return Colors.parse(property.getString(), value);
        }
        property.set(Colors.toHex(value));
        return value;
    }

    private <T extends Enum<T>> T choice(boolean load, String category, String key, T value, T[] options) {
        Property property = file.get(category, key, value.name());
        if (load) {
            for (T option : options) {
                if (option.name().equalsIgnoreCase(property.getString())) {
                    return option;
                }
            }
            return value;
        }
        property.set(value.name());
        return value;
    }
}
