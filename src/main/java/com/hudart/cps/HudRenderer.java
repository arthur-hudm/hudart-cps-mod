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

import java.util.EnumMap;
import java.util.Locale;
import java.util.Map;

public class HudRenderer {
    private static final int WIDTH = 59;
    private static final int KEYS_HEIGHT = 39;
    private static final int GAP = 1;
    private static final int ICON_WIDTH = 13;
    /** Height of the lower side of a framed key and thickness of its frame. */
    private static final float EDGE = 1.5F;
    private static final int FRAME = 2;
    /** Height of the smooth letters and of the dash on the space bar. */
    private static final float LETTER = 7.5F;
    private static final float DASH = 9;
    /** Theme sheets hold three layers side by side and are drawn at four pixels per HUD unit. */
    private static final int LAYER_WIDTH = 336;
    /** Extra HUD units around every sprite, some edge pixels stick out of the key. */
    private static final int MARGIN = 2;
    private static final int PIXELS_PER_UNIT = 4;
    private static final float SHEET_WIDTH = 1024;
    private static final float SHEET_HEIGHT = 512;

    private static final float[][] OUTLINE = {
            {-0.5F, 0}, {0.5F, 0}, {0, -0.5F}, {0, 0.5F}, {-0.5F, -0.5F}, {0.5F, -0.5F}, {-0.5F, 0.5F}, {0.5F, 0.5F}, {0, 1}
    };

    private final Minecraft mc = Minecraft.getMinecraft();
    private final Settings settings;
    private final ClickCounter clicks;
    private final Pet pet = new Pet();
    private final KeyAnimation animation = new KeyAnimation();
    private long lastFrame = System.nanoTime();

    private final Map<Theme, SmoothFont> fonts = new EnumMap<Theme, SmoothFont>(Theme.class);
    /** Letters of the style in the HD look, or null when the game font is used. */
    private SmoothFont smooth;
    /** Real screen pixels in one HUD unit. */
    private float pixelsPerUnit;
    private Theme theme;
    /** The 2D look: keys have a thick pixel frame and sink when pressed. */
    private boolean framed;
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
        pet.update(elapsed / 1000);

