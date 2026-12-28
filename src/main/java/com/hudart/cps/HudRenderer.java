package com.hudart.cps;

import net.minecraft.client.Minecraft;
import net.minecraft.client.gui.FontRenderer;
import net.minecraft.client.gui.Gui;
import net.minecraft.client.gui.ScaledResolution;
import net.minecraft.client.renderer.GlStateManager;
import net.minecraft.client.settings.GameSettings;
import net.minecraft.client.settings.KeyBinding;
import net.minecraftforge.client.event.RenderGameOverlayEvent;
import net.minecraftforge.fml.common.eventhandler.SubscribeEvent;
import org.lwjgl.input.Mouse;

public class HudRenderer {
    private static final int WIDTH = 59;
    private static final int KEYS_HEIGHT = 39;
    private static final int GAP = 1;
    private static final int ICON_WIDTH = 13;
    /** Theme sheets hold three layers side by side and are drawn at four pixels per HUD unit. */
    private static final int LAYER_WIDTH = 320;
    private static final int PIXELS_PER_UNIT = 4;
    private static final float SHEET_WIDTH = 1024;
    private static final float SHEET_HEIGHT = 512;

    private final Minecraft mc = Minecraft.getMinecraft();
    private final Settings settings;
    private final ClickCounter clicks;
    private long lastFrame = System.nanoTime();

    private Theme theme;
    private int textColor;
    private int background;
    private int pressed;
    private int pressedText;
    private float fadeStep;

    public HudRenderer(Settings settings, ClickCounter clicks) {
        this.settings = settings;
        this.clicks = clicks;
    }

    public static int width() {
        return WIDTH;
    }

    /** Height of a block in HUD units, or 0 when nothing in it is shown. */
    public static int height(Settings settings, Block block) {
        if (block == settings.fps) {
            return settings.showFps ? Key.FPS.height : 0;
        }
        if (block == settings.cps) {
            return settings.showCps ? Key.CPS.height : 0;
        }
        int height = 0;
        if (settings.showKeys) {
            height += KEYS_HEIGHT + GAP;
        }
        if (settings.showMouse) {
            height += Key.LMB.height + GAP;
        }
        if (settings.showSpace) {
            height += Key.SPACE.height + GAP;
        }
        return Math.max(0, height - GAP);
    }

    @SubscribeEvent
    public void onOverlay(RenderGameOverlayEvent.Post event) {
        if (event.type != RenderGameOverlayEvent.ElementType.ALL) {
            return;
        }
        long now = System.nanoTime();
        float elapsed = (now - lastFrame) / 1e6F;
        lastFrame = now;
        if (!settings.enabled || mc.gameSettings.showDebugInfo) {
            return;
        }
        fadeStep = settings.fadeMillis == 0 ? 1 : elapsed / settings.fadeMillis;
        chooseColors();

        ScaledResolution screen = event.resolution;
        for (Block block : settings.blocks()) {
            int height = height(settings, block);
            if (height == 0) {
                continue;
            }
            GlStateManager.pushMatrix();
            GlStateManager.translate(
                    block.left(screen.getScaledWidth(), WIDTH, settings.scale),
                    block.top(screen.getScaledHeight(), height, settings.scale), 0);
            GlStateManager.scale(settings.scale, settings.scale, 1);
            drawBlock(block);
            GlStateManager.popMatrix();
        }
        GlStateManager.color(1, 1, 1, 1);
        GlStateManager.enableBlend();
    }

    private void chooseColors() {
        theme = settings.theme;
        Settings.Look look = settings.look();
        boolean standard = look.lighting == Lighting.THEME;
        background = standard ? theme.background : look.background;
        pressed = standard ? theme.pressed : look.pressed;
        switch (look.lighting) {
            case RGB:
                textColor = Colors.rainbow(settings.rgbSpeed);
                break;
            case CUSTOM:
                textColor = look.text;
                break;
            default:
                textColor = theme.text;
        }
        // The font renderer treats an almost zero alpha as opaque.
        if ((textColor >>> 24) < 8) {
            textColor = textColor & 0xFFFFFF | 0x08000000;
        }
        pressedText = Colors.readableOn(pressed, textColor);
    }

