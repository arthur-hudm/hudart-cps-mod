package com.hudart.cps;

import net.minecraft.client.Minecraft;
import net.minecraft.client.renderer.GlStateManager;
import net.minecraft.client.renderer.Tessellator;
import net.minecraft.client.renderer.WorldRenderer;
import net.minecraft.client.renderer.vertex.DefaultVertexFormats;
import net.minecraft.util.ResourceLocation;
import org.apache.commons.io.IOUtils;
import org.lwjgl.opengl.GL11;

import java.io.IOException;
import java.io.InputStream;
import java.util.Locale;

/** Letters of one style for the HD look, drawn by tools/fonts.py. All sizes are in capital letter heights. */
class SmoothFont {
    private static final String CHARS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_";
    private static final int COLUMNS = 9;
    private static final int ROWS = 5;
    /** The sheet holds every letter in three sizes, so small text stays clean. */
    private static final int[] SIZES = {64, 32, 16};
    private static final float CELL_WIDTH = 1.75F;
    private static final float CELL_HEIGHT = 1.5F;
    private static final float CELL_TOP = 0.25F;
    private static final float SPACE = 0.4F;
    private static final float SHEET_WIDTH = 2048;
    private static final float SHEET_HEIGHT = 1024;

    private final ResourceLocation texture;
    private final float[] widths = new float[CHARS.length()];

    private SmoothFont(ResourceLocation texture) {
        this.texture = texture;
    }

    /** Returns null when the files are missing or broken, the game font is used then. */
    static SmoothFont load(Theme theme) {
        String path = "textures/font/" + theme.name().toLowerCase(Locale.ROOT);
        SmoothFont font = new SmoothFont(new ResourceLocation(HudArtCps.MODID, path + ".png"));
        InputStream stream = null;
        try {
            stream = Minecraft.getMinecraft().getResourceManager()
                    .getResource(new ResourceLocation(HudArtCps.MODID, path + ".txt")).getInputStream();
            String[] numbers = IOUtils.toString(stream, "UTF-8").trim().split(" ");
            for (int i = 0; i < font.widths.length; i++) {
                font.widths[i] = Float.parseFloat(numbers[i]);
            }
            return font;
        } catch (IOException | RuntimeException e) {
            return null;
        } finally {
            IOUtils.closeQuietly(stream);
        }
    }

    /** Key names in other alphabets or with signs have to use the game font. */
    static boolean canWrite(String text) {
        for (int i = 0; i < text.length(); i++) {
            if (text.charAt(i) != ' ' && CHARS.indexOf(text.charAt(i)) < 0) {
                return false;
            }
        }
        return true;
    }

    float width(String text) {
        float width = 0;
        for (int i = 0; i < text.length(); i++) {
            width += width(text.charAt(i));
        }
        return width;
    }

    private float width(char letter) {
        return letter == ' ' ? SPACE : widths[CHARS.indexOf(letter)];
    }

    /**
     * Draws text with its top left corner at x, y.
     *
     * @param size   height of a capital letter
     * @param pixels the same height in real screen pixels
     * @param back   colour of the outline or glow behind the letters
     */
    void draw(String text, float x, float y, float size, float pixels, int color, int back) {
        int level = 0;
        int top = 0;
        while (level < SIZES.length - 1 && SIZES[level + 1] >= pixels) {
            top += ROWS * cellHeight(level);
            level++;
        }
        Minecraft.getMinecraft().getTextureManager().bindTexture(texture);
        GlStateManager.enableBlend();
        GlStateManager.tryBlendFuncSeparate(770, 771, 1, 0);
        GlStateManager.disableAlpha();
        drawLayer(text, x, y, size, level, SHEET_WIDTH / 2, top, back);
        drawLayer(text, x, y, size, level, 0, top, color);
        GlStateManager.enableAlpha();
    }

    private static int cellWidth(int level) {
        return SIZES[level] * 7 / 4;
    }

    private static int cellHeight(int level) {
        return SIZES[level] * 3 / 2;
    }

    private void drawLayer(String text, float x, float y, float size, int level, float left, int top, int color) {
        GlStateManager.color((color >> 16 & 0xFF) / 255F, (color >> 8 & 0xFF) / 255F,
                (color & 0xFF) / 255F, (color >>> 24) / 255F);
        Tessellator tessellator = Tessellator.getInstance();
        WorldRenderer renderer = tessellator.getWorldRenderer();
        renderer.begin(GL11.GL_QUADS, DefaultVertexFormats.POSITION_TEX);
        int cellWidth = cellWidth(level);
        int cellHeight = cellHeight(level);
        for (int i = 0; i < text.length(); i++) {
            char letter = text.charAt(i);
            float width = width(letter) * size;
            int index = CHARS.indexOf(letter);
            if (index >= 0) {
                double u = left + index % COLUMNS * cellWidth;
                double v = top + index / COLUMNS * cellHeight;
                double x0 = x + (width - CELL_WIDTH * size) / 2;
                double y0 = y - CELL_TOP * size;
                double x1 = x0 + CELL_WIDTH * size;
                double y1 = y0 + CELL_HEIGHT * size;
                double u0 = u / SHEET_WIDTH;
                double v0 = v / SHEET_HEIGHT;
                double u1 = (u + cellWidth) / SHEET_WIDTH;
                double v1 = (v + cellHeight) / SHEET_HEIGHT;
                renderer.pos(x0, y1, 0).tex(u0, v1).endVertex();
                renderer.pos(x1, y1, 0).tex(u1, v1).endVertex();
                renderer.pos(x1, y0, 0).tex(u1, v0).endVertex();
                renderer.pos(x0, y0, 0).tex(u0, v0).endVertex();
            }
            x += width;
        }
        tessellator.draw();
    }
}
