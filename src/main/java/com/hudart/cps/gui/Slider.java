package com.hudart.cps.gui;

import net.minecraft.client.Minecraft;
import net.minecraft.client.gui.GuiButton;
import net.minecraft.client.renderer.GlStateManager;

/** A vanilla looking slider that snaps to a step. */
abstract class Slider extends GuiButton {
    private final float min;
    private final float max;
    private final float step;
    private float position;
    private boolean dragging;

    Slider(int x, int y, int width, float min, float max, float step, float value) {
        super(-1, x, y, width, 20, "");
        this.min = min;
        this.max = max;
        this.step = step;
        setValue(value);
    }

    abstract String text(float value);

    abstract void changed(float value);

    final void setValue(float value) {
        position = Math.max(0, Math.min(1, (value - min) / (max - min)));
        displayString = text(value);
    }

    private void drag(int mouseX) {
        float raw = min + (max - min) * Math.max(0, Math.min(1, (mouseX - xPosition - 4F) / (width - 8F)));
        float value = Math.max(min, Math.min(max, Math.round(raw / step) * step));
        setValue(value);
        changed(value);
    }

    @Override
    public int getHoverState(boolean mouseOver) {
        return 0;
    }

    @Override
    protected void mouseDragged(Minecraft mc, int mouseX, int mouseY) {
        if (!visible) {
            return;
        }
        if (dragging) {
            drag(mouseX);
        }
        mc.getTextureManager().bindTexture(buttonTextures);
        GlStateManager.color(1, 1, 1, 1);
        int knob = xPosition + (int) (position * (width - 8));
        drawTexturedModalRect(knob, yPosition, 0, enabled ? 66 : 46, 4, 20);
        drawTexturedModalRect(knob + 4, yPosition, 196, enabled ? 66 : 46, 4, 20);
    }

    @Override
    public boolean mousePressed(Minecraft mc, int mouseX, int mouseY) {
        if (!super.mousePressed(mc, mouseX, mouseY)) {
            return false;
        }
        dragging = true;
        drag(mouseX);
        return true;
    }

    @Override
    public void mouseReleased(int mouseX, int mouseY) {
        dragging = false;
    }
}
