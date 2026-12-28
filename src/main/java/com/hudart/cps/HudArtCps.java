package com.hudart.cps;

import com.hudart.cps.gui.SettingsScreen;
import net.minecraft.client.Minecraft;
import net.minecraft.client.settings.KeyBinding;
import net.minecraftforge.client.ClientCommandHandler;
import net.minecraftforge.common.MinecraftForge;
import net.minecraftforge.fml.client.registry.ClientRegistry;
import net.minecraftforge.fml.common.Mod;
import net.minecraftforge.fml.common.event.FMLInitializationEvent;
import net.minecraftforge.fml.common.event.FMLPreInitializationEvent;
import net.minecraftforge.fml.common.eventhandler.SubscribeEvent;
import net.minecraftforge.fml.common.gameevent.TickEvent;
import org.lwjgl.input.Keyboard;

import java.io.File;

@Mod(modid = HudArtCps.MODID, name = "HudArt CPS", version = HudArtCps.VERSION,
        clientSideOnly = true, acceptedMinecraftVersions = "[1.8.9]")
public class HudArtCps {
    public static final String MODID = "hudartcps";
    public static final String VERSION = "@VERSION@";

    private static Settings settings;
    private static boolean openMenu;

    private final KeyBinding menuKey =
            new KeyBinding("key.hudartcps.menu", Keyboard.KEY_RSHIFT, "key.categories.hudartcps");

    public static Settings settings() {
        return settings;
    }

    /** Opens the menu on the next tick: the chat screen closes itself right after a command runs. */
    static void requestMenu() {
        openMenu = true;
    }

    @Mod.EventHandler
    public void preInit(FMLPreInitializationEvent event) {
        settings = new Settings(new File(event.getModConfigurationDirectory(), "hudartcps.cfg"));
    }

    @Mod.EventHandler
    public void init(FMLInitializationEvent event) {
        ClientRegistry.registerKeyBinding(menuKey);
        ClientCommandHandler.instance.registerCommand(new MenuCommand());
        ClickCounter clicks = new ClickCounter();
        MinecraftForge.EVENT_BUS.register(clicks);
        MinecraftForge.EVENT_BUS.register(new HudRenderer(settings, clicks));
        MinecraftForge.EVENT_BUS.register(this);
    }

    @SubscribeEvent
    public void onTick(TickEvent.ClientTickEvent event) {
        if (event.phase != TickEvent.Phase.END) {
            return;
        }
        Minecraft mc = Minecraft.getMinecraft();
        if (menuKey.isPressed()) {
            openMenu = true;
        }
        if (openMenu && mc.currentScreen == null) {
            openMenu = false;
            mc.displayGuiScreen(new SettingsScreen(settings));
        }
    }
}
