package com.hudart.cps;

/** Every drawn element: its size, its place inside its block and its cell in the theme sheets. */
enum Key {
    W(20, 0, 19, 19, 0, 0),
    A(0, 20, 19, 19, 92, 0),
    S(20, 20, 19, 19, 184, 0),
    D(40, 20, 19, 19, 0, 388),
    LMB(0, 0, 29, 19, 0, 92),
    RMB(30, 0, 29, 19, 132, 92),
    SPACE(0, 0, 59, 11, 0, 184),
    FPS(0, 0, 59, 14, 0, 244),
    CPS(0, 0, 59, 14, 0, 316);

    final int x;
    final int y;
    final int width;
    final int height;
    final int u;
    final int v;
    /** 0 when released, 1 when fully pressed. */
    float press;
    /** Number of clicks this key has already reacted to. */
    int seenClicks;
    /** How far the click counter inside a mouse key has appeared, 0 to 1. */
    float counter;

    Key(int x, int y, int width, int height, int u, int v) {
        this.x = x;
        this.y = y;
        this.width = width;
        this.height = height;
        this.u = u;
        this.v = v;
    }
}
