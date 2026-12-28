package com.hudart.cps;

import net.minecraft.client.renderer.GlStateManager;
import net.minecraft.client.renderer.Tessellator;
import net.minecraft.client.renderer.WorldRenderer;
import net.minecraft.client.renderer.vertex.DefaultVertexFormats;

import java.util.Random;

/**
 * Small moving details of every style: petals, snow, rain, embers and so on. They move over the
 * whole keyboard block and each key shows only its own part, like windows into one scene.
 * Positions depend only on the time, so nothing has to be stored between frames.
 */
class KeyAnimation {
    private static final int QUADS = 7;
    private static final float PIXEL = 0.5F;
    private static final int KEYBOARD_WIDTH = 59;
    private static final int KEYBOARD_HEIGHT = 71;

    private static final String[] PETAL = {".##", "###", "##."};
    private static final String[] FLAKE = {".#.", "###", ".#."};
    private static final String[] LEAF = {"#.#.#", ".###.", "#####", "..#.."};
    private static final String[] FEATHER = {"...##", ".###.", "###..", "#...."};
    private static final String[] BAT_UP = {"#.....#", "##.#.##", ".#####.", "...#..."};
    private static final String[] BAT_DOWN = {"...#...", ".#####.", "##.#.##", "#.....#"};
    private static final String[] SPIDER = {"#.#.#", ".###.", "#####", ".###.", "#.#.#"};

    private final float[][] seeds = new float[48][4];
    private final long start = System.nanoTime();

    // The scene and the visible window of the key that is being drawn.
    private WorldRenderer quads;
    private double time;
    private float width;
    private float height;
    private boolean counter;
    private int border;
    private float left;
    private float top;
    private float right;
    private float bottom;
    private float offsetX;
    private float offsetY;

    KeyAnimation() {
        Random random = new Random(20);
        for (float[] seed : seeds) {
            for (int i = 0; i < seed.length; i++) {
                seed[i] = random.nextFloat();
            }
        }
    }

    /** Opacity of the light layer in the HD look, some styles breathe. */
    float glow(Theme theme) {
        double seconds = (System.nanoTime() - start) / 1e9;
        return theme == Theme.DRAGON || theme == Theme.HELL ? (float) (0.8 + 0.2 * Math.sin(seconds * 1.8)) : 1;
    }

    /** Draws the part of the scene that is visible through a key placed at x, y with the given border. */
    void draw(Theme theme, Key key, float x, float y, int border) {
        this.border = border;
        counter = key == Key.FPS || key == Key.CPS;
        width = KEYBOARD_WIDTH;
        height = counter ? key.height : KEYBOARD_HEIGHT;
        // The two counters must not show exactly the same picture.
        time = (System.nanoTime() - start) / 1e9 + (key == Key.CPS ? 137 : 20);
        int sceneY = counter ? 0 : key == Key.SPACE ? 60 : key == Key.LMB || key == Key.RMB ? 40 : key.y;
        left = key.x + border;
        top = sceneY + border;
        right = key.x + key.width - border;
        bottom = sceneY + key.height - border;
        offsetX = x - key.x;
        offsetY = y - sceneY;

        GlStateManager.enableBlend();
        GlStateManager.disableTexture2D();
        GlStateManager.tryBlendFuncSeparate(770, 771, 1, 0);
        Tessellator tessellator = Tessellator.getInstance();
        quads = tessellator.getWorldRenderer();
        quads.begin(QUADS, DefaultVertexFormats.POSITION_COLOR);
        scene(theme);
        tessellator.draw();
        GlStateManager.enableTexture2D();
        // The vertex colours changed the GL colour behind the back of the state manager.
        GlStateManager.resetColor();
    }

    private void scene(Theme theme) {
        switch (theme) {
            case ANIME:
                drift(PETAL, 12, 4, 3, 2.5F, 0xE6FFC4DE, 0xE6FF9CC8);
                break;
            case HALLOWEEN:
                bats();
                break;
            case NEW_YEAR:
                drift(FLAKE, 9, 5, 2, 0.6F, 0xD8FFFFFF, 0xB0D8ECFF);
                dots(16, 6, 1.5F, 0xE0FFFFFF, 0xA0D8ECFF);
                break;
            case MINECRAFT:
                dots(22, -5, 2, 0xE0D98CFF, 0xC09A3CF0);
                break;
            case STAR_WARS:
                twinkle(20, 1, 0xFFFFFFFF, 0xFFFFF0A0);
                shootingStar();
                break;
            case NEON_CITY:
                rain();
                break;
            case INK:
                drift(LEAF, 5, 3.5F, 5, 1.5F, 0xE0CC3A2C, 0xD0E07038);
                break;
            case SYNTHWAVE:
                twinkle(14, counter ? 0.5F : 0.55F, 0xFFFFFFFF, 0xFFFFB4E8);
                grid();
                break;
            case FOREST:
                fireflies();
                break;
            case DRAGON:
                dots(18, -7, 2.5F, 0xF0FFB43C, 0xE0FF6A1E);
                break;
            case HEAVEN:
                drift(FEATHER, 5, 2.5F, 5, 0, 0xF0FFFFFF, 0xE0FFF2C8);
                twinkle(12, 1, 0xFFFFD25A, 0xFFFFFFFF);
                break;
            case HELL:
                fire();
                dots(12, -9, 2, 0xF0FF9A30, 0xE0FF4A20);
                break;
            case SPIDER_MAN:
                spiders();
                break;
            default:
                sweep();
        }
    }

