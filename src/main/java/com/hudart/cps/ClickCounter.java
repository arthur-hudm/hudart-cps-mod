package com.hudart.cps;

import net.minecraftforge.client.event.MouseEvent;
import net.minecraftforge.fml.common.eventhandler.EventPriority;
import net.minecraftforge.fml.common.eventhandler.SubscribeEvent;

import java.util.ArrayDeque;
import java.util.Arrays;
import java.util.Deque;
import java.util.List;

/** Counts left and right clicks made during the last second. */
public class ClickCounter {
    private static final long WINDOW_NANOS = 1_000_000_000L;

    private final List<Deque<Long>> clicks = Arrays.<Deque<Long>>asList(new ArrayDeque<Long>(), new ArrayDeque<Long>());
    private final int[] totals = new int[2];

    @SubscribeEvent(priority = EventPriority.HIGHEST, receiveCanceled = true)
    public void onMouse(MouseEvent event) {
        if (event.buttonstate && (event.button == 0 || event.button == 1)) {
            clicks.get(event.button).addLast(System.nanoTime());
            totals[event.button]++;
        }
    }

    /** All clicks since the game started, a change means there was a new one. */
    int total(int button) {
        return totals[button];
    }

    public int perSecond(int button) {
        Deque<Long> clicks = this.clicks.get(button);
        long now = System.nanoTime();
        while (!clicks.isEmpty() && now - clicks.peekFirst() >= WINDOW_NANOS) {
            clicks.removeFirst();
        }
        return clicks.size();
    }
}
