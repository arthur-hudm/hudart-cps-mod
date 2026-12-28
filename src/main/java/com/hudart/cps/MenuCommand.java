package com.hudart.cps;

import net.minecraft.command.CommandBase;
import net.minecraft.command.ICommandSender;

public class MenuCommand extends CommandBase {
    @Override
    public String getCommandName() {
        return "hudart";
    }

    @Override
    public String getCommandUsage(ICommandSender sender) {
        return "/hudart";
    }

    @Override
    public boolean canCommandSenderUseCommand(ICommandSender sender) {
        return true;
    }

    @Override
    public void processCommand(ICommandSender sender, String[] args) {
        HudArtCps.requestMenu();
    }
}
