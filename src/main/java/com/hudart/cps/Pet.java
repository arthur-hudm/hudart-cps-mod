package com.hudart.cps;

import java.util.Random;

/**
 * The companion that lives on top of the D key. It rests at one end, now and then takes
 * a slow walk to the other end and rests there.
 */
class Pet {
    /** Side of the sprite in HUD units and in texture pixels. */
    static final int SIZE = 12;
    static final int CELL = 16;
    private static final float HOME = 47.5F;
    private static final float FAR = 39.5F;
    private static final float UNITS_PER_SECOND = 3.5F;
    private static final float MIN_REST = 5;
    private static final float MAX_REST = 12;

    private final Random random = new Random();
    private float x = HOME;
    private float target = HOME;
    private float rest = nextRest();
    private float clock;
    private float nextBlink = 3;

    void update(float seconds) {
        // A long pause, for example a loading screen, must not make it jump.
        seconds = Math.min(seconds, 0.1F);
        clock += seconds;
        if (clock > nextBlink + 0.15F) {
            nextBlink = clock + 2 + random.nextFloat() * 4;
        }
        if (isWalking()) {
            float step = UNITS_PER_SECOND * seconds;
            x = target > x ? Math.min(target, x + step) : Math.max(target, x - step);
            if (!isWalking()) {
                rest = nextRest();
            }
        } else {
            rest -= seconds;
            if (rest <= 0) {
                target = target == HOME ? FAR : HOME;
            }
        }
    }

    boolean isWalking() {
        return x != target;
    }

    float x() {
        return x;
    }

    /** While walking it looks where it goes, while resting it has already turned back. */
    boolean looksRight() {
        return isWalking() ? target > x : x == FAR;
    }

    /** Column in the sprite sheet, see tools/pets.py. */
    int frame() {
        if (isWalking()) {
            return 4 + (int) (clock * 6) % 4;
        }
        int pose = (int) (clock * 1.6F) % 2 * 2;
        return clock > nextBlink ? pose + 1 : pose;
    }

    private float nextRest() {
        return MIN_REST + random.nextFloat() * (MAX_REST - MIN_REST);
    }
}
