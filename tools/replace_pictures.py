"""Replaces pictures in the Nextion Editor picture list by driving the GUI (Windows only).
Usage: python replace_pictures.py PID FOLDER ID [ID...]   (FOLDER holds 00.png, 01.png, ...)

Needed because the data the Editor compiles (.i sections) uses its own encoding, so a script
cannot rewrite it. Requires pywinauto. Keep the Editor maximised and do not touch the mouse.
The click positions are for Nextion Editor 1.68 maximised on a 2560x1440 screen at 100% scaling:
adjust the constants below for another layout."""
import os, sys, time
from pywinauto import Application, mouse, keyboard

THUMBNAIL = (105, 857)    # first picture in the list, relative to the window
REPLACE = (83, 782)       # "replace picture" button
OK = (1480, 770)          # "Import successfully" box
DIALOG, FILE_BOX = "Open", "File name:"   # titles of the file dialog, in the language of Windows

pid, folder, ids = int(sys.argv[1]), os.path.abspath(sys.argv[2]), [int(a) for a in sys.argv[3:]]
dialog_title = os.environ.get("NEXTION_DIALOG", DIALOG)
file_box = os.environ.get("NEXTION_FILE_BOX", FILE_BOX)
app = Application(backend="uia").connect(process=pid)

def main_window():
    return app.window(title_re="Nextion Editor\\(.*")

def click(position, wait=1.0):
    r = main_window().rectangle()
    target = (r.left + position[0], r.top + position[1])
    mouse.move(coords=target)
    time.sleep(0.3)
    mouse.click(coords=target)
    time.sleep(wait)

for i in ids:
    main_window().set_focus()
    time.sleep(0.5)
    click(THUMBNAIL)
    keyboard.send_keys("{UP 40}", pause=0.02)
    time.sleep(0.5)
    if i:
        keyboard.send_keys("{DOWN %d}" % i, pause=0.15)
        time.sleep(0.8)
    click(REPLACE, 2.5)
    dialogs = [w for w in main_window().wrapper_object().descendants(control_type="Window")
               if w.window_text() == dialog_title]
    if not dialogs:
        raise SystemExit("no file dialog for picture %d" % i)
    edit = app.window(handle=dialogs[0].handle).child_window(title=file_box, control_type="Edit")
    edit.set_edit_text(os.path.join(folder, "%02d.png" % i))
    edit.type_keys("{ENTER}")
    time.sleep(3)
    click(OK, 1.5)
    print("replaced", i, flush=True)
