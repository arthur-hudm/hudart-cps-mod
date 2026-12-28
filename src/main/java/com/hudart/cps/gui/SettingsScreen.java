package com.hudart.cps.gui;

import com.hudart.cps.Lighting;
import com.hudart.cps.Settings;
import com.hudart.cps.Theme;
import net.minecraft.client.gui.GuiButton;
import net.minecraft.client.gui.GuiScreen;
import org.lwjgl.input.Keyboard;

import java.io.IOException;
import java.util.Locale;

public class SettingsScreen extends GuiScreen {
    private static final int PANEL = 308;
    private static final int ROW = 22;

    private static final int THEME = 0, LIGHTING = 1, TEXT = 2, BACKGROUND = 3, PRESSED = 4;
    private static final int KEYS = 5, MOUSE = 6, SPACE = 7, FPS = 8, CPS = 9, HUD = 10;
    private static final int MOVE = 11, RESET = 12, DONE = 13, PET = 14, ANIMATION = 15, GRAPHICS = 16;

    private final Settings settings;
    private int left;
    private int top;

    public SettingsScreen(Settings settings) {
        this.settings = settings;
    }

    @Override
    public void initGui() {
        buttonList.clear();
        left = (width - PANEL) / 2 + 4;
        top = Math.max(18, (height - 8 * ROW) / 2 + 6);
        Settings.Look look = settings.look();

        half(THEME, 0, 0, "Style: " + settings.theme.label);
        half(LIGHTING, 0, 1, "Lighting: " + look.lighting.label);
        half(TEXT, 1, 0, "Text color").enabled = look.lighting == Lighting.CUSTOM;
        half(BACKGROUND, 1, 1, "Background color").enabled = look.lighting != Lighting.THEME
                && settings.theme.kind != Theme.Kind.TEXT_ONLY;
        half(PRESSED, 2, 0, "Pressed color").enabled = look.lighting != Lighting.THEME;
        Slider speed = new Slider(left + 152, top + 2 * ROW, 148, Settings.MIN_SPEED, Settings.MAX_SPEED, 0.2F, settings.rgbSpeed) {
            @Override
            String text(float value) {
                return String.format(Locale.ROOT, "RGB speed: %.1f", value);
            }

            @Override
            void changed(float value) {
                settings.rgbSpeed = value;
            }
        };
        speed.enabled = look.lighting == Lighting.RGB;
        buttonList.add(speed);
        buttonList.add(new Slider(left, top + 3 * ROW, 148, Settings.MIN_SCALE, Settings.MAX_SCALE, 0.1F, settings.scale) {
            @Override
            String text(float value) {
                return String.format(Locale.ROOT, "Scale: %.1f", value);
            }

            @Override
            void changed(float value) {
                settings.scale = value;
            }
        });
        buttonList.add(new Slider(left + 152, top + 3 * ROW, 148, 0, Settings.MAX_FADE, 1, settings.fadeMillis) {
            @Override
            String text(float value) {
                return "Fade: " + Math.round(value) + " ms";
            }

            @Override
            void changed(float value) {
                settings.fadeMillis = Math.round(value);
            }
        });
        quarter(KEYS, 0, "WASD", settings.showKeys);
        quarter(MOUSE, 1, "Mouse", settings.showMouse);
        quarter(SPACE, 2, "Space", settings.showSpace);
        quarter(PET, 3, "Pet", settings.showPet);
        toggle(FPS, left, 5, 60, "FPS", settings.showFps);
        toggle(CPS, left + 64, 5, 60, "CPS", settings.showCps);
        toggle(HUD, left + 128, 5, 60, "HUD", settings.enabled);
        toggle(ANIMATION, left + 192, 5, 108, "Animation", settings.animation);
        buttonList.add(new GuiButton(GRAPHICS, left, top + 6 * ROW, 98, 20,
                "Graphics: \u00a7e" + (settings.pixelArt ? "2D" : "HD")));
        buttonList.add(new GuiButton(MOVE, left + 101, top + 6 * ROW, 98, 20, "Move blocks"));
        buttonList.add(new GuiButton(RESET, left + 202, top + 6 * ROW, 98, 20, "Reset everything"));
        buttonList.add(new GuiButton(DONE, left, top + 7 * ROW, 300, 20, "Done"));
    }

    private GuiButton half(int id, int row, int column, String text) {
        GuiButton button = new GuiButton(id, left + column * 152, top + row * ROW, 148, 20, text);
        buttonList.add(button);
        return button;
    }

    private void quarter(int id, int column, String name, boolean on) {
        toggle(id, left + column * 76, 4, 72, name, on);
    }

    private void toggle(int id, int x, int row, int buttonWidth, String name, boolean on) {
        buttonList.add(new GuiButton(id, x, top + row * ROW, buttonWidth, 20,
                name + ": " + (on ? "\u00a7aON" : "\u00a7cOFF")));
    }

    @Override
    protected void actionPerformed(GuiButton button) throws IOException {
        final Settings.Look look = settings.look();
        switch (button.id) {
            case THEME:
                mc.displayGuiScreen(new StyleScreen(this, settings));
                return;
            case LIGHTING:
                look.lighting = look.lighting.next();
                break;
            case TEXT:
                mc.displayGuiScreen(new ColorScreen(this, "Text color", look.text) {
                    @Override
                    void changed(int color) {
                        look.text = color;
                    }
                });
                return;
            case BACKGROUND:
                mc.displayGuiScreen(new ColorScreen(this, "Background color", look.background) {
                    @Override
                    void changed(int color) {
                        look.background = color;
                    }
                });
                return;
            case PRESSED:
                mc.displayGuiScreen(new ColorScreen(this, "Pressed color", look.pressed) {
                    @Override
                    void changed(int color) {
                        look.pressed = color;
                    }
                });
                return;
            case KEYS:
                settings.showKeys = !settings.showKeys;
                break;
            case MOUSE:
                settings.showMouse = !settings.showMouse;
                break;
            case SPACE:
                settings.showSpace = !settings.showSpace;
                break;
            case PET:
                settings.showPet = !settings.showPet;
                break;
            case GRAPHICS:
                settings.pixelArt = !settings.pixelArt;
                break;
            case ANIMATION:
                settings.animation = !settings.animation;
                break;
            case FPS:
                settings.showFps = !settings.showFps;
                break;
            case CPS:
                settings.showCps = !settings.showCps;
                break;
            case HUD:
                settings.enabled = !settings.enabled;
                break;
            case MOVE:
                mc.displayGuiScreen(new MoveScreen(this, settings));
                return;
            case RESET:
                settings.reset();
                break;
            case DONE:
                mc.displayGuiScreen(null);
                return;
            default:
                return;
        }
        initGui();
    }

    @Override
    protected void keyTyped(char typed, int key) throws IOException {
        if (key == Keyboard.KEY_RSHIFT) {
            return;
        }
        super.keyTyped(typed, key);
    }

    @Override
    public void drawScreen(int mouseX, int mouseY, float partialTicks) {
        drawRect(left - 4, top - 16, left + PANEL - 4, top + 8 * ROW + 2, 0xB0101014);
        drawCenteredString(fontRendererObj, "HudArt CPS", width / 2, top - 12, 0xFFFFFF);
        super.drawScreen(mouseX, mouseY, partialTicks);
    }

    @Override
    public void onGuiClosed() {
        settings.save();
    }

    @Override
    public boolean doesGuiPauseGame() {
        return false;
    }
}