    /** The counters are small, so they get fewer details than the keyboard. */
    private int amount(int count) {
        return counter ? Math.max(1, Math.round(count / 3.5F)) : count;
    }

    private static double wrap(double value, double size) {
        return value - Math.floor(value / size) * size;
    }

    /** Slowly falling shapes that sway from side to side. */
    private void drift(String[] shape, int count, float speed, float sway, float wind, int first, int second) {
        for (int i = 0; i < amount(count); i++) {
            float[] seed = seeds[i];
            double x = seed[0] * width + time * wind + Math.sin(time * 0.9 + seed[3] * 6.28) * sway;
            double y = seed[1] * height + time * speed * (0.7 + 0.6 * seed[2]);
            // Turning the shape over now and then makes it look like it tumbles.
            boolean flipped = Math.sin(time * 1.3 + seed[2] * 6.28) > 0;
            shape(shape, wrap(x, width + 6) - 3, wrap(y, height + 6) - 3, flipped, i % 2 == 0 ? first : second);
        }
    }

    /** Single pixels that fall, or rise when the speed is negative. */
    private void dots(int count, float speed, float sway, int first, int second) {
        for (int i = 0; i < amount(count); i++) {
            float[] seed = seeds[i + 12];
            double x = seed[0] * width + Math.sin(time * 1.4 + seed[3] * 6.28) * sway;
            double y = wrap(seed[1] * height + time * speed * (0.6 + 0.8 * seed[2]), height);
            float size = i % 3 == 0 ? 2 * PIXEL : PIXEL;
            // Fades in and out at the ends of its way.
            double fade = Math.min(1, Math.min(y, height - y) / 4);
            rect(x, y, x + size, y + size, fade(i % 2 == 0 ? first : second, fade));
        }
    }

    private void twinkle(int count, float part, int first, int second) {
        for (int i = 0; i < amount(count); i++) {
            float[] seed = seeds[i + 20];
            double light = Math.max(0, Math.sin(time * (0.7 + seed[2]) + seed[3] * 6.28));
            double x = Math.floor(seed[0] * width * 2) / 2;
            double y = Math.floor(seed[1] * height * part * 2) / 2;
            int color = i % 2 == 0 ? first : second;
            rect(x, y, x + PIXEL, y + PIXEL, fade(color, light));
            if (i % 3 == 0) {
                int rays = fade(color, light * light * 0.6);
                rect(x - PIXEL, y, x, y + PIXEL, rays);
                rect(x + PIXEL, y, x + 2 * PIXEL, y + PIXEL, rays);
                rect(x, y - PIXEL, x + PIXEL, y, rays);
                rect(x, y + PIXEL, x + PIXEL, y + 2 * PIXEL, rays);
            }
        }
    }

    private void shootingStar() {
        double phase = wrap(time, 7);
        if (phase > 1.4) {
            return;
        }
        float[] seed = seeds[(int) (time / 7) % seeds.length];
        double x = seed[0] * width * 0.5 + phase * 34;
        double y = seed[1] * height * 0.6 + phase * 15;
        for (int i = 0; i < 12; i++) {
            rect(x - i * 1.1, y - i * 0.5, x - i * 1.1 + 1.1, y - i * 0.5 + PIXEL, fade(0xF0E6F4FF, 1 - i / 12.0));
        }
    }

    private void rain() {
        for (int i = 0; i < amount(26); i++) {
            float[] seed = seeds[i];
            double y = wrap(seed[1] * height + time * (34 + 16 * seed[2]), height + 8) - 6;
            double x = wrap(seed[0] * width - y * 0.12, width);
            rect(x, y, x + PIXEL / 2, y + 3.5, i % 4 == 0 ? 0x90FF8CD8 : 0x7096E6FF);
        }
    }

    private void bats() {
        for (int i = 0; i < amount(4); i++) {
            float[] seed = seeds[i];
            // The way is much longer than the block, so a bat shows up only now and then.
            double x = wrap(seed[0] * 150 + time * (7 + 4 * seed[2]), 150) - 8;
            double y = height * (0.15 + 0.7 * seed[1]) + Math.sin(time * 1.7 + seed[3] * 6) * Math.min(4, height / 5);
            boolean up = wrap(time * 5 + seed[3], 1) < 0.5;
            shape(up ? BAT_UP : BAT_DOWN, x, y, false, 0xF0A66AE0);
        }
        dots(8, -3, 3, 0xB0FF9A3C, 0x909C5CE0);
    }

