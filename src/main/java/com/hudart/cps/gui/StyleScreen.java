package com.hudart.cps.gui;

import com.hudart.cps.Settings;
import com.hudart.cps.Theme;
import net.minecraft.client.gui.GuiButton;
import net.minecraft.client.gui.GuiScreen;
import org.lwjgl.input.Keyboard;

import java.io.IOException;

/** All styles at once; the HUD behind the menu changes as soon as one is picked. */
class StyleScreen extends GuiScreen {
    private static final int COLUMNS = 3;
    private static final int BACK = 1000;

    private final GuiScreen parent;
    private final Settings settings;
    private int left;
    private int top;
    private int rows;

    StyleScreen(GuiScreen parent, Settings settings) {
        this.parent = parent;
        this.settings = settings;
    }

    @Override
    public void initGui() {
        buttonList.clear();
        Theme[] themes = Theme.values();
        rows = (themes.length + COLUMNS - 1) / COLUMNS;
        left = width / 2 - 150;
        top = Math.max(18, (height - (rows + 1) * 22) / 2 + 6);
        for (Theme theme : themes) {
            int i = theme.ordinal();
            String name = theme == settings.theme ? "\u00a7a" + theme.label : theme.label;
            buttonList.add(new GuiButton(i, left + i % COLUMNS * 101, top + i / COLUMNS * 22, 98, 20, name));
        }
        buttonList.add(new GuiButton(BACK, left, top + rows * 22, 300, 20, "Back"));
    }

    @Override
    protected void actionPerformed(GuiButton button) throws IOException {
        if (button.id == BACK) {
            mc.displayGuiScreen(parent);
        } else {
            settings.theme = Theme.values()[button.id];
            initGui();
        }
    }

    @Override
    protected void keyTyped(char typed, int key) throws IOException {
        if (key == Keyboard.KEY_ESCAPE) {
            mc.displayGuiScreen(parent);
        }
    }

    @Override
    public void drawScreen(int mouseX, int mouseY, float partialTicks) {
        drawRect(left - 4, top - 16, left + 304, top + (rows + 1) * 22 + 2, 0xB0101014);
        drawCenteredString(fontRendererObj, "Choose a style", width / 2, top - 12, 0xFFFFFF);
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