        ScaledResolution screen = event.resolution;
        pixelsPerUnit = settings.scale * screen.getScaleFactor();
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
        framed = settings.isPixelLook();
        smooth = framed || theme.texture == null ? null : font(theme);
        Settings.Look look = settings.look();
        boolean standard = look.lighting == Lighting.THEME;
        background = standard ? framed ? theme.pixelBackground : theme.background : look.background;
        pressed = standard ? theme.pressed : look.pressed;
        switch (look.lighting) {
            case RGB:
                textColor = Colors.rainbow(settings.rgbSpeed);
                break;
            case CUSTOM:
                textColor = look.text;
                break;
            default:
                textColor = framed ? theme.pixelText : theme.text;
        }
        // The font renderer treats an almost zero alpha as opaque.
        if ((textColor >>> 24) < 8) {
            textColor = textColor & 0xFFFFFF | 0x08000000;
        }
        pressedText = Colors.readableOn(pressed, textColor);
    }

    private SmoothFont font(Theme theme) {
        if (!fonts.containsKey(theme)) {
            fonts.put(theme, SmoothFont.load(theme));
        }
        return fonts.get(theme);
    }

    private void drawBlock(Block block) {
        if (block == settings.fps) {
            drawKey(Key.FPS, 0, Minecraft.getDebugFPS() + " FPS", false);
            return;
        }
        if (block == settings.cps) {
            drawKey(Key.CPS, 0, clicks.perSecond(0) + " CPS", reactToClicks(Key.CPS, 0));
            return;
        }
        GameSettings game = mc.gameSettings;
        int top = 0;
        if (settings.showKeys) {
            if (settings.showPet && theme.pet != null) {
                drawPet();
            }
            drawKey(Key.W, top, game.keyBindForward);
            drawKey(Key.A, top, game.keyBindLeft);
            drawKey(Key.S, top, game.keyBindBack);
            drawKey(Key.D, top, game.keyBindRight);
            top += KEYS_HEIGHT + GAP;
        }
        if (settings.showMouse) {
            drawMouseKey(Key.LMB, top, 0);
            drawMouseKey(Key.RMB, top, 1);
            top += Key.LMB.height + GAP;
        }
        if (settings.showSpace) {
            drawKey(Key.SPACE, top, null, game.keyBindJump.isKeyDown());
        }
    }

    /**
     * Clicks are short, so the key lights up at once and only the way back is smooth.
     * Returns whether the button is still held.
     */
    private boolean reactToClicks(Key key, int button) {
        int total = clicks.total(button);
        if (key.seenClicks != total) {
            key.seenClicks = total;
            key.press = 1;
        }
        return mc.currentScreen == null && Mouse.isButtonDown(button);
    }

    private void drawMouseKey(Key key, int top, int button) {
        int text = drawBase(key, top, reactToClicks(key, button));
        int count = clicks.perSecond(button);
        key.counter = Math.max(0, Math.min(1, key.counter + (count > 0 ? fadeStep : -fadeStep)));

        float y = key.y + top + sink(key);
        float lift = 3.5F * key.counter;
        drawLabel(key.name(), key.x, y - lift, key.width, key.height, 1, text);
        int alpha = Math.round((text >>> 24) * key.counter);
        if (count > 0 && alpha >= 8) {
            drawLabel(count + " CPS", key.x, y + 4, key.width, key.height, 0.5F, text & 0xFFFFFF | alpha << 24);
        }
    }

    private void drawKey(Key key, int top, KeyBinding binding) {
        drawKey(key, top, GameSettings.getKeyDisplayString(binding.getKeyCode()), binding.isKeyDown());
    }

    private void drawKey(Key key, int top, String label, boolean down) {
        int text = drawBase(key, top, down);
        int x = key.x;
        float y = key.y + top + sink(key);
        if (label == null && smooth != null) {
            float width = smooth.width("_") * DASH;
            smooth.draw("_", x + (key.width - width) / 2, y + (key.height - DASH) / 2, DASH,
                    DASH * pixelsPerUnit, text, behind(text));
        } else if (label == null) {
            int middle = x + key.width / 2;
            GlStateManager.pushMatrix();
            GlStateManager.translate(0, y, 0);
            if (framed) {
                Gui.drawRect(middle - 7, 4, middle + 8, 7, outline(text));
                Gui.drawRect(middle - 6, 5, middle + 7, 6, text);
            } else {
                Gui.drawRect(middle - 6, 4, middle + 7, 5, text);
            }
            GlStateManager.popMatrix();
        } else {
            // Themes draw an icon at the left end of the counters.
            int icon = theme.texture != null && (key == Key.FPS || key == Key.CPS) ? ICON_WIDTH : 0;
            drawLabel(label, x + icon, y, key.width - icon, key.height, 1, text);
        }
    }

    /** Draws the key without its label and returns the colour for the label. */
    private int drawBase(Key key, int top, boolean down) {
        key.press = Math.max(0, Math.min(1, key.press + (down ? fadeStep : -fadeStep)));
        if (theme.kind == Theme.Kind.TEXT_ONLY) {
            return Colors.mix(textColor, pressed, key.press);
        }
        int x = key.x;
        float y = key.y + top + sink(key);
        int fill = Colors.mix(background, pressed, key.press);

        if (theme.texture == null) {
            Gui.drawRect(x, key.y + top, x + key.width, key.y + top + key.height, fill);
        } else {
            mc.getTextureManager().bindTexture(framed ? theme.pixelTexture : theme.texture);
            // The frame of a pixel style has its own colours until the player picks another lighting.
            int frame = framed && settings.look().lighting == Lighting.THEME ? 1 : 2;
            if (framed) {
                drawEdge(key, x, key.y + top + EDGE, frame);
            }
            drawLayer(key, x, y, 0, fill);
            drawLayer(key, x, y, 1, 0xFFFFFFFF);
            if (key.press > 0) {
                // The picture covers the fill, so the press colour goes over it too.
                drawLayer(key, x, y, 0, Colors.mix(pressed & 0xFFFFFF, pressed, key.press * 0.6F));
            }
            if (!framed || frame == 2) {
                float glow = settings.animation && !framed ? animation.glow(theme) : 1;
                drawLayer(key, x, y, 2, Colors.mix(textColor & 0xFFFFFF, textColor, glow));
            }
        }
        if (settings.animation) {
            animation.draw(theme, key, x, y, framed ? 2 : 1);
        }
        return Colors.mix(textColor, pressedText, key.press);
    }

    /** How deep a framed key is pressed in, in HUD units. */
    private float sink(Key key) {
        return framed ? key.press : 0;
    }

    private void drawLabel(String label, float x, float y, int width, int height, float size, int color) {
        String capitals = label.toUpperCase(Locale.ROOT);
        if (smooth != null && SmoothFont.canWrite(capitals)) {
            float full = smooth.width(capitals);
            float letter = Math.min(size * LETTER, (width - 4) / Math.max(0.1F, full));
            smooth.draw(capitals, x + (width - full * letter) / 2, y + (height - letter) / 2, letter,
                    letter * pixelsPerUnit, color, behind(color));
            return;
        }
        FontRenderer font = mc.fontRendererObj;
        int textWidth = font.getStringWidth(label);
        // Long key names such as LCONTROL are shrunk to fit inside the key.
        float shrink = Math.min(size, (width - 2F) / Math.max(1, textWidth));
        GlStateManager.pushMatrix();
        GlStateManager.translate(x + (width - (textWidth - 1) * shrink) / 2F, y + (height - 7 * shrink) / 2F, 0);
        GlStateManager.scale(shrink, shrink, 1);
        GlStateManager.enableBlend();
        GlStateManager.tryBlendFuncSeparate(770, 771, 1, 0);
        if (framed) {
            int outline = outline(color);
            for (float[] side : OUTLINE) {
                font.drawString(label, side[0], side[1], outline, false);
            }
        }
        boolean shadow = theme.texture != null && !framed || theme.kind == Theme.Kind.TEXT_ONLY;
        font.drawString(label, 0, 0, color, shadow && Colors.isBright(color));
        GlStateManager.popMatrix();
    }

    /** The pet stands on D and hops when that key is pressed. */
    private void drawPet() {
        int size = Pet.CELL;
        int u = pet.frame() * size;
        boolean right = pet.looksRight();
        mc.getTextureManager().bindTexture(theme.pet);
        GlStateManager.enableBlend();
        GlStateManager.tryBlendFuncSeparate(770, 771, 1, 0);
        GlStateManager.color(1, 1, 1, 1);
        GlStateManager.pushMatrix();
        GlStateManager.translate(pet.x(), Key.D.y - Pet.SIZE - 2 * Key.D.press, 0);
        // A negative texture width mirrors the sprite.
        Gui.drawScaledCustomSizeModalRect(0, 0, right ? u : u + size, 0, right ? size : -size, size,
                Pet.SIZE, Pet.SIZE, size * 8, size);
        GlStateManager.popMatrix();
    }

    /** Neon City letters glow in their own colour, the others get an outline. */
    private int behind(int text) {
        return theme == Theme.NEON_CITY ? text : outline(text);
    }

    private static int outline(int text) {
        return (Colors.isBright(text) ? 0x1E1218 : 0xFFF4DC) | text & 0xFF000000;
    }

    /** The lower side of a framed key: its bottom border once more, moved down and darker. */
    private void drawEdge(Key key, int x, float y, int layer) {
        int color = layer == 2 ? Colors.mix(0xFF000000, textColor | 0xFF000000, 0.55F) : 0xFF8C8C8C;
        int strip = key.height - FRAME;
        drawTexture(key, x, y + strip, layer, color, MARGIN + strip, FRAME);
    }

    private void drawLayer(Key key, float x, float y, int layer, int color) {
        drawTexture(key, x, y - MARGIN, layer, color, 0, key.height + 2 * MARGIN);
    }

    private void drawTexture(Key key, float x, float y, int layer, int color, int from, int height) {
        GlStateManager.enableBlend();
        GlStateManager.tryBlendFuncSeparate(770, 771, 1, 0);
        GlStateManager.color((color >> 16 & 0xFF) / 255F, (color >> 8 & 0xFF) / 255F,
                (color & 0xFF) / 255F, (color >>> 24) / 255F);
        int width = key.width + 2 * MARGIN;
        GlStateManager.pushMatrix();
        GlStateManager.translate(x - MARGIN, y, 0);
        Gui.drawScaledCustomSizeModalRect(0, 0, key.u + layer * LAYER_WIDTH, key.v + from * PIXELS_PER_UNIT,
                width * PIXELS_PER_UNIT, height * PIXELS_PER_UNIT, width, height,
                SHEET_WIDTH, SHEET_HEIGHT);
        GlStateManager.popMatrix();
    }
}
