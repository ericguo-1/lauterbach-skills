<!-- @Copyright: (C) 1989-2026 Lauterbach GmbH, licensed for use with TRACE32(R) only, see the skill's LICENSE.txt -->
# Modal Dialogs on Linux

Read this when a script waits in `DIALOG.OK`, `DIALOG.YESNO` or `DIALOG.File` and PowerView runs on Linux.
This is a workaround. Ask the user to answer the dialog first. Operate it only if the user agrees.
These dialogs have no name. `DIALOG.*` commands and `t32mcp` cannot operate them, but simulated input from the PowerView host can (X11 only).
The agent needs a shell on the PowerView host with `xdotool`, `xprop`, `xwininfo`, ImageMagick (`magick import`) and, for `DIALOG.File`, `xclip`.

Tested with `DIALOG.OK`, `DIALOG.YESNO` and `DIALOG.File.open`, the ARM Instruction Set Simulator (nightly build, Qt GUI) under WSLg (X11 via XWayland).
Not tested: the Motif GUI, a native Linux desktop, Wayland without XWayland (XTest input probably does not work there).

## Behavior

- The Remote API is blocked while the dialog is open (unlike Windows; checked for `DIALOG.OK` and `DIALOG.YESNO`). Every `t32mcp` call fails with "PowerView does not respond", also `trace32_get_status`.
- After the dialog is answered, the script continues. Its further output goes to `A000`, but not into a `t32mcp` result. Read it with `PRINT AREA.LINE("A000",<line>)`.

## Find the Dialog

- Process: `pgrep t32m`. Several PowerView instances: match the title of the main window (`TITLE=` in config.t32).
- `xdotool search --pid <pid>` lists all X windows of the process. The dialog has `_NET_WM_WINDOW_TYPE_DIALOG` (`xprop`), is mapped (`xwininfo`: `IsViewable`) and is transient for the main window.
- Title: `DIALOG.OK` and `DIALOG.YESNO` use the PowerView window title. `DIALOG.File` shows the command, e.g. `B::DIALOG.File.open *.cmm`.
- The message text and the buttons are not X windows: read them from a screenshot, `magick import -window <id> dlg.png`.
- Layout of `DIALOG.OK` and `DIALOG.YESNO` (245x84): icon and text at the top, the buttons at the bottom right: `OK`, or `Yes` (default) and `No`.
- `DIALOG.File` is the Qt file dialog: `File name` field at the bottom, `Open` and `Cancel` at the bottom right.
- Window IDs change for every dialog. Search again before each action.

## Operate the Dialog

| Input | Works | Effect on `DIALOG.YESNO` |
|---|---|---|
| Mouse click via XTest: `xdotool mousemove --sync <x> <y> click 1` | always, also without focus | the clicked button |
| Key via XTest: `xdotool key Return` / `Escape` | only if the dialog has the X focus | `Yes` (`TRUE()`) / `No` (`FALSE()`) |
| Synthetic event: `xdotool key --window <id> ...` | never, Qt ignores it | – |

`DIALOG.File`: put the full path into the `File name` field via the clipboard, then confirm. The script gets the path (`ENTRY %LINE &f`).

```sh
printf '%s' /path/to/file.cmm | xclip -selection clipboard
xdotool mousemove --sync <x> <y> click 1        # File name field
xdotool keydown Control_L; sleep 0.1; xdotool key a; sleep 0.1; xdotool keyup Control_L
xdotool keydown Control_L; sleep 0.1; xdotool key v; sleep 0.1; xdotool keyup Control_L
xdotool key Return
```

## Gotchas

- Take the click position from `xwininfo -id <id>` ("Absolute upper-left X/Y") plus the button position in the screenshot. `xdotool getwindowgeometry` includes the window frame offset (+38,+59 under WSLg) and is wrong for clicks.
- Check the X focus with `xdotool getwindowfocus`. Under WSLg, `xdotool windowactivate` and `windowfocus` cannot set it. The dialog has the focus only if the user did not switch to another window. Prefer mouse clicks.
- Do not type text with `xdotool type`: the keyboard layout of PowerView can differ from the X keymap. Under WSLg, `/` arrived as `&` and `-` as `/`. Use the clipboard.
- Shortcuts like `ctrl+a` in one `xdotool key` call did nothing. Hold the modifier with `keydown`/`keyup` and short pauses.
- Check text fields with a screenshot before confirming.
- Verify the result: the dialog window is gone (`xwininfo` fails), and the script continued, e.g. with `trace32_get_status`.
