<!-- @Copyright: (C) 1989-2026 Lauterbach GmbH, licensed for use with TRACE32(R) only, see the skill's LICENSE.txt -->
# Modal Dialogs on Windows

Read this when a script waits in `DIALOG.OK`, `DIALOG.YESNO` or `DIALOG.File` and PowerView runs on Windows.
This is a workaround. Ask the user to answer the dialog first. Operate it only if the user agrees.
These dialogs have no name. `DIALOG.*` commands and `t32mcp` cannot operate them, but Win32 messages from the PowerView host can.
The agent needs a shell on the PowerView host (PowerShell with `Add-Type`).

Tested with the ARM Instruction Set Simulator, build 194108.

## Behavior

- The Remote API stays responsive while the dialog is open. Only the script waits.
- PRACTICE reports the script as `running`, not `paused`. `if_busy` `nest` is refused, `t32mcp` calls time out and show the call stack, e.g. `DIALOG.OK "..."`.
- `if_busy` `terminate` (or `END`) ends the script, but the dialog window stays open. Closing it later does nothing.
- `DIALOG.OK` entered on the command line (not in a script) returns at once. The dialog stays open.
- Several modal dialogs can be open at the same time.

## Find the Dialog

- Process: `Get-Process t32m*`. Several PowerView instances: match the window title of the main window (`TITLE=` in config.t32).
- Enumerate the top-level windows of the process (`EnumWindows`, `GetWindowThreadProcessId`). Dialogs have the class `#32770` and are visible.
- Title: `DIALOG.OK` and `DIALOG.YESNO` use the PowerView window title. `DIALOG.File` shows the command, e.g. `B::DIALOG.File.open *.cmm`.
- The message text is in a child of class `Static`, the buttons are children of class `Button` (`EnumChildWindows`).
- While a modal dialog is open, the main window (class `T32`) is disabled.
- Window handles change for every dialog. Enumerate again before each action.

## Operate the Dialog

Send the message to the dialog window with `PostMessage`, unless noted otherwise.

| Dialog | Action | Message | Script gets |
|---|---|---|---|
| `DIALOG.OK` | OK | `WM_CLOSE` (0x0010), or `WM_COMMAND` (0x0111) with wParam 2 | continues |
| `DIALOG.YESNO` | Yes | `WM_COMMAND` with wParam 6 (`IDYES`) | `ENTRY &r`: `TRUE()` |
| `DIALOG.YESNO` | No | `BM_CLICK` (0x00F5) to the `&No` button | continues |
| `DIALOG.File` | Open a file | `WM_SETTEXT` (0x000C, `SendMessage`) with the full path to the first child of class `Edit`, then `WM_COMMAND` with wParam 1 (`IDOK`) | `ENTRY %LINE &f`: the path |
| `DIALOG.File` | Cancel | `BM_CLICK` to the `Cancel` button | continues |

## Gotchas

- The OK button of `DIALOG.OK` has the control ID 2 (`IDCANCEL`), not 1. `WM_COMMAND` with `IDOK` does nothing. Check IDs with `GetDlgCtrlID`.
- `BM_CLICK` is unreliable: it did nothing for the OK button of `DIALOG.OK`. Prefer `WM_COMMAND` with the control ID, or `WM_CLOSE`.
- `DIALOG.File` is the standard Windows file dialog. Typing a full path is enough; there is no need to click through folders.
- Every PowerShell tool call is a new process. Keep the `Add-Type` definitions in a helper `.ps1` and dot-source it.
- After a `t32mcp` timeout, the further output of the script goes to `A000`, but not into later results. Read it with `PRINT AREA.LINE("A000",<line>)`.

## Helper

```powershell
Add-Type @"
using System; using System.Text; using System.Runtime.InteropServices; using System.Collections.Generic;
public class Dlg {
  public delegate bool EP(IntPtr h, IntPtr l);
  [DllImport("user32.dll")] public static extern bool EnumWindows(EP f, IntPtr l);
  [DllImport("user32.dll")] public static extern bool EnumChildWindows(IntPtr p, EP f, IntPtr l);
  [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr h, out uint p);
  [DllImport("user32.dll")] public static extern bool IsWindowVisible(IntPtr h);
  [DllImport("user32.dll")] public static extern int GetClassName(IntPtr h, StringBuilder s, int n);
  [DllImport("user32.dll")] public static extern int GetWindowText(IntPtr h, StringBuilder s, int n);
  [DllImport("user32.dll")] public static extern int GetDlgCtrlID(IntPtr h);
  [DllImport("user32.dll")] public static extern bool PostMessage(IntPtr h, uint m, IntPtr w, IntPtr l);
  [DllImport("user32.dll", CharSet=CharSet.Unicode)] public static extern IntPtr SendMessage(IntPtr h, uint m, IntPtr w, string l);
  static string Cls(IntPtr h) { var s = new StringBuilder(64); GetClassName(h, s, 64); return s.ToString(); }
  public static string Text(IntPtr h) { var s = new StringBuilder(256); GetWindowText(h, s, 256); return s.ToString(); }
  // Visible dialogs (#32770) of a process.
  public static List<IntPtr> Dialogs(uint pid) {
    var r = new List<IntPtr>();
    EnumWindows((h, l) => { uint p; GetWindowThreadProcessId(h, out p);
      if (p == pid && IsWindowVisible(h) && Cls(h) == "#32770") r.Add(h); return true; }, IntPtr.Zero);
    return r;
  }
  // Visible children of a dialog with the given class, e.g. Button, Static, Edit.
  public static List<IntPtr> Children(IntPtr dlg, string cls) {
    var r = new List<IntPtr>();
    EnumChildWindows(dlg, (h, l) => { if (IsWindowVisible(h) && Cls(h) == cls) r.Add(h); return true; }, IntPtr.Zero);
    return r;
  }
}
"@

$pid32 = (Get-Process t32marm).Id
foreach ($d in [Dlg]::Dialogs($pid32)) {
  "dialog 0x{0:X} '{1}'" -f [int64]$d, [Dlg]::Text($d)
  [Dlg]::Children($d, "Static") | ForEach-Object { "  text '{0}'" -f [Dlg]::Text($_) }
  [Dlg]::Children($d, "Button") | ForEach-Object { "  button '{0}' id={1}" -f [Dlg]::Text($_), [Dlg]::GetDlgCtrlID($_) }
}

# Confirm DIALOG.OK:     [Dlg]::PostMessage($d, 0x0010, 0, 0)
# Answer YESNO with Yes: [Dlg]::PostMessage($d, 0x0111, 6, 0)
# Open a file:           [Dlg]::SendMessage(([Dlg]::Children($d, "Edit"))[0], 0x000C, 0, "C:\path\file.cmm")
#                        [Dlg]::PostMessage($d, 0x0111, 1, 0)
```