    private void fireflies() {
        for (int i = 0; i < amount(11); i++) {
            float[] seed = seeds[i];
            double x = width * (0.5 + 0.5 * Math.sin(time * (0.13 + 0.12 * seed[0]) + seed[1] * 6.28));
            double y = height * (0.5 + 0.48 * Math.sin(time * (0.17 + 0.1 * seed[2]) + seed[3] * 6.28));
            double light = 0.25 + 0.75 * Math.max(0, Math.sin(time * 1.5 + seed[0] * 6.28));
            rect(x - 1, y - 0.5, x + 1.5, y + 1, fade(0x50E6FF78, light));
            rect(x - 0.5, y - 1, x + 1, y + 1.5, fade(0x50E6FF78, light));
            rect(x, y, x + PIXEL, y + PIXEL, fade(0xFFFAFFC8, light));
        }
    }

    /** Lines of the road run from the horizon towards the player. */
    private void grid() {
        float horizon = counter ? 8.5F : 44.5F;
        for (int i = 0; i < 3; i++) {
            double way = wrap(time * 0.22 + i / 3.0, 1);
            double y = horizon + (height - horizon) * way * way;
            rect(counter ? 14 : 0, y, width, y + PIXEL, fade(0xC0FF9CF0, Math.min(1, way * 2)));
        }
    }

    private void fire() {
        int frame = (int) (time * 7);
        float from = counter ? 38 : 0;
        for (int line = 0; line < (counter ? 1 : 2); line++) {
            float base = (counter ? height : line == 0 ? 59 : 71) - border;
            for (int i = 0; from + i * 1.5F < width; i++) {
                float noise = seeds[(i * 7 + frame * 5 + line * 11) % seeds.length][i % 4];
                float x = from + i * 1.5F;
                rect(x, base - 1 - 3 * noise, x + 1, base, 0xC0FF7A24);
                rect(x, base - 0.5 - 1.5 * noise, x + 1, base, 0xE0FFD860);
            }
        }
    }

    /** Spiders go down on a thread, wait and climb back. */
    private void spiders() {
        if (counter) {
            hangingSpider(53, 0, 7, 0);
        } else {
            hangingSpider(26, 0, 12, 1);
            hangingSpider(53, 20, 12, 2);
            hangingSpider(6, 40, 11, 3);
        }
    }

    private void hangingSpider(float x, float from, float length, int index) {
        double wave = Math.sin(time * 0.45 + index * 1.9);
        double y = from + length * (0.5 + 0.5 * Math.max(-1, Math.min(1, wave * 1.6)));
        double sway = Math.sin(time * 1.1 + index) * 0.4;
        rect(x + sway + 1.1, from, x + sway + 1.35, y, 0xB0F4F6FF);
        shape(SPIDER, x + sway, y, false, 0xFF120C1A);
    }

    /** A soft band of light that crosses the keys from time to time. */
    private void sweep() {
        double position = wrap(time, 5) * 60 - 20;
        for (int row = 0; row * 2 < height; row++) {
            for (int i = 0; i < 6; i++) {
                double x = position - row * 0.8 + i * 1.5;
                rect(x, row * 2, x + 1.5, row * 2 + 2, fade(0x30FFFFFF, 1 - Math.abs(i - 2.5) / 3));
            }
        }
    }

    private void shape(String[] rows, double x, double y, boolean flipped, int color) {
        for (int row = 0; row < rows.length; row++) {
            String line = rows[row];
            for (int i = 0; i < line.length(); i++) {
                if (line.charAt(flipped ? line.length() - 1 - i : i) == '#') {
                    rect(x + i * PIXEL, y + row * PIXEL, x + (i + 1) * PIXEL, y + (row + 1) * PIXEL, color);
                }
            }
        }
    }

    private static int fade(int color, double factor) {
        int alpha = (int) ((color >>> 24) * Math.max(0, Math.min(1, factor)));
        return color & 0xFFFFFF | alpha << 24;
    }

    /** Adds a rectangle in scene units, cut to the window of the current key. */
    private void rect(double x0, double y0, double x1, double y1, int color) {
        x0 = Math.max(x0, left);
        y0 = Math.max(y0, top);
        x1 = Math.min(x1, right);
        y1 = Math.min(y1, bottom);
        if (x0 >= x1 || y0 >= y1 || color >>> 24 == 0) {
            return;
        }
        vertex(x0, y1, color);
        vertex(x1, y1, color);
        vertex(x1, y0, color);
        vertex(x0, y0, color);
    }

    private void vertex(double x, double y, int color) {
        quads.pos(x + offsetX, y + offsetY, 0)
                .color(color >> 16 & 0xFF, color >> 8 & 0xFF, color & 0xFF, color >>> 24).endVertex();
    }
}
