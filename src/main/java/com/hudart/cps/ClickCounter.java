package com.hudart.cps;

import net.minecraftforge.client.event.MouseEvent;
import net.minecraftforge.fml.common.eventhandler.EventPriority;
import net.minecraftforge.fml.common.eventhandler.SubscribeEvent;

import java.util.ArrayDeque;
import java.util.Deque;

/** Counts left clicks made during the last second. */
public class ClickCounter {
    private static final long WINDOW_NANOS = 1_000_000_000L;

    private final Deque<Long> clicks = new ArrayDeque<Long>();

    @SubscribeEvent(priority = EventPriority.HIGHEST, receiveCanceled = true)
    public void onMouse(MouseEvent event) {
        if (event.button == 0 && event.buttonstate) {
            clicks.addLast(System.nanoTime());
        }
    }

    public int perSecond() {
        long now = System.nanoTime();
        while (!clicks.isEmpty() && now - clicks.peekFirst() >= WINDOW_NANOS) {
            clicks.removeFirst();
        }
        return clicks.size();
    }
}
