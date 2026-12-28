package com.hudart.cps;

import java.awt.Color;

public final class Colors {
    private Colors() {
    }

    public static int mix(int from, int to, float t) {
        int result = 0;
        for (int shift = 0; shift < 32; shift += 8) {
            int a = from >>> shift & 0xFF;
            int b = to >>> shift & 0xFF;
            result |= Math.round(a + (b - a) * t) << shift;
        }
        return result;
    }

    /** Fully saturated colour that goes around the hue circle {@code speed} times in ten seconds. */
    public static int rainbow(float speed) {
        double turns = System.nanoTime() / 1e10 * speed;
        return Color.HSBtoRGB((float) (turns - Math.floor(turns)), 0.8F, 1.0F);
    }

    /** Black or white, whichever is readable on the given key colour. */
    public static int readableOn(int background, int fallback) {
        if ((background >>> 24) < 0x60) {
            return fallback;
        }
        return isBright(background) ? 0xFF000000 : 0xFFFFFFFF;
    }

    public static boolean isBright(int color) {
        return (color >> 16 & 0xFF) * 299 + (color >> 8 & 0xFF) * 587 + (color & 0xFF) * 114 > 128_000;
    }

    public static String toHex(int argb) {
        return String.format("%08X", argb);
    }

    /** Accepts RRGGBB or AARRGGBB with an optional leading '#'. */
    public static int parse(String text, int fallback) {
        String hex = text.trim().replace("#", "");
        if (!hex.matches("[0-9a-fA-F]{6}|[0-9a-fA-F]{8}")) {
            return fallback;
        }
        long value = Long.parseLong(hex, 16);
        return (int) (hex.length() == 6 ? value | 0xFF000000L : value);
    }
}
