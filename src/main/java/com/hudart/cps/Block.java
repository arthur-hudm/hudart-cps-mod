package com.hudart.cps;

/**
 * A HUD block the player can move. Offsets are measured from the nearest screen corner in
 * unscaled HUD units, so blocks keep their place when the window or the scale changes.
 */
public class Block {
    public final String id;
    private final boolean defaultRight;
    private final float defaultX;
    private final float defaultY;

    public boolean right;
    public boolean bottom;
    public float x;
    public float y;

    Block(String id, boolean right, float x, float y) {
        this.id = id;
        this.defaultRight = right;
        this.defaultX = x;
        this.defaultY = y;
        reset();
    }

    public void reset() {
        right = defaultRight;
        bottom = false;
        x = defaultX;
        y = defaultY;
    }

    public float left(int screenWidth, float width, float scale) {
        return place(right, x, screenWidth, width, scale);
    }

    public float top(int screenHeight, float height, float scale) {
        return place(bottom, y, screenHeight, height, scale);
    }

    /** Moves the block so its top left corner is at the given screen position. */
    public void moveTo(float left, float top, int screenWidth, int screenHeight, float width, float height, float scale) {
        float freeX = Math.max(0, screenWidth - width * scale);
        float freeY = Math.max(0, screenHeight - height * scale);
        left = clamp(left, freeX);
        top = clamp(top, freeY);
        right = left > freeX / 2;
        bottom = top > freeY / 2;
        x = (right ? freeX - left : left) / scale;
        y = (bottom ? freeY - top : top) / scale;
    }

    private static float place(boolean fromEnd, float offset, int screen, float size, float scale) {
        float free = Math.max(0, screen - size * scale);
        return clamp(fromEnd ? free - offset * scale : offset * scale, free);
    }

    private static float clamp(float value, float max) {
        return Math.max(0, Math.min(max, value));
    }
}
