package com.hudart.cps.gui;

import com.hudart.cps.Colors;
import com.hudart.cps.HudArtCps;
import net.minecraft.client.gui.GuiButton;
import net.minecraft.client.gui.GuiScreen;
import net.minecraft.client.gui.GuiTextField;
import org.lwjgl.input.Keyboard;

import java.io.IOException;

abstract class ColorScreen extends GuiScreen {
    private static final String[] CHANNELS = {"Red", "Green", "Blue", "Opacity"};
    private static final int[] SHIFTS = {16, 8, 0, 24};

    private final GuiScreen parent;
    private final String title;
    private final Slider[] sliders = new Slider[4];
    private GuiTextField hex;
    private int color;
    private int left;
    private int top;

    ColorScreen(GuiScreen parent, String title, int color) {
        this.parent = parent;
        this.title = title;
        this.color = color;
    }

    abstract void changed(int color);

    @Override
    public void initGui() {
        Keyboard.enableRepeatEvents(true);
        buttonList.clear();
        left = width / 2 - 100;
        top = Math.max(18, (height - 142) / 2 + 8);
        for (int i = 0; i < 4; i++) {
            final int shift = SHIFTS[i];
            final String name = CHANNELS[i];
            sliders[i] = new Slider(left, top + i * 22, 200, 0, 255, 1, color >>> shift & 0xFF) {
                @Override
                String text(float value) {
                    return name + ": " + Math.round(value);
                }

                @Override
                void changed(float value) {
                    color = color & ~(0xFF << shift) | Math.round(value) << shift;
                    hex.setText(Colors.toHex(color));
                    ColorScreen.this.changed(color);
                }
            };
            buttonList.add(sliders[i]);
        }
        hex = new GuiTextField(0, fontRendererObj, left + 24, top + 90, 175, 18);
        hex.setMaxStringLength(9);
        hex.setText(Colors.toHex(color));
        buttonList.add(new GuiButton(0, left, top + 113, 200, 20, "Back"));
    }

    @Override
    protected void actionPerformed(GuiButton button) throws IOException {
        if (button.id == 0) {
            mc.displayGuiScreen(parent);
        }
    }

    @Override
    protected void keyTyped(char typed, int key) throws IOException {
        if (key == Keyboard.KEY_ESCAPE) {
            mc.displayGuiScreen(parent);
        } else if (hex.textboxKeyTyped(typed, key)) {
            int parsed = Colors.parse(hex.getText(), color);
            if (parsed != color) {
                color = parsed;
                for (int i = 0; i < 4; i++) {
                    sliders[i].setValue(color >>> SHIFTS[i] & 0xFF);
                }
                changed(color);
            }
        }
    }

    @Override
    protected void mouseClicked(int mouseX, int mouseY, int button) throws IOException {
        super.mouseClicked(mouseX, mouseY, button);
        hex.mouseClicked(mouseX, mouseY, button);
    }

    @Override
    public void updateScreen() {
        hex.updateCursorCounter();
    }

    @Override
    public void drawScreen(int mouseX, int mouseY, float partialTicks) {
        drawRect(left - 6, top - 16, left + 206, top + 138, 0xB0101014);
        drawCenteredString(fontRendererObj, title, width / 2, top - 12, 0xFFFFFF);
        drawRect(left, top + 89, left + 20, top + 109, 0xFFFFFFFF);
        drawRect(left + 1, top + 90, left + 19, top + 108, 0xFF000000);
        drawRect(left + 1, top + 90, left + 19, top + 108, color);
        hex.drawTextBox();
        super.drawScreen(mouseX, mouseY, partialTicks);
    }

    @Override
    public void onGuiClosed() {
        Keyboard.enableRepeatEvents(false);
        HudArtCps.settings().save();
    }

    @Override
    public boolean doesGuiPauseGame() {
        return false;
    }
}
