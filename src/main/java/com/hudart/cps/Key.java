package com.hudart.cps;

/** Every drawn element: its size, its place inside its block and its cell in the theme sheets. */
enum Key {
    W(20, 0, 19, 19, 0, 0),
    A(0, 20, 19, 19, 80, 0),
    S(20, 20, 19, 19, 160, 0),
    D(40, 20, 19, 19, 240, 0),
    LMB(0, 0, 29, 19, 0, 80),
    RMB(30, 0, 29, 19, 120, 80),
    SPACE(0, 0, 59, 11, 0, 160),
    FPS(0, 0, 59, 14, 0, 208),
    CPS(0, 0, 59, 14, 0, 268);

    final int x;
    final int y;
    final int width;
    final int height;
    final int u;
    final int v;
    /** 0 when released, 1 when fully pressed. */
    float press;

    Key(int x, int y, int width, int height, int u, int v) {
        this.x = x;
        this.y = y;
        this.width = width;
        this.height = height;
        this.u = u;
        this.v = v;
    }
}
