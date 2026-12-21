# Findings

Observed on one Sonoff NSPanel EU (ESPHome 2026.12, Nextion Editor 1.68.2). The display reported
firmware 48 before the interface was written and 128 afterwards.

## The display model decides whether a .tft is accepted

- The panel's display is `NX4832F035_011C` (Discovery). A project made for `NX4832T035_011`
  (Basic) has the same resolution and compiles without complaint, but the display **refuses the
  upload at 1%**. An empty project fails the same way.
- It is not the Editor version: 1.68 files for the right model are accepted. A file made with
  Editor 1.63 and the right model also writes fine.
- To check a `.tft` (header read from the first bytes; the format is not documented):

| Bytes | Meaning | Values seen |
|---|---|---|
| 1-2 | Editor version | `01 3f` = 1.63, `01 44` = 1.68 |
| 46-49 | model | `0x1ce47603` = F035_011 (correct), `0xb23bc018` = T035_011 |

## Baud rate

- `Program.s` of the display project must contain `baud=115200`, the same as the ESPHome `uart`.
  A new project has `baud=9600`: the upload succeeds, then the log says `Nextion Not connected`.
- Recovery: install a temporary firmware with `uart: baud_rate: 9600` that calls `upload_tft()`
  without changing speed, and write a corrected `.tft`. Switching from 9600 to 115200 during the
  upload failed twice (`Upload prep failed`).
- The display skips the ranges that did not change, so a second upload is much faster.

## Writing the display over WiFi

- It worked only with the panel's ESPHome integration **disabled** in Home Assistant and
  `upload_tft` called from a PC over the native API (`tools/upload_tft.py`).
- After a failed write, power cycle the display with the `Screen Power` switch.
- **Enable the integration again afterwards**, or the panel stays on its boot page and restarts.

## Visible area

- The bezel of the NSPanel EU hides about **30 px on the right**: design within x = 450. See also
  [NSPanel HA Blueprint discussion 713](https://github.com/Blackymas/NSPanel_HA_Blueprint/discussions/713)
  and [nspanel_haui issue 51](https://github.com/happydasch/nspanel_haui/issues/51).
- Here the backgrounds are drawn at 480 px and squeezed to 450, and the components moved to match.
  The 85 px light buttons keep their size.

## Page behaviour

- Every time a page is shown the display reloads the texts stored in the `.tft`, so sample texts
  come back (a fake time, a fake alarm state). Leave the dynamic texts **blank** in the project.
- A component of a hidden page cannot be written (`Invalid variable name`). The firmware publishes
  the cached Home Assistant states again after each page change (script `redraw`).
- A notification text must be written after switching to its page.

## Home Assistant

- `toggle` on a group inverts every member on its own: lights that were off turn on. The light
  buttons turn the whole group off if it is on, else on.

## The .HMI file

Useful when editing it from a script (Editor 1.68.2; see nextion-hmi-writer for the container).

- Each picture has two sections: `.is` (the source PNG after a 24-byte header and `png`) and `.i`
  (the data really compiled, in a proprietary encoding). Changing `.is` changes nothing on the
  screen: replace pictures from the Editor. In this version the roles are the reverse of what the
  library's documentation says.
- Section names are not picture ids.
- Component attributes (`x`, `w`, `endx`, `txt`, names) can be changed by script. A page that grows
  can be appended at the end of the file.
- The directory is stored twice (offset 0 and 0x80000). After a save the Editor may leave the two
  different: the first one is right, copy it over the second (length 4 + 28 x records, then a
  4-byte checksum).
- Deleted content stays in the file. Blanking the deleted records works; renaming or emptying the
  records themselves made the Editor hang on opening.

## Nextion Editor

- The simulator (Debug) shows the compiled file and accepts commands such as `page 3`.
- Close the simulator before File > TFT file output.