    private void drawBlock(Block block) {
        if (block == settings.fps) {
            drawKey(Key.FPS, 0, Minecraft.getDebugFPS() + " FPS", false);
            return;
        }
        if (block == settings.cps) {
            drawKey(Key.CPS, 0, clicks.perSecond() + " CPS", false);
            return;
        }
        GameSettings game = mc.gameSettings;
        int top = 0;
        if (settings.showKeys) {
            drawKey(Key.W, top, game.keyBindForward);
            drawKey(Key.A, top, game.keyBindLeft);
            drawKey(Key.S, top, game.keyBindBack);
            drawKey(Key.D, top, game.keyBindRight);
            top += KEYS_HEIGHT + GAP;
        }
        if (settings.showMouse) {
            boolean playing = mc.currentScreen == null;
            drawKey(Key.LMB, top, "LMB", playing && Mouse.isButtonDown(0));
            drawKey(Key.RMB, top, "RMB", playing && Mouse.isButtonDown(1));
            top += Key.LMB.height + GAP;
        }
        if (settings.showSpace) {
            drawKey(Key.SPACE, top, null, game.keyBindJump.isKeyDown());
        }
    }

    private void drawKey(Key key, int top, KeyBinding binding) {
        drawKey(key, top, GameSettings.getKeyDisplayString(binding.getKeyCode()), binding.isKeyDown());
    }

    private void drawKey(Key key, int top, String label, boolean down) {
        key.press = Math.max(0, Math.min(1, key.press + (down ? fadeStep : -fadeStep)));
        int x = key.x;
        int y = key.y + top;
        int fill = Colors.mix(background, pressed, key.press);
        int text = Colors.mix(textColor, pressedText, key.press);

        if (theme.texture == null) {
            Gui.drawRect(x, y, x + key.width, y + key.height, fill);
        } else {
            mc.getTextureManager().bindTexture(theme.texture);
            drawLayer(key, x, y, 0, fill);
            drawLayer(key, x, y, 1, 0xFFFFFFFF);
            drawLayer(key, x, y, 2, textColor);
        }

        if (label == null) {
            int middle = x + key.width / 2;
            Gui.drawRect(middle - 6, y + 4, middle + 7, y + 5, text);
        } else {
            // Themes draw an icon at the left end of the counters.
            int icon = theme.texture != null && (key == Key.FPS || key == Key.CPS) ? ICON_WIDTH : 0;
            drawLabel(label, x + icon, y, key.width - icon, key.height, text);
        }
    }

    private void drawLabel(String label, int x, int y, int width, int height, int color) {
        FontRenderer font = mc.fontRendererObj;
        int textWidth = font.getStringWidth(label);
        // Long key names such as LCONTROL are shrunk to fit inside the key.
        float shrink = Math.min(1, (width - 2F) / Math.max(1, textWidth));
        GlStateManager.pushMatrix();
        GlStateManager.translate(x + (width - (textWidth - 1) * shrink) / 2F, y + (height - 7 * shrink) / 2F, 0);
        GlStateManager.scale(shrink, shrink, 1);
        GlStateManager.enableBlend();
        GlStateManager.tryBlendFuncSeparate(770, 771, 1, 0);
        font.drawString(label, 0, 0, color);
        GlStateManager.popMatrix();
    }

    private void drawLayer(Key key, int x, int y, int layer, int color) {
        GlStateManager.enableBlend();
        GlStateManager.tryBlendFuncSeparate(770, 771, 1, 0);
        GlStateManager.color((color >> 16 & 0xFF) / 255F, (color >> 8 & 0xFF) / 255F,
                (color & 0xFF) / 255F, (color >>> 24) / 255F);
        Gui.drawScaledCustomSizeModalRect(x, y, key.u + layer * LAYER_WIDTH, key.v,
                key.width * PIXELS_PER_UNIT, key.height * PIXELS_PER_UNIT, key.width, key.height,
                SHEET_WIDTH, SHEET_HEIGHT);
    }
}
