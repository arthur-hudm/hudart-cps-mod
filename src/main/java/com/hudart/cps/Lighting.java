package com.hudart.cps;

public enum Lighting {
    THEME("Theme"),
    CUSTOM("Custom"),
    RGB("RGB");

    public final String label;

    Lighting(String label) {
        this.label = label;
    }

    public Lighting next() {
        return values()[(ordinal() + 1) % values().length];
    }
}
