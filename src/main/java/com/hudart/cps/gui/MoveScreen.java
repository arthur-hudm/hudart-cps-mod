package com.hudart.cps.gui;

import com.hudart.cps.Block;
import com.hudart.cps.HudRenderer;
import com.hudart.cps.Settings;
import net.minecraft.client.gui.GuiScreen;
import org.lwjgl.input.Keyboard;

import java.io.IOException;

/** Lets the player drag the HUD blocks around with the mouse. */
class MoveScreen extends GuiScreen {
    private final GuiScreen parent;
    private final Settings settings;
    private Block grabbed;
    private float grabX;
    private float grabY;

    MoveScreen(GuiScreen parent, Settings settings) {
        this.parent = parent;
        this.settings = settings;
    }

    private float left(Block block) {
        return block.left(width, HudRenderer.width(), settings.scale);
    }

    private float top(Block block) {
        return block.top(height, HudRenderer.height(settings, block), settings.scale);
    }

    private boolean contains(Block block, int mouseX, int mouseY) {
        float x = mouseX - left(block);
        float y = mouseY - top(block);
        return x >= 0 && y >= 0 && x < HudRenderer.width() * settings.scale
                && y < HudRenderer.height(settings, block) * settings.scale;
    }

    @Override
    protected void mouseClicked(int mouseX, int mouseY, int button) throws IOException {
        if (button != 0) {
            return;
        }
        for (Block block : settings.blocks()) {
            if (contains(block, mouseX, mouseY)) {
                grabbed = block;
                grabX = mouseX - left(block);
                grabY = mouseY - top(block);
            }
        }
    }

    @Override
    protected void mouseClickMove(int mouseX, int mouseY, int button, long time) {
        if (grabbed != null) {
            grabbed.moveTo(mouseX - grabX, mouseY - grabY, width, height,
                    HudRenderer.width(), HudRenderer.height(settings, grabbed), settings.scale);
        }
    }

    @Override
    protected void mouseReleased(int mouseX, int mouseY, int button) {
        grabbed = null;
    }

    @Override
    protected void keyTyped(char typed, int key) throws IOException {
        if (key == Keyboard.KEY_ESCAPE) {
            mc.displayGuiScreen(parent);
        }
    }

    @Override
    public void drawScreen(int mouseX, int mouseY, float partialTicks) {
        for (Block block : settings.blocks()) {
            int blockHeight = HudRenderer.height(settings, block);
            if (blockHeight == 0) {
                continue;
            }
            int x = Math.round(left(block));
            int y = Math.round(top(block));
            int right = Math.round(left(block) + HudRenderer.width() * settings.scale);
            int bottom = Math.round(top(block) + blockHeight * settings.scale);
            boolean active = block == grabbed || grabbed == null && contains(block, mouseX, mouseY);
            int color = active ? 0xFFFFFFFF : 0x80FFFFFF;
            drawHorizontalLine(x, right - 1, y, color);
            drawHorizontalLine(x, right - 1, bottom - 1, color);
            drawVerticalLine(x, y, bottom - 1, color);
            drawVerticalLine(right - 1, y, bottom - 1, color);
        }
        drawCenteredString(fontRendererObj, "Drag the blocks, press Esc to go back", width / 2, height / 2, 0xFFFFFF);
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
