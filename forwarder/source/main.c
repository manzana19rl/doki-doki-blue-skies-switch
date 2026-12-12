/*
 * Blue Skies shortcut for rpynx.
 *
 * The rpynx loader always opens its game library first. This small program does
 * the same chain-load the loader does for a game, with the paths fixed, so the
 * game starts directly. It is a normal .nro: open it from the Homebrew Menu
 * (hold R while you open any game, to get full memory).
 */
#include <switch.h>
#include <stdio.h>
#include <string.h>
#include <sys/stat.h>

#ifndef GAME_ID
#define GAME_ID "doki-doki-blue-skies"
#endif
#ifndef TITLE
#define TITLE   "Blue Skies"
#endif

#define ROOT    "sdmc:/switch/renpy-loader"
#define RUNTIME ROOT "/runtimes/renpy-runtime.nro"
#define LOADER  ROOT "/renpy-loader.nro"
#define GAME    ROOT "/games/" GAME_ID

static void hold_plus(const char *msg)
{
    printf("\n%s\n\nPress + to exit.\n", msg);
    consoleUpdate(NULL);

    PadState pad;
    padConfigureInput(1, HidNpadStyleSet_NpadStandard);
    padInitializeDefault(&pad);
    while (appletMainLoop()) {
        padUpdate(&pad);
        if (padGetButtonsDown(&pad) & HidNpadButton_Plus)
            break;
        consoleUpdate(NULL);
    }
    consoleExit(NULL);
}

int main(int argc, char **argv)
{
    (void)argc;
    (void)argv;
    consoleInit(NULL);

    struct stat st;
    if (stat(RUNTIME, &st) != 0) {
        hold_plus("Cannot find switch/renpy-loader/runtimes/renpy-runtime.nro.\n"
                  "Copy the rpynx folder to the SD card again.");
        return 1;
    }
    if (stat(GAME "/game", &st) != 0) {
        hold_plus("Cannot find " GAME "/game.\n"
                  "Copy the game folder to the SD card again.");
        return 1;
    }
    if (!envHasNextLoad()) {
        hold_plus("Start this from the Homebrew Menu, not from the Album.");
        return 1;
    }

    AppletType applet = appletGetAppletType();
    if (applet != AppletType_Application && applet != AppletType_SystemApplication) {
        hold_plus("Full memory is needed.\n"
                  "Close this. On the HOME menu, hold R while you open any game.\n"
                  "Then open " TITLE " from the Homebrew Menu.");
        return 1;
    }

    /* Same command line the loader uses: "runtime" --return "loader" --game "folder" */
    static char cmd[512];
    snprintf(cmd, sizeof cmd, "\"%s\" --return \"%s\" --game \"%s\"", RUNTIME, LOADER, GAME);

    Result rc = envSetNextLoad(RUNTIME, cmd);
    if (R_FAILED(rc)) {
        char msg[128];
        snprintf(msg, sizeof msg, "Cannot start the game (error 0x%x).", (unsigned)rc);
        hold_plus(msg);
        return 1;
    }

    consoleExit(NULL);
    return 0;
}
